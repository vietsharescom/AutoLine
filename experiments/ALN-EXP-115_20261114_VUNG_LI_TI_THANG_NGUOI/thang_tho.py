"""EXP-115 bổ sung (Andy Tin #1540 "xem chỉnh ngưỡng lại cho đạt … con người không quá zoom vào như máy"): quét thang THÔ hơn
(T 8 · 10 · 12 · 15 · 20 px / sợi) + 2 số đo nhìn tổng thể ở thang thô: phủ = tỉ lệ diện tích box có |z| ≥ 2 · sd = độ lệch chuẩn z trong box.
Ngưỡng 1 số chọn bỏ-1-video (không chọn trên chính video thử). Tập A như thang_nguoi.py. Mô tả bổ sung — phải kiểm tập mới.

  python experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/thang_tho.py
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import thang_nguoi as TN  # noqa: E402

T_LIST = (8, 10, 12, 15, 20)


def tho(x, T, Qm):
    k = TN.do(x, T, Qm)
    im = cv2.imread(x["path"])
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
    s = T / x["soi"]
    g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    box = [v * s for v in x["box"]]
    nen = TN.M.cua_so_nen(box, g.shape, None)
    px = np.concatenate([TN.M.cat(g, b).ravel() for b in nen])
    med, mad = np.median(px), 1.4826 * np.median(np.abs(px - np.median(px))) + 1e-6
    c = (TN.M.cat(g, box) - med) / mad
    return k | {"phu": float((np.abs(c) >= 2).mean()) if c.size else 0.0, "sd": float(c.std()) if c.size else 0.0}


def nguong_lovo(D, c):
    """Ngưỡng 1 số (chiều V ≥) chọn trên video còn lại, áp video giữ lại → TP / FP / FN."""
    tp = fp = fn = 0
    for v in sorted({d["video"] for d in D}):
        tr = [d for d in D if d["video"] != v]
        best = None
        for t in sorted({d[c] for d in tr}):
            p = np.array([d[c] >= t for d in tr])
            y = np.array([d["nhan"] == "V" for d in tr])
            if not y.any() or y.all():
                continue
            ba = 0.5 * (p[y].mean() + (~p[~y]).mean())
            if best is None or ba > best[0]:
                best = (ba, t)
        if best is None:
            continue
        for d in D:
            if d["video"] == v:
                q, y = d[c] >= best[1], d["nhan"] == "V"
                tp += q and y
                fp += q and not y
                fn += (not q) and y
    return {"P_V": round(tp / max(tp + fp, 1), 3), "R_V": round(tp / max(tp + fn, 1), 3), "TP": tp, "FP": fp, "FN": fn}


def main():
    X = TN.tap_A()
    ket = {}
    for T in T_LIST:
        D = [x | tho(x, T, TN.Q) for x in X]
        r = {}
        for c in ("N", "B", "H", "phu", "sd"):
            a = TN.M.auc([d[c] for d in D if d["nhan"] == "V"], [d[c] for d in D if d["nhan"] == "R"])
            r[c] = {"auc": None if a is None else round(a, 3)} | nguong_lovo(D, c)
        ket[T] = r
        print(T, {c: (v["auc"], v["P_V"], v["R_V"]) for c, v in r.items()}, flush=True)
    (ROOT / "runs/ALN-EXP-115/thang_tho.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
