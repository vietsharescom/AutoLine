"""Mo phong ro du lieu khi chia Hydro: ngau nhien theo anh vs theo vet vs theo cum chung khung. Chi doc D:/AutoLine/data/raw."""
import json, ast, collections, random, re, statistics as st, sys

ROOT = "D:/AutoLine/data/raw/cableinspect_ad"
img_v = collections.defaultdict(set)   # image -> vet
v_img = collections.defaultdict(set)
img_vid = {}                           # image -> (video, frame)
grade_img = collections.defaultdict(dict)
for i in (1, 2, 3):
    d = json.load(open(f"{ROOT}/cable_{i}.json", encoding="utf-8"))
    for im in d["images"]:
        k = (i, str(im["id"]))
        m = re.search(r"(C\d+_[AB]\d+)_frame_(\d+)", im["file_name"])
        img_vid[k] = (m.group(1), int(m.group(2)), im["file_name"])
    for a in d["annotations"]:
        at = a["attributes"]; at = ast.literal_eval(at) if isinstance(at, str) else at
        k = (i, str(a["image_id"])); v = f"C{i}:{at['anomaly_id']}"
        img_v[k].add(v); v_img[v].add(k); grade_img[v][img_vid[k][2]] = at["gradation"]
images = sorted(img_vid)
anom = [k for k in images if img_v[k]]

# cum chung khung
p = {v: v for v in v_img}
def f(x):
    while p[x] != x:
        p[x] = p[p[x]]; x = p[x]
    return x
for k in anom:
    vs = sorted(img_v[k])
    for o in vs[1:]:
        p[f(o)] = f(vs[0])
cluster = {v: f(v) for v in v_img}

# lan can: khung cung video, cach <= 3 so khung
by_vid = collections.defaultdict(list)
for k in images:
    by_vid[img_vid[k][0]].append((img_vid[k][1], k))
neigh = {}
for vid, lst in by_vid.items():
    lst.sort()
    for idx, (fr, k) in enumerate(lst):
        neigh[k] = [kk for ff, kk in lst[max(0, idx - 3): idx + 4] if kk != k and abs(ff - fr) <= 3]

def measure(split):  # split: image -> 'train'/'eval'
    ev = [k for k in anom if split[k] == "eval"]
    tr_v = set().union(*[img_v[k] for k in anom if split[k] == "train"])
    ev_v = set().union(*[img_v[k] for k in ev]) if ev else set()
    leak_img = sum(1 for k in ev if img_v[k] & tr_v)
    near = sum(1 for k in ev if any(split.get(n) == "train" for n in neigh[k]))
    return {"anh_eval_co_vet": len(ev),
            "anh_eval_vet_da_thay_o_train_%": round(100 * leak_img / max(1, len(ev)), 1),
            "vet_eval_co_khung_o_train_%": round(100 * len(ev_v & tr_v) / max(1, len(ev_v)), 1),
            "anh_eval_co_khung_ke_ben_o_train_%": round(100 * near / max(1, len(ev)), 1)}

def s_random(rng):
    return {k: ("eval" if rng.random() < 0.30 else "train") for k in images}

def s_by_unit(rng, unit):  # unit: vet -> key ; anh di theo vet "dau tien" (cach lam ngay tho)
    keys = sorted(set(unit.values())); rng.shuffle(keys)
    ev_keys = set(keys[: int(0.30 * len(keys))])
    sp = {}
    for k in images:
        if img_v[k]:
            vs = sorted(img_v[k])
            sp[k] = "eval" if unit[vs[0]] in ev_keys else "train"
        else:
            sp[k] = "eval" if rng.random() < 0.30 else "train"
    return sp

res = collections.defaultdict(list)
for seed in range(20):
    rng = random.Random(seed)
    res["1_ngau_nhien_theo_anh"].append(measure(s_random(rng)))
    res["2_theo_vet"].append(measure(s_by_unit(random.Random(seed), {v: v for v in v_img})))
    res["3_theo_cum_chung_khung"].append(measure(s_by_unit(random.Random(seed), cluster)))
out = {name: {m: round(st.mean(r[m] for r in rs), 1) for m in rs[0]} for name, rs in res.items()}
mixed = sum(1 for k in anom if len({cluster[v] for v in img_v[k]}) == 1 and len(img_v[k]) > 1)
summary = {"anh": len(images), "anh_co_vet": len(anom), "vet": len(v_img),
           "cum": len(set(cluster.values())),
           "anh_chua_>=2_vet": sum(1 for k in anom if len(img_v[k]) > 1),
           "khung_moi_vet_trung_vi": st.median(len(s) for s in v_img.values()),
           "ket_qua_trung_binh_20_seed": out,
           "C1:001_00_muc_theo_khung": dict(sorted(grade_img["C1:001_00"].items()))}
json.dump(summary, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))
