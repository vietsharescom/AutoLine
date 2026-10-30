"""EXP-012 tien kiem T3 (GPT, ALN-CONS-014): 'moi lop >= 3 nhom moi fold' co KHA THI duoi rang buoc cum chung khung khong?
Chi doc nhan; khong tao phep chia ung vien, khong chon gi. Tim kiem cuc bo chi de chung minh TON TAI loi giai (co → kha thi; khong tim thay → chua ket luan).
Chay (tu goc repo): python experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/kiem_kha_thi_t3.py
"""
import collections
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = ROOT / "data/raw/cableinspect_ad"
K, MIN_G, SEED, STEPS = 5, 3, 20261029, 400000

group_cls, img_groups = collections.defaultdict(set), collections.defaultdict(set)
for c in (1, 2, 3):
    d = json.load(open(RAW / f"cable_{c}.json", encoding="utf-8"))
    cat = {x["id"]: x["name"] for x in d["categories"]}
    for a in d["annotations"]:
        g = (c, a["attributes"]["anomaly_id"])
        group_cls[g].add(cat[a["category_id"]])
        img_groups[(c, a["image_id"])].add(g)
parent = {g: g for g in group_cls}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


for gs in img_groups.values():
    gs = sorted(gs)
    for g in gs[1:]:
        parent[find(g)] = find(gs[0])
clusters = collections.defaultdict(list)
for g in group_cls:
    clusters[find(g)].append(g)
cl = [collections.Counter(k for g in gs for k in group_cls[g]) for gs in clusters.values()]
classes = sorted({k for g in group_cls.values() for k in g})
out = {"so_nhom": len(group_cls), "so_cum": len(cl), "lop": {}}
for k in classes:
    sizes = sorted((c[k] for c in cl if c[k]), reverse=True)
    n = sum(sizes)
    out["lop"][k] = {"nhom": n, "so_cum_co_lop": len(sizes), "co_cum": sizes[:8], "cum_lon_nhat": sizes[0], "du_toi_da_moi_fold": n - K * MIN_G}

rng = random.Random(SEED)


def cost(load):
    return sum(max(0, MIN_G - load[f][k]) for f in range(K) for k in classes)


best, sol = None, None
for restart in range(40):
    a = [rng.randrange(K) for _ in cl]
    load = [collections.Counter() for _ in range(K)]
    for c, f in zip(cl, a):
        load[f].update(c)
    cur = cost(load)
    for _ in range(STEPS // 40):
        if cur == 0:
            break
        i, f2 = rng.randrange(len(cl)), rng.randrange(K)
        f1 = a[i]
        if f1 == f2:
            continue
        load[f1].subtract(cl[i]); load[f2].update(cl[i])
        n = cost(load)
        if n <= cur or rng.random() < 0.002:
            a[i], cur = f2, n
        else:
            load[f2].subtract(cl[i]); load[f1].update(cl[i])
    if best is None or cur < best:
        best, sol = cur, [dict(x) for x in load]
    if cur == 0:
        break
out["tim_kiem"] = {"thieu_con_lai_tot_nhat": best, "kha_thi": best == 0, "ghi_chu": "kha_thi=False chi nghia la chua tim thay"}
if best == 0:
    out["vi_du_tai_fold"] = {k: [s.get(k, 0) for s in sol] for k in classes}
pth = pathlib.Path(__file__).parent / "results"
pth.mkdir(exist_ok=True)
(pth / "kha_thi_t3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
