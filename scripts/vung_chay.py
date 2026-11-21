#!/usr/bin/env python3
"""Vùng KIM LOẠI CHẢY lan trên mặt cáp (Andy Tin #2697 — `anomaly/Welded`, 2 ảnh inspection_49): đo theo CỬA SỔ trên dải cáp.

Đặc tính mỗi cửa sổ (160 × 460 px ≈ 2,3 × 6,6 sợi cáp A):
  nut_pct   % pixel đường nứt tối mảnh (black-hat 7 px ≥ 8 L*)          entropy   entropy hướng vân mịn (18 ngăn) — nứt không theo sợi
  coh       đồng hướng vân (σ 3 bỏ nền)                                   nham      |Laplace| trung bình
    python scripts/vung_chay.py   → runs/STAGE1/khao_sat_mau_andy/welded/cua_so.csv (Welded ↔ good X140F mẫu ↔ deposit k cao)
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
KHO = ROOT / "data" / "raw" / "linevue"
W, H = 160, 460
K7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))


def cua_so(p: Path, x0: int, x1: int, nhom: str) -> list[dict]:
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    bh = (cv2.morphologyEx(L, cv2.MORPH_CLOSE, K7) - L) >= 8
    hp = L - cv2.GaussianBlur(L, (0, 0), 3)
    gx, gy = cv2.Sobel(hp, cv2.CV_32F, 1, 0), cv2.Sobel(hp, cv2.CV_32F, 0, 1)
    e = gx ** 2 + gy ** 2
    ang = np.degrees(np.arctan2(gy, gx)) % 180
    lap = np.abs(cv2.Laplacian(L, cv2.CV_32F))
    out = []
    for y in range(0, L.shape[0] - H + 1, H // 2):
        for x in range(x0, x1 - W + 1, W // 2):
            R = (slice(y, y + H), slice(x, x + W))
            h, _ = np.histogram(ang[R], bins=18, range=(0, 180), weights=e[R])
            pr = h / max(h.sum(), 1e-9)
            jxx, jyy, jxy = (gx * gx)[R].mean(), (gy * gy)[R].mean(), (gx * gy)[R].mean()
            out.append({"anh": p.name, "nhom": nhom, "x": x, "y": y, "nut_pct": float(bh[R].mean() * 100),
                        "entropy": float(-(pr * np.log(pr + 1e-12)).sum() / np.log(18)),
                        "coh": float(np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-9)), "nham": float(lap[R].mean())})
    return out


def _mot(a):
    return cua_so(*a)


def main():
    import pandas as pd
    ds = json.loads((ROOT / "runs/STAGE1/lo_X140F/danh_sach.json").read_text(encoding="utf-8"))["anh"]
    rng = np.random.default_rng(20261120)
    viec = [(p, 860, 1100, "welded") for p in sorted((KHO / "anomaly" / "Welded").glob("*.jpg"))]
    good = [a for a in ds if a["thu_muc"] == "good" and a.get("cap", "A") in ("A", None)]
    for a in rng.choice(good, 80, replace=False):
        mk = cv2.imread(str(ROOT / f"runs/STAGE1/lo_X140F/dai_cap/mask/{a['ma']}.png"), 0)
        if mk is None:
            continue
        c = np.where((mk > 0).mean(0) > 0.5)[0]
        if len(c) > 150:
            viec.append((KHO / a["path"], int(c.min()) + 20, int(c.max()) - 20, "good"))
    dk = ROOT / "runs/STAGE1/khao_sat_mau_andy/anomaly_Deposit_cung_mask/diem_k.csv"
    if dk.exists():
        d = pd.read_csv(dk)
        for t in d[(d.nhom == "V") & (d.k >= 10)].anh:
            viec.append((KHO / "anomaly" / "Deposit" / t, 860, 1100, "deposit_nang"))
    with ProcessPoolExecutor() as ex:
        rows = [r for rs in ex.map(_mot, viec, chunksize=2) for r in rs]
    df = pd.DataFrame(rows)
    out = ROOT / "runs/STAGE1/khao_sat_mau_andy/welded"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "cua_so.csv", index=False, encoding="utf-8")
    for g, x in df.groupby("nhom"):
        print(g, x.anh.nunique(), "ảnh", len(x), "ô ·", {c: [round(float(x[c].quantile(q)), 3) for q in (0.5, 0.9, 0.99)] for c in ("nut_pct", "entropy", "coh", "nham")},
              "· max", {c: round(float(x[c].max()), 3) for c in ("nut_pct", "entropy", "nham")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
