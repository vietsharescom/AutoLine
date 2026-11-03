"""Chi doc: tinh recall theo lop chuyen gia cho GPT A-box (khong lop) LVL-EXP-037 H20, IoU 0,3 va 0,5."""
import json
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\LineVue_Label\experiments\LVL-EXP-037_20261019_GPT_LINEVUE_50_ANH")
import analyze037 as A  # noqa: E402

sys.path.insert(0, r"D:\LineVue_Label\experiments\LVL-EXP-003_20261012_SAM3_MASK_OBB_HYDRO")
import exp003  # noqa: E402

_cl = exp003.cfg_load


def _cfg():
    c = _cl()
    c["data"]["root"] = r"D:\AutoLine\data\raw\cableinspect_ad"   # du lieu Hydro da chuyen sang AutoLine
    return c


exp003.cfg_load = _cfg

G = A.gpt_rows()
S = {json.loads(x)["key"]: json.loads(x) for x in (A.RUNS / "sam.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()}
inv = {v: k for k, v in A.ctx().class_map.items()}
frames = A.h20_frames()
for arm in ("A-box", "A-point"):
    P = A.gpt_preds(G, S, arm)
    for thr in (0.3, 0.5):
        tot, hit = Counter(), Counter()
        rows = []
        for f in frames:
            gs = A.golds_of(f)
            pb = []
            for p in P.get(f, []):
                b = p["box"]
                if b is None and p.get("mask") is not None:
                    bb = A.__dict__.get("bbox_from_mask")
                    from lvl.masks import bbox_from_mask
                    b = bbox_from_mask(p["mask"])
                    b = list(b) if b else None
                if b:
                    pb.append(b)
            mt = A.match_boxes(pb, [g["bbox"] for g in gs], thr)
            got = {j: v for _, j, v in mt}
            for j, g in enumerate(gs):
                c = inv.get(g["class_id"], g["class_id"])
                tot[c] += 1
                hit[c] += j in got
                best = max([A.iou(b, g["bbox"]) for b in pb] or [0.0])
                if c == "spaced strand" or "spaced" in str(c):
                    rows.append((f, j, round(best, 3), j in got))
        print(f"== {arm} IoU {thr}: " + " · ".join(f"{c} {hit[c]}/{tot[c]}" for c in sorted(tot)))
        for r in rows:
            print("   spaced", r)
