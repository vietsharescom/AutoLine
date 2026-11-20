"""Bộ 4 đặc trưng CẠNH cho vết xước (Andy Tin #2621 / #2622, phiên 67): Edge Energy + Edge Orientation +
Edge Spatial Distribution + Fiber Orientation. Đo lại từ MASK VẾT ĐÃ LƯU (EXP-140 v0.5 `mask_v5*/<ma>.npz`, nhãn = chỉ số
dòng vết + 1) + ảnh gốc + mask dải cáp — 0 USD, CPU, không chạy SAM lại.

Mỗi vết (vùng mask m, nền = vành rộng ~1 sợi quanh vết, cách vết 6 px, trong dải cáp, bỏ mọi vết khác):
  Sobel gx, gy (ảnh xám) · độ lớn mag = √(gx² + gy²) · tensor cấu trúc J = G_σ * [gx², gx·gy; gx·gy, gy²] (σ = 2 px)
  E  nang_luong   = mean(mag | vết) − mean(mag | nền)                       (= d_canh cũ, đo lại để cùng một bộ)
  F  huong_soi    = hướng sợi tại chỗ (°, 0–180): vuông góc gradient chủ đạo của tensor NỀN
     coh_soi      = độ rõ vân sợi ở nền (0 = không có hướng · 1 = vân thẳng một hướng)
  O  huong_canh   = hướng cạnh trong vết (°): vuông góc gradient chủ đạo của tensor VẾT (trọng số theo độ lớn)
     lech_canh_soi = |huong_canh − huong_soi| gập về 0–90° (0 = cạnh song song sợi như vân / khe sợi · 90 = cắt ngang sợi)
     coh_canh     = cạnh trong vết cùng một hướng đến đâu (0–1)
  S  ti_canh_bien = phần năng lượng cạnh nằm ở BIÊN vết (dải 2 px trong mép mask) / toàn vết (cao = vết chỉ có viền, lõi phẳng)
     mat_do_canh  = tỉ lệ pixel trong vết là "cạnh mạnh" (mag > p90 của nền)
     lien_tuc     = tỉ lệ chiều dài trục chính (PCA) của vết có cạnh mạnh (chia ô 2 px) — 1 = cạnh chạy suốt vết, thấp = đứt quãng
Box = vết có DIỆN TÍCH lớn nhất trong box (vết chính).
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOI = {"A": 69.3, "B": 56.0, "C": 43.6}            # px / sợi theo cáp (RPT-055 §1)
COT = ["nang_luong", "huong_soi", "coh_soi", "huong_canh", "lech_canh_soi", "coh_canh", "ti_canh_bien", "mat_do_canh", "lien_tuc"]


def _huong(jxx: float, jyy: float, jxy: float) -> tuple[float, float]:
    """(hướng cấu trúc °0–180 = vuông góc gradient chủ đạo, coherence 0–1)."""
    g = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))           # hướng gradient chủ đạo
    coh = float(np.sqrt((jxx - jyy) ** 2 + 4 * jxy * jxy) / max(jxx + jyy, 1e-9))
    return float((g + 90) % 180), coh


KHE = 6   # px bỏ giữa vết và vành nền: Sobel 3 × 3 + làm mờ tensor σ = 2 lan ~6 px → không để mép vết lẫn vào "nền" (test bắt)


def vanh_nen(m: np.ndarray, hop_le: np.ndarray, soi: float, khe: int = KHE) -> np.ndarray:
    """Vành nền rộng ~1 sợi quanh vết, CÁCH vết `khe` px, chỉ trong `hop_le` (dải cáp, không vết khác)."""
    from scipy import ndimage as ndi
    return ndi.binary_dilation(m, iterations=max(khe + 2, int(soi))) & ~ndi.binary_dilation(m, iterations=khe) & hop_le


def lech_goc(a: float, b: float) -> float:
    """Lệch hai hướng (0–180°) gập về 0–90°."""
    d = abs(a - b) % 180
    return float(min(d, 180 - d))


def do_vet(gray: np.ndarray, m: np.ndarray, nen: np.ndarray) -> dict | None:
    """Đo 4 nhóm đặc trưng cho 1 vết. gray float32, m / nen bool cùng cỡ. Thiếu điểm → None."""
    import cv2
    from scipy import ndimage as ndi
    if m.sum() < 20 or nen.sum() < 50:
        return None
    gx, gy = cv2.Sobel(gray, cv2.CV_32F, 1, 0), cv2.Sobel(gray, cv2.CV_32F, 0, 1)
    mag = np.hypot(gx, gy)
    jxx, jyy, jxy = (cv2.GaussianBlur(v, (0, 0), 2.0) for v in (gx * gx, gy * gy, gx * gy))
    hs, coh_s = _huong(jxx[nen].sum(), jyy[nen].sum(), jxy[nen].sum())
    hc, coh_c = _huong(jxx[m].sum(), jyy[m].sum(), jxy[m].sum())
    tong = float(mag[m].sum())
    bien = m & ~ndi.binary_erosion(m, iterations=2)
    nguong = float(np.percentile(mag[nen], 90))
    manh = (mag > nguong) & m
    ys, xs = np.nonzero(m)
    P = np.c_[xs - xs.mean(), ys - ys.mean()].astype(float)
    truc = np.linalg.svd(P, full_matrices=False)[2][0]                   # trục chính của vết
    t = P @ truc
    tm = t[manh[ys, xs]]
    n_o = max(1, int((t.max() - t.min()) // 2) + 1)
    phu = len(np.unique(((tm - t.min()) // 2).astype(int))) / n_o if len(tm) else 0.0
    return {"nang_luong": float(mag[m].mean() - mag[nen].mean()), "huong_soi": hs, "coh_soi": coh_s, "huong_canh": hc,
            "lech_canh_soi": lech_goc(hc, hs), "coh_canh": coh_c, "ti_canh_bien": float(mag[bien].sum()) / max(tong, 1e-9),
            "mat_do_canh": float(manh.sum() / m.sum()), "lien_tuc": float(min(1.0, phu))}


@lru_cache(maxsize=4)
def _vet_lo(lo: str) -> tuple:
    ten = "vet_full" if lo == "X140F" else f"vet_{lo}"
    v = json.loads((ROOT / f"runs/ALN-EXP-140/{ten}.json").read_text(encoding="utf-8"))["vet"]
    theo_box = {}
    for i, r in enumerate(v):
        theo_box.setdefault(r["box"], []).append((i, r))
    return v, theo_box


def do_box(rows: list[dict]) -> list[dict]:
    """rows = khao_sat_xuoc.nhan_box_tat_ca() (cần lo_do · ma_do · box_do · path · cap). Trả rows + 9 cột COT (NaN nếu không đo được)."""
    import cv2
    from PIL import Image
    from scipy import ndimage as ndi
    out, cache = [], {}
    for r in rows:
        kq = {k: np.nan for k in COT}
        lo, ma = r["lo_do"], r["ma_do"]
        _, theo_box = _vet_lo(lo)
        vets = theo_box.get(r["box_do"], [])
        mk_dir = ROOT / ("runs/ALN-EXP-140/mask_v5" if lo == "X140F" else f"runs/ALN-EXP-140/mask_v5_{lo}")
        if vets and (mk_dir / f"{ma}.npz").exists():
            if (lo, ma) not in cache:
                nhan = np.load(mk_dir / f"{ma}.npz")["nhan"]
                gray = cv2.cvtColor(np.asarray(Image.open(ROOT / "data/raw/linevue" / r["path"]).convert("RGB")), cv2.COLOR_RGB2GRAY).astype(np.float32)
                q = ROOT / f"runs/STAGE1/lo_{lo}/dai_cap/mask/{ma}.png"
                cap = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones(gray.shape, bool)
                cache = {(lo, ma): (nhan, gray, cap)}
            nhan, gray, cap = cache[(lo, ma)]
            i, _ = max(vets, key=lambda iv: float(iv[1].get("dt") or 0))       # vết chính = diện tích lớn nhất
            m = nhan == i + 1
            if m.any():
                soi = SOI.get(r.get("cap") or "A", 69.3)
                nen = vanh_nen(m, cap & (nhan == 0), soi)
                kq.update(do_vet(gray, m, nen) or {})
        out.append({**r, **kq})
    return out


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import khao_sat_xuoc as K
    import pandas as pd
    d = pd.DataFrame(do_box(K.nhan_box_tat_ca()))
    p = ROOT / "runs/STAGE1/khao_sat_xuoc/v2/dac_trung_canh.csv"
    d.to_csv(p, index=False, encoding="utf-8-sig")
    print(len(d), "box ·", int(d.nang_luong.notna().sum()), "đo được →", p)
    print(d[["nang_luong", "d_canh"]].corr().round(3))
