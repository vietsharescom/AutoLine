#!/usr/bin/env python3
"""Mài mòn BIÊN PHẢI — đo TRONG CÙNG ẢNH theo vùng Andy khoanh (Andy Tin #2683–#2685, `data/raw/linevue/Abrassion`).

Vùng Andy (chuyển từ ảnh chụp, đơn vị hàng ảnh gốc) ghi trong VUNG dưới đây. Dải biên phải = 87 px (~1,25 sợi cáp A) tính từ mép phải
dải cáp (dò theo độ màu thấp trong 700–1250 px). Đối chứng = cùng dải biên, các hàng KHÔNG nằm trong vùng Andy (≥ 40 hàng).
Đặc tính: vạch sáng mảnh / sợi² · % rãnh tối mảnh · % năng lượng vân mịn (bỏ nền σ 3) theo hướng DỌC trục (gradient ngang ±10°)
· cường độ vân mịn · nhám · L* p90.
    python scripts/do_mai_mon_bien.py   → runs/STAGE1/khao_sat_abrasion_bien/trong_anh.csv
"""
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import mau_andy  # noqa: E402
import khao_sat_vung_day_dac as KV  # noqa: E402

D = ROOT / "data" / "raw" / "linevue" / "Abrassion"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_abrasion_bien" / "trong_anh.csv"
BAND, SOI = 87, 69.3
VUNG = {  # tên ảnh → [(y0, y1)] vùng Andy khoanh ở biên phải (Tin #)
    "val_normal_new_inspection_04_unspecified_f00005266_000421.jpg": [(0, 552), (758, 1080)],   # #2683
    "val_normal_new_inspection_04_unspecified_f00013758_000297.jpg": [(0, 554)],                # #2684
    "val_normal_new_inspection_04_unspecified_f00008226_000070.jpg": [(0, 519), (643, 1080)],   # #2685
    "val_normal_new_inspection_04_unspecified_f00013614_000818.jpg": [(0, 568), (790, 1080)],   # #2685
}


def mep_cap(lab):
    C = np.convolve(np.median(np.hypot(lab[:, :, 1], lab[:, :, 2]), 0), np.ones(9) / 9, "same")
    ok = np.where(C < 14)[0]
    ok = ok[(ok > 700) & (ok < 1250)]
    return int(ok.min()), int(ok.max())


def do_vung(L, rows, x0, x1):
    m = np.zeros_like(L, bool)
    for a, b in rows:
        m[a:b, x0:x1] = True
    th = (L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KV.K)) >= 8
    bh = (cv2.morphologyEx(L, cv2.MORPH_CLOSE, KV.K) - L) >= 8
    lap = np.abs(cv2.Laplacian(L, cv2.CV_32F))
    hp = L - cv2.GaussianBlur(L, (0, 0), 3)
    gx, gy = cv2.Sobel(hp, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(hp, cv2.CV_32F, 0, 1, ksize=3)
    e = (gx ** 2 + gy ** 2)[m]
    ang = (np.degrees(np.arctan2(gy, gx)) % 180)[m]
    doc = (ang <= 10) | (ang >= 170)
    return {"vach_sang": KV._thanh(th & m, True).sum() / (m.sum() / SOI ** 2), "ranh_toi_pct": bh[m].mean() * 100,
            "van_doc_pct": (e * doc).sum() / e.sum() * 100, "cuong_do_van": float(np.sqrt(e).mean()),
            "nham": float(lap[m].mean()), "L_p90": float(np.percentile(L[m], 90))}


def main():
    import pandas as pd
    rows = []
    for ten, vs in VUNG.items():
        lab = cv2.cvtColor(cv2.imread(str(mau_andy.duong("Abrassion")[0].parent / ten)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
        L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
        c0, c1 = mep_cap(lab)
        x0 = c1 - BAND
        co = np.zeros(1080, bool)
        for a, b in vs:
            co[a:b] = True
        doi = []
        y = 0
        while y < 1080:  # đoạn liền không khoanh
            if not co[y]:
                s = y
                while y < 1080 and not co[y]:
                    y += 1
                if y - s >= 40:
                    doi.append((s, y))
            y += 1
        rows.append({"anh": ten[-22:-4], "vung": "andy", "so_hang": int(co.sum())} | do_vung(L, vs, x0, c1))
        if doi:
            rows.append({"anh": ten[-22:-4], "vung": "doi_chung", "so_hang": sum(b - a for a, b in doi)} | do_vung(L, doi, x0, c1))
        g0 = c0 + int(0.4 * (c1 - c0))
        rows.append({"anh": ten[-22:-4], "vung": "giua_cap", "so_hang": 1080} | do_vung(L, [(0, 1080)], g0, g0 + BAND))
    df = pd.DataFrame(rows).round(2)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False, encoding="utf-8")
    print(df.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
