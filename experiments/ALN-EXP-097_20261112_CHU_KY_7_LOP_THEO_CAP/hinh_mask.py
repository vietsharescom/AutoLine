"""ALN-EXP-097 bước 1 (README §3.1) — hình dạng MỌI mask chuyên gia Hydro 7 lớp (không lấy mẫu):
góc trục so hướng sợi + độ thuôn (scripts/goc_truc_vet.do) · độ đặc (diện tích / bao lồi → lõm viền = 1 − đặc) · cạnh box (px).
→ runs/ALN-EXP-097/hinh_mask.json
    python experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/hinh_mask.py
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts")); sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT"))
OUT = ROOT / "runs/ALN-EXP-097"; OUT.mkdir(parents=True, exist_ok=True)


def do(k):
    import cv2
    import numpy as np
    from pycocotools import mask as MU
    import goc_truc_vet as G
    r = G.do(k)
    m = MU.decode(k["rle"]).astype(np.uint8)
    m = m.max(2) if m.ndim == 3 else m
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cs:
        return None
    hull = sum(cv2.contourArea(cv2.convexHull(c)) for c in cs)
    dac = float(m.sum() / hull) if hull > 0 else None
    x, y, w, h = k["box"]
    return {"anh": Path(k["path"]).name, "vet": k["vet"], "lop": k["lop"], "box_w": w, "box_h": h, "dac": dac, "n_manh": len(cs),
            "lech": r["lech"] if r else None, "dai_rong": r["dai_rong"] if r else None}


def main():
    import kiem_luat as K
    L = list(K.G_ds_full())
    print(len(L), "mask", flush=True)
    with ProcessPoolExecutor(max_workers=6) as ex:
        R = [r for r in ex.map(do, L, chunksize=8) if r]
    (OUT / "hinh_mask.json").write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    print(len(R), "đo xong")


if __name__ == "__main__":
    main()
