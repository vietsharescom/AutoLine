import json
from collections import defaultdict
from pathlib import Path
import numpy as np
ROOT = Path(r"D:\AutoLine")
R = json.loads((ROOT / "runs/ALN-278/long_scratch_hydro_day_du.json").read_text(encoding="utf-8"))
M = ["ti_sang", "L_p90", "L_tb", "nham", "canh", "b", "lech_huong", "coh", "ti_toi"]
nv = defaultdict(lambda: defaultdict(list))
for r in R:
    for w in r["nen"]:
        for m in M:
            if w.get(m) is not None: nv[r["video"]][m].append(w[m])
CH = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items()} for v, d in nv.items()}
z = lambda v, m, x: (x - CH[v][m][0]) / CH[v][m][1]
# vectors
NEN = []; MK = []; BX = []
for r in R:
    for w in r["nen"]:
        if all(w.get(m) is not None for m in M): NEN.append({m: z(r["video"], m, w[m]) for m in M} | {"cap": r["vet"][:2]})
    if r.get("seg") and all(r["seg"].get(m) is not None for m in M):
        MK.append({m: z(r["video"], m, r["seg"][m]) for m in M} | {"cap": r["vet"][:2], "vet": r["vet"]})
    BX.append({m: z(r["video"], m, r["vung"][m]) for m in M if r["vung"].get(m) is not None} | {"cap": r["vet"][:2], "vet": r["vet"]})
print("n nen", len(NEN), "mask", len(MK), "box", len(BX))
# ngưỡng = p95 nền (P báo nhầm trên cáp lành = 5 % mỗi chỉ tiêu)
T = {m: np.percentile([n[m] for n in NEN], 95) for m in ["ti_sang", "L_p90", "L_tb", "nham", "canh", "lech_huong"]}
T |= {m: np.percentile([n[m] for n in NEN], 5) for m in ["b", "coh", "ti_toi"]}
huong = {m: ("<" if m in ("b", "coh", "ti_toi") else ">") for m in M}
vuot = lambda d, m: (d[m] > T[m]) if huong[m] == ">" else (d[m] < T[m])
print("\nP(vết vượt ngưỡng p95 nền) — từng chỉ tiêu  [mask | box]  (P báo nhầm cáp lành = 5 %)")
for m in T:
    pm = np.mean([vuot(d, m) for d in MK]); pb = np.mean([vuot(d, m) for d in BX if m in d])
    cap = {c: np.mean([vuot(d, m) for d in MK if d["cap"] == c]) for c in ("C1", "C2", "C3")}
    print(f"{m:10s} ngưỡng z {T[m]:+.2f} | mask {pm:.0%} | box {pb:.0%} | mask C1 {cap['C1']:.0%} C2 {cap['C2']:.0%} C3 {cap['C3']:.0%}")
def combo(name, f):
    pm = np.mean([f(d) for d in MK]); pn = np.mean([f(d) for d in NEN])
    pv = defaultdict(list)
    for d in MK: pv[d["vet"]].append(f(d))
    vet = np.mean([np.mean(v) >= 0.5 for v in pv.values()])
    cap = {c: np.mean([f(d) for d in MK if d["cap"] == c]) for c in ("C1", "C2", "C3")}
    print(f"{name:45s} P(vết|mask) {pm:.0%} · vết đạt ≥½ box {vet:.0%} ({len(pv)}) · P(báo nhầm cáp lành) {pn:.1%} · C1 {cap['C1']:.0%} C2 {cap['C2']:.0%} C3 {cap['C3']:.0%}")
print("\nKết hợp:")
combo("sáng (ti_sang) HOẶC nhám", lambda d: vuot(d, "ti_sang") or vuot(d, "nham"))
combo("sáng HOẶC nhám HOẶC L*p90", lambda d: vuot(d, "ti_sang") or vuot(d, "nham") or vuot(d, "L_p90"))
combo("≥ 2 trong {sáng, nhám, L*p90, b↓, hướng vân}", lambda d: sum(vuot(d, m) for m in ("ti_sang", "nham", "L_p90", "b", "lech_huong")) >= 2)
combo("≥ 3 trong {sáng, nhám, L*p90, b↓, hướng vân}", lambda d: sum(vuot(d, m) for m in ("ti_sang", "nham", "L_p90", "b", "lech_huong")) >= 3)
combo("sáng VÀ nhám", lambda d: vuot(d, "ti_sang") and vuot(d, "nham"))
