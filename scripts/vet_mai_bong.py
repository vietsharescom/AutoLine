#!/usr/bin/env python3
"""Vệt MÉP SỢI MÀI BÓNG (Andy Tin #2672 / #2673 — box 1 Y143-24): phân bố trên cáp lớn → ngưỡng.

Mỗi ảnh `Big cable` (dò cáp đúng, rộng ≤ 700 px): chia dải cáp thành ô 44 px ngang × 470 hàng dọc; mỗi ô:
  rong       bề rộng nửa đỉnh của vệt sáng nhất mỗi hàng (trung vị, px)
  tuong_phan đỉnh − trung vị hàng (trung vị)
  lien       tỉ lệ hàng có tương phản ≥ 20
    python scripts/vet_mai_bong.py → runs/STAGE1/khao_sat_cap_lon/vet_mai_bong.csv + in phân vị + hạng box 1
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import mau_andy  # noqa: E402
from khao_sat_mau_soi import dai_cap  # noqa: E402

THU_MUC = ROOT / "data" / "raw" / "linevue" / "Big cable"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_cap_lon"
O_NGANG, O_DOC = 44, 470
BOX1 = ("val_normal_old_old_video_4_k_655xxx_win_20240617_13_43_40_pro_unspecified_f00010740_000359.jpg", 1050, 569)


def vach(Ls: np.ndarray) -> tuple[float, float, float]:
    W, C = [], []
    for row in Ls:
        i = int(row.argmax())
        m = float(np.median(row))
        h = (row[i] + m) / 2
        a = i
        while a > 0 and row[a] > h:
            a -= 1
        b = i
        while b < len(row) - 1 and row[b] > h:
            b += 1
        W.append(b - a)
        C.append(row[i] - m)
    C = np.array(C)
    return float(np.median(W)), float(np.median(C)), float((C >= 20).mean())


def do_anh(p: Path) -> list[dict]:
    L = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)[:, :, 0]
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    dc = dai_cap(lab)
    if dc is None or dc[1] - dc[0] > 700:
        return []
    Ls = cv2.GaussianBlur(L, (0, 0), 0.8)
    C = np.hypot(lab[:, :, 1], lab[:, :, 2])
    nen = C > 14  # nền MÀU (cây / đất) — ô lẫn nền cho tương phản giả ở mép cáp; không dùng L tối (rãnh sợi cũng tối)
    x0, x1 = dc
    x0, x1 = x0 + int(0.15 * (x1 - x0)), x1 - int(0.15 * (x1 - x0))  # bỏ biên (sáng một phía do hướng sáng — Tin #2671)
    out = []
    for y in range(0, L.shape[0] - O_DOC + 1, O_DOC // 2):
        for x in range(x0, x1 - O_NGANG + 1, O_NGANG // 2):
            r, c, l = vach(Ls[y:y + O_DOC, x:x + O_NGANG])
            out.append({"anh": p.name, "x": x, "y": y, "rong": r, "tuong_phan": round(c, 2), "lien": round(l, 3),
                        "nen_ti": round(float(nen[y:y + O_DOC, x:x + O_NGANG].mean()), 3)})
    return out


def main():
    import pandas as pd
    fs = mau_andy.duong("Big cable")
    with ProcessPoolExecutor() as ex:
        rows = [r for rs in ex.map(do_anh, fs, chunksize=4) for r in rs]
    df = pd.DataFrame(rows)
    df = df[df.nen_ti <= 0.02]  # ô nằm trọn trên cáp
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "vet_mai_bong.csv", index=False, encoding="utf-8")
    p = mau_andy.duong("Big cable")[0].parent / BOX1[0]
    Ls = cv2.GaussianBlur(cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)[:, :, 0], (0, 0), 0.8)
    r, c, l = vach(Ls[BOX1[2]:BOX1[2] + O_DOC, BOX1[1]:BOX1[1] + O_NGANG])
    print(f"{df.anh.nunique()} ảnh · {len(df)} ô")
    for k, v in (("rong", r), ("tuong_phan", c), ("lien", l)):
        q = [round(float(df[k].quantile(x)), 2) for x in (0.5, 0.9, 0.95, 0.99)]
        print(f"{k:10s} p50 / p90 / p95 / p99 {q} · box 1 {v:.2f} (hạng {(df[k] < v).mean() * 100:.1f} %)")
    for tp, li, rw in ((30, 0.7, 7), (30, 0.6, 8), (25, 0.6, 8)):
        m = (df.tuong_phan >= tp) & (df.lien >= li) & (df.rong <= rw)
        print(f"tương phản ≥ {tp} & liền ≥ {li} & rộng ≤ {rw} px: {m.sum()} ô ({m.mean() * 100:.2f} %) · {df[m].anh.nunique()} / {df.anh.nunique()} ảnh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
