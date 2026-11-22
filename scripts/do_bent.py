#!/usr/bin/env python3
"""Đo BENT STRAND theo định nghĩa Andy (Tin #2845): "sợi bung ra CHỒNG lên sợi khác, HỞ sợi, và góc KHE xéo chứ không song song như space strand".
CHỈ LINEVUE · 0 USD · EXPLORATORY · lớp hiếm — đo từng ảnh Andy dán / thư mục `anomaly/Bent strand` (bỏ inspection_14 — CA-061 / 062).

Cách đo (mức đoạn khe):
  1. Khe giữa sợi = black-hat 11 px ≥ 12 L* trong dải cáp (mép cáp dò theo cột, bỏ 12 px sát viền) → đoạn thẳng Hough (≥ 60 px).
  2. goc_lech   = |góc đoạn − góc xoắn trung vị| (độ). Space strand: khe hở nhưng SONG SONG hướng xoắn (lệch ≈ 0).
  3. HIỆU ỨNG CHIẾU: sát viền cáp sợi xoắn nhìn dựng đứng hơn → so với đoạn CÙNG khoảng cách tới viền (5 ngăn theo bề rộng cáp)
     ở chỗ khác của chính ảnh: goc_vuot = goc_lech − trung vị goc_lech cùng ngăn. Bent ⇔ goc_vuot lớn (khe xéo bất thường).
  4. hở (nêm): bề rộng khe tối đo ở 3 điểm dọc đoạn (đầu · giữa · cuối) → nem = rộng max − rộng min (px) — khe nêm = sợi bung.

    python scripts/do_bent.py <ảnh.jpg> [...] [--vien=x0,x1]   → runs/STAGE1/khao_sat_mau_andy/bent/<tên>_{doan.csv, hinh.jpg}
"""
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / "bent"


def vien_cap(L):
    """Mép cáp: cột có độ sáng TB cao nhất liền khối quanh giữa ảnh (cáp sáng hơn nền) — thô, đủ cho ngăn theo bề rộng."""
    col = cv2.GaussianBlur(L, (0, 0), 3).mean(0)
    W = len(col)
    c = int(np.argmax(col[W // 4: 3 * W // 4])) + W // 4
    nguong = 0.6 * col[c]
    x0 = c
    while x0 > 0 and col[x0] >= nguong:
        x0 -= 1
    x1 = c
    while x1 < W - 1 and col[x1] >= nguong:
        x1 += 1
    return x0, x1


def rong_khe(bh, x, y, goc_rad, toi_da=25):
    """Bề rộng khe tối vuông góc với đoạn tại (x, y)."""
    nx, ny = np.cos(goc_rad), -np.sin(goc_rad)          # pháp tuyến (đoạn gần dọc)
    n = 0
    for s in (1, -1):
        for t in range(1, toi_da):
            xx, yy = int(round(x + s * t * nx)), int(round(y + s * t * ny))
            if not (0 <= yy < bh.shape[0] and 0 <= xx < bh.shape[1]) or not bh[yy, xx]:
                break
            n += 1
    return n + 1


def do(p: Path, x0=None, x1=None):
    import pandas as pd
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    L = cv2.cvtColor(im, cv2.COLOR_BGR2Lab)[:, :, 0].astype(np.float32)
    if x0 is None:
        x0, x1 = vien_cap(L)
    bh = cv2.morphologyEx(L, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) >= 12
    m = bh.astype(np.uint8) * 255
    m[:, :x0 + 12] = 0
    m[:, x1 - 12:] = 0
    seg = cv2.HoughLinesP(m, 1, np.pi / 360, 50, minLineLength=60, maxLineGap=6)
    if seg is None:
        return None
    seg = seg[:, 0]
    a = np.degrees(np.arctan2(seg[:, 2] - seg[:, 0], seg[:, 3] - seg[:, 1]))
    a = np.where(a > 90, a - 180, np.where(a < -90, a + 180, a))
    med = float(np.median(a))
    rows = []
    for s, g in zip(seg, a):
        xm = (s[0] + s[2]) / 2
        if abs(g) <= 1.5 and min(xm - x0, x1 - xm) <= 20:   # đường VIỀN cáp (thẳng đứng sát viền) — không phải khe (Tin #2846)
            continue
        ngan = int(np.clip((xm - x0) / max(x1 - x0, 1) * 5, 0, 4))
        gr = np.radians(g)
        r = [rong_khe(bh, s[0] + t * (s[2] - s[0]), s[1] + t * (s[3] - s[1]), gr) for t in (0.1, 0.5, 0.9)]
        rows.append({"x1": int(s[0]), "y1": int(s[1]), "x2": int(s[2]), "y2": int(s[3]), "goc": round(float(g), 1),
                     "goc_lech": round(abs(float(g) - med), 1), "ngan_vien": ngan, "rong_min": min(r), "rong_max": max(r), "nem": max(r) - min(r)})
    df = pd.DataFrame(rows)
    df["goc_vuot"] = (df.goc_lech - df.groupby("ngan_vien").goc_lech.transform("median")).round(1)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / f"{p.stem}_doan.csv", index=False, encoding="utf-8")
    vis = im.copy()
    for _, r in df.iterrows():
        c = (0, 0, 255) if r.goc_vuot >= 6 else ((0, 165, 255) if r.goc_lech >= 6 else (0, 255, 0))
        cv2.line(vis, (int(r.x1), int(r.y1)), (int(r.x2), int(r.y2)), c, 3)
    cv2.line(vis, (x0, 0), (x0, im.shape[0]), (255, 0, 0), 1)
    cv2.line(vis, (x1, 0), (x1, im.shape[0]), (255, 0, 0), 1)
    cv2.imwrite(str(OUT / f"{p.stem}_hinh.jpg"), vis[:, max(0, x0 - 60): x1 + 60])
    return {"anh": p.name, "vien": [int(x0), int(x1)], "goc_xoan": round(med, 1), "so_doan": len(df),
            "goc_vuot_max": float(df.goc_vuot.max()), "doan_goc_vuot_ge6": int((df.goc_vuot >= 6).sum()),
            "nem_max": int(df.nem.max()), "top": df.sort_values("goc_vuot", ascending=False).head(5).to_dict("records")}


def main() -> int:
    import json
    v = next((a.split("=")[1] for a in sys.argv if a.startswith("--vien=")), None)   # --vien=x0,x1 khi tự dò viền sai (nửa cáp trong bóng)
    x0, x1 = (int(t) for t in v.split(",")) if v else (None, None)
    for a in [a for a in sys.argv[1:] if not a.startswith("--")]:
        p = Path(a)
        if "inspection_14" in p.name:
            print(f"{p.name}: inspection_14 (Gold) — không đo (CA-061 / 062)")
            continue
        print(json.dumps(do(p, x0, x1), ensure_ascii=False, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
