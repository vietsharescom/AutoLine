"""Doi chieu y kien GPT (kiem cheo FID-001 v1.2) voi artefact that. Chi doc."""
import collections
import csv
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "src"))
import autoline.split.hydro as H  # noqa: E402

RAW = ROOT / "data/raw/cableinspect_ad"
SP = ROOT / "projects/autoline/split"
lock = json.load(open(SP / "split_hydro_lock.json", encoding="utf-8"))
rows = list(csv.DictReader(open(SP / "hydro_split_v1.csv", encoding="utf-8")))
frames, boxes = H.load(RAW)
out = {}

# P0.1 bac cau: BFS doc lap (khong dung union-find cua hydro) so voi lock
adj = collections.defaultdict(set)
by_fn = collections.defaultdict(set)
for b in boxes:
    by_fn[b["fn"]].add(f"C{b['g'][0]}:{b['g'][1]}")
for gs in by_fn.values():
    for g in gs:
        adj[g] |= gs
seen, comps = set(), []
for g in sorted(adj):
    if g in seen:
        continue
    st, comp = [g], set()
    while st:
        x = st.pop()
        if x in comp:
            continue
        comp.add(x)
        st += list(adj[x] - comp)
    seen |= comp
    comps.append(frozenset(comp))
lock_cl = {frozenset(c["nhom"]) for c in lock["fold_cum"]}
out["P0.1 so cum BFS doc lap"] = len(comps)
out["P0.1 cum BFS == cum tep khoa (tung phan tu)"] = set(comps) == lock_cl
out["P0.1 khung co >= 3 nhom"] = sum(1 for gs in by_fn.values() if len(gs) >= 3)
out["P0.1 cum co >= 3 nhom"] = sum(1 for c in comps if len(c) >= 3)
an = collections.defaultdict(set)
for b in boxes:
    an[b["g"][1]].add(b["g"][0])
out["P0.1 anomaly_id trung giua 2 cap (so id)"] = sum(1 for v in an.values() if len(v) > 1)

# P0.2 join 2 chieu khoa nhom
g_data = {f"C{b['g'][0]}:{b['g'][1]}" for b in boxes}
g_lock = [g for c in lock["fold_cum"] for g in c["nhom"]]
out["P0.2 missing_left (co trong nhan, thieu trong khoa)"] = len(g_data - set(g_lock))
out["P0.2 missing_right (co trong khoa, thieu trong nhan)"] = len(set(g_lock) - g_data)
out["P0.2 nhom trung trong khoa"] = len(g_lock) - len(set(g_lock))
g_csv = {g for r in rows for g in r["nhom"].split("|") if g}
out["P0.2 nhom CSV == nhom nhan"] = g_csv == g_data

# P0.7 ba chieu + frame
fold_g = {g: c["fold"] for c in lock["fold_cum"] for g in c["nhom"]}
bad_frame = [r["tep"] for r in rows if r["nhom"] and {fold_g[g] for g in r["nhom"].split("|")} != {int(r["fold"])}]
out["P0.7 khung co box lech fold nhom"] = len(bad_frame)
out["P0.7 khung trong CSV / inventory"] = (len(rows), len(frames), len({r['tep'] for r in rows}))
out["P0.7 khung khong fold, theo trang thai"] = dict(collections.Counter(r["clean_status"] for r in rows if r["fold"] == ""))
out["P0.8 cot CSV that"] = list(rows[0].keys())

# P0.5 K1 hoa
out["P0.5 assignment_reason"] = dict(collections.Counter(r["assignment_reason"] for r in rows))
vid = collections.defaultdict(list)
for r in rows:
    vid[r["video"]].append((int(r["khung"]), r))
amb = 0
for fr in vid.values():
    fr.sort(key=lambda x: x[0])
    marks = [(f, int(r["fold"])) for f, r in fr if r["nhom"]]
    for f, r in fr:
        if r["clean_status"] != "CONFIRMED_CLEAN":
            continue
        left = [x for m, x in marks if m < f]
        right = [x for m, x in marks if m > f]
        if left and right and marks and [x for m, x in marks if m < f][-1] != [x for m, x in marks if m > f][0]:
            amb += 1
out["P0.5 khung sach nam giua 2 vet khac fold (moc ke trai / phai)"] = amb

# P0.9 vung dem
d = [[r[f"drop_f{i}"] == "1" for r in rows] for i in range(5)]
out["P0.9 drop moi fold"] = [sum(x) for x in d]
out["P0.9 tong drop (cong 5 luot)"] = sum(sum(x) for x in d)
out["P0.9 khung duy nhat bi drop it nhat 1 luot"] = sum(1 for i in range(len(rows)) if any(x[i] for x in d))
out["P0.9 khung bi drop >= 2 luot"] = sum(1 for i in range(len(rows)) if sum(x[i] for x in d) >= 2)
# drop_f{e} gom khung o fold nao? (khung vai cham e co nam trong drop_f{e} khong)
own = sum(1 for i, r in enumerate(rows) for e in range(5) if d[e][i] and r["fold"] == str(e))
out["P0.9 khung fold e nam trong drop_f{e}"] = own
# luot cham e, chon e+1: khung fold e (cham) nam trong drop_f{e+1} -> neu ap ca 2 cot thi mat khung cham
lost_score = sum(1 for i, r in enumerate(rows) for e in range(5) if r["fold"] == str(e) and d[(e + 1) % 5][i])
out["P0.8 khung cham luot e nam trong drop_f{e+1} (se mat neu ap ca cot chon)"] = lost_score

# P0.6 sha: audit chi kiem sha tep?
out["P0.6 lock co truong pixel hash"] = any("pixel" in k for k in lock)

# P1.1 bang lop x fold
pairs = {(f"C{b['g'][0]}:{b['g'][1]}", b["lop"]) for b in boxes}
out["P1.1 tong hang lop (cap)"] = sum(sum(v) for v in lock["bang_lop"].values())
out["P1.1 so cap (nhom, lop)"] = len(pairs)
out["P1.1 nhom moi fold"] = [sum(len(c["nhom"]) for c in lock["fold_cum"] if c["fold"] == f) for f in range(5)]
out["P0.12 truong trong tep khoa"] = list(lock.keys())
for k, v in out.items():
    print(f"{k}: {v}")
