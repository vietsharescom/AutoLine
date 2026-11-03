"""Chi doc: tren khung CHUNG giua E1 Hydro (226 khung) va G-579 (CAL / LVL-EXP-001), cham cung thuoc (box chuyen gia E1,
Hungarian 1-1 bo lop, IoU 0,3 / 0,5): GPT-6 Astra (prompt cu, anh nguyen) vs GPT-6.1 Sol E1 v2.2 (dai cap x1)."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

sys.dont_write_bytecode = True
E1D = Path(r"D:\AutoLine\experiments\ALN-EXP-019_20261102_E1_GPT_TIM_VUNG")
sys.path.insert(0, str(E1D))
import e1  # noqa: E402

x16, D, khung, theo, cum, nhom = e1.nap_hy()
print("E1 khung:", len(khung), "vi du:", khung[:2])

sys.path.insert(1, r"D:\LineVue_Label\src")
from lvl.data import read_ids  # noqa: E402
from lvl.score import nms  # noqa: E402
from lvl.stored import as_agg, load_all  # noqa: E402
from lvl.data import load_cableinspect  # noqa: E402

L1 = Path(r"D:\LineVue_Label\experiments\LVL-EXP-001_20261011_QWEN_ZEROSHOT_HYDRO579")
g579 = read_ids(L1 / "frames_val579.txt")
print("G579 vi du:", sorted(g579)[:2])
ds = load_cableinspect(r"D:\AutoLine\data\raw\cableinspect_ad", gt="rotation_correct").subset(g579)
stored = load_all(Path(r"D:\LineVue_Label\runs\LVL-EXP-001\stored"), ds.frames)


def norm(k):
    return str(k).replace("\\", "/").split("/")[-1].rsplit(".", 1)[0]


m579 = {norm(f): f for f in ds.frames}
mE1 = {norm(k): k for k in khung}
chung = sorted(set(m579) & set(mE1))
print("khung chung:", len(chung))
if not chung:
    print("E1 id:", list(mE1)[:3], "| G579 id:", list(m579)[:3])
    sys.exit()

# du doan E1 v2.2 x1
rs = {}
for x in (e1.RUNS / "goi_hy.jsonl").read_text(encoding="utf-8").splitlines():
    if x.strip():
        r = json.loads(x)
        if r["key"] not in rs or not r.get("error"):
            rs[r["key"]] = r
pE1 = {}
for n in chung:
    k = mE1[n]
    rec = rs[f"hy|{k}|x1"]
    pE1[n] = [g for bb in (rec.get("parsed") or {}).get("boxes", [])
              if (g := e1.quy_ve_goc(bb.get("bbox_2d"), rec["crop_xyxy"], rec["wh_gui"][0], rec["wh_gui"][1], 1))]
# du doan GPT-6 Astra (nguong 0,85 nhu stored_rescored)
pA = defaultdict(list)
for p in nms([p for p in as_agg(stored["GPT-6 Astra"][1]) if p.score >= 0.85]):
    pA[norm(p.frame_id)].append(p.box)
# tham chieu: box chuyen gia E1 (cung thuoc cho ca hai)
refs = {n: [(tuple(b["bbox"]), b["lop"]) for b in theo[mE1[n]]] for n in chung}
# doi chieu: tham chieu LVL (rotation_correct) tren cung khung
lv_ref = defaultdict(list)
for g in ds.gts:
    lv_ref[norm(g.frame_id)].append(g.box)
print("so vet E1 tren khung chung:", sum(len(v) for v in refs.values()),
      "| so vet LVL rotation_correct:", sum(len(lv_ref[n]) for n in chung))


def iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = min(ax2, bx2) - max(a[0], b[0]), min(ay2, by2) - max(a[1], b[1])
    return 0.0 if iw <= 0 or ih <= 0 else iw * ih / (a[2] * a[3] + b[2] * b[3] - iw * ih)


def cham(P, thr):
    tp = fp = fn = 0
    tot, hit = Counter(), Counter()
    for n in chung:
        pl, gl = P.get(n, []), refs[n]
        for _, c in gl:
            tot[c] += 1
        k = 0
        if pl and gl:
            M = np.array([[iou(p, g) for g, _ in gl] for p in pl])
            v = M >= thr
            r, c = linear_sum_assignment(np.where(v, min(M.shape) + 1 + M, 0.0), maximize=True)
            for i, j in zip(r, c):
                if v[i, j]:
                    k += 1
                    hit[gl[j][1]] += 1
        tp += k
        fp += len(pl) - k
        fn += len(gl) - k
    P_, R_ = tp / max(1, tp + fp), tp / max(1, tp + fn)
    return P_, R_, tp, fp, fn, {c: f"{hit[c]}/{tot[c]}" for c in sorted(tot)}


for ten, P in (("GPT-6 Astra (prompt cu 'defect', anh nguyen)", pA), ("GPT-6.1 Sol E1 v2.2 (dai cap x1)", pE1)):
    for thr in (0.3, 0.5):
        P_, R_, tp, fp, fn, lop = cham(P, thr)
        print(f"== {ten} IoU {thr}: P {P_:.2f} R {R_:.2f} (TP {tp} FP {fp} FN {fn}) box/khung {sum(len(P.get(n, [])) for n in chung) / len(chung):.2f}")
        print("     ", lop)
