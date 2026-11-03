"""Chi doc: recall theo lop chuyen gia cho model KHONG lop (GPT-6 Astra...) da luu, G-579 (LVL-EXP-001), IoU 0,3 / 0,5."""
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\LineVue_Label\src")
from lvl.data import load_cableinspect, read_ids  # noqa: E402
from lvl.score import _hit, nms  # noqa: E402
from lvl.stored import as_agg, load_all  # noqa: E402

E1 = Path(r"D:\LineVue_Label\experiments\LVL-EXP-001_20261011_QWEN_ZEROSHOT_HYDRO579")
ds = load_cableinspect(r"D:\AutoLine\data\raw\cableinspect_ad", gt="rotation_correct").subset(read_ids(E1 / "frames_val579.txt"))
stored = load_all(Path(r"D:\LineVue_Label\runs\LVL-EXP-001\stored"), ds.frames)
CUT = {"GPT-6 Astra": 0.85}          # nguong tot nhat ghi o stored_rescored.json
gb = defaultdict(list)
for g in ds.gts:
    gb[g.frame_id].append(g)
print("gold theo lop:", dict(Counter(g.label for g in ds.gts)))
for name in ("GPT-6 Astra", "RF-DETR 7cls full", "GPT-4o", "Qwen2.5-VL-3B"):
    preds = as_agg(stored[name][1])
    cut = CUT.get(name)
    if cut is None:
        import json
        cut = json.load(open(E1 / "results/stored_rescored.json", encoding="utf-8"))["models"][name]["aggregate"]["cutoff"]
    kept = nms([p for p in preds if p.frame_id in ds.frames and p.score >= cut])
    pb = defaultdict(list)
    for p in kept:
        pb[p.frame_id].append(p)
    for thr in (0.3, 0.5):
        tot, hit = Counter(), Counter()
        tp = 0
        for f in ds.frames:
            gl, pl = gb.get(f, []), pb.get(f, [])
            for g in gl:
                tot[g.label] += 1
            if not gl or not pl:
                continue
            m = np.array([[_hit(p.box, g.box) for g in gl] for p in pl])
            valid = m >= thr
            r, c = linear_sum_assignment(np.where(valid, min(m.shape) + 1 + m, 0.0), maximize=True)
            for i, j in zip(r, c):
                if valid[i, j]:
                    hit[gl[j].label] += 1
                    tp += 1
        n = len(kept)
        print(f"== {name} cut {cut} IoU {thr}: P {tp / n:.2f} R {tp / len(ds.gts):.2f} | " +
              " · ".join(f"{k} {hit[k]}/{tot[k]} ({hit[k] / tot[k]:.2f})" for k in sorted(tot)))
