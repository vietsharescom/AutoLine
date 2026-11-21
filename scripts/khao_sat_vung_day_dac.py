#!/usr/bin/env python3
"""Đặc tính nổi bật VÙNG XƯỚC LI TI DÀY ĐẶC (Andy Tin #2676 — `data/raw/linevue/Vung day dac`, 22 ảnh inspection_05 good).

So 22 ảnh Andy chỉ (nhóm V) ↔ ảnh good CÙNG video inspection_05 còn lại (nhóm R — cùng cáp A, cùng ánh sáng) trên mask dải cáp SAM
(runs/STAGE1/lo_X140F/dai_cap/mask, co vào 0,15 sợi khỏi mép). Mỗi ảnh — toàn dải + Ô LỚN NHẤT (cửa sổ 1,5 × 4 sợi, vùng dày đặc là cục bộ):
  vs     vạch SÁNG mảnh / sợi² (top-hat 7 px ≥ 8 L*, dài ≥ 3 × rộng)      vt   vạch TỐI mảnh / sợi² (black-hat)
  pxs    % pixel vạch sáng                                                  nham |Laplace| (σ 0,8)
  cs     chấm sáng nhỏ / sợi² (3–150 px, không dài)                         ct   chấm tối nhỏ / sợi²
  p90    L* p90 · coh độ đồng hướng vân (σ 2)
AUC V ↔ R từng đặc tính (+ KTC 95 % bootstrap theo ảnh). Lưu runs/STAGE1/khao_sat_vung_day_dac/{do.csv, auc.csv}.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import mau_andy  # noqa: E402
KHO = ROOT / "data" / "raw" / "linevue"
V_DIR = KHO / "Vung day dac"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_vung_day_dac"
SOI = 69.3  # cáp A
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))


def _thanh(mask_bin: np.ndarray, dai: bool) -> np.ndarray:
    """1 điểm tâm / thành phần: dai=True → vạch (dài ≥ 3 × rộng, ≥ 6 px) · False → chấm (3–150 px, không dài)."""
    n, lb, st, _ = cv2.connectedComponentsWithStats(mask_bin.astype(np.uint8), 8)
    out = np.zeros(mask_bin.shape, np.uint8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        ok = (a >= 6 and max(w, h) >= 3 * min(w, h)) if dai else (3 <= a <= 150 and max(w, h) <= 25 and max(w, h) < 3 * min(w, h))
        if ok:
            out[y + h // 2, x + w // 2] = 1
    return out


def dac_trung(p: Path, m: np.ndarray) -> dict:
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    m = cv2.erode(m.astype(np.uint8), np.ones((int(0.15 * SOI) * 2 + 1,) * 2, np.uint8)).astype(bool)
    th = L - cv2.morphologyEx(L, cv2.MORPH_OPEN, K)
    bh = cv2.morphologyEx(L, cv2.MORPH_CLOSE, K) - L
    sang, toi = (th >= 8) & m, (bh >= 8) & m
    vs, vt = _thanh(sang, True), _thanh(toi, True)
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    cs, ct = _thanh(((L - nen) >= 12) & m, False), _thanh(((nen - L) >= 12) & m, False)
    lap = np.abs(cv2.Laplacian(L, cv2.CV_32F))
    gy, gx = np.gradient(cv2.GaussianBlur(lab[:, :, 0], (0, 0), 2))
    dt = m.sum() / SOI ** 2
    r = {"vs": vs.sum() / dt, "vt": vt.sum() / dt, "pxs": sang.sum() / m.sum() * 100, "cs": cs.sum() / dt, "ct": ct.sum() / dt,
         "nham": float(lap[m].mean()), "p90": float(np.percentile(lab[:, :, 0][m], 90))}
    jxx, jyy, jxy = (gx * gx)[m].mean(), (gy * gy)[m].mean(), (gx * gy)[m].mean()
    r["coh"] = float(np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-6))
    # Ô lớn nhất: cửa sổ 1,5 × 4 sợi, chỉ ô ≥ 80 % trong mask
    w, h = int(1.5 * SOI), int(4 * SOI)
    I = lambda a: cv2.integral(a.astype(np.float64))
    iM, iVS, iPX, iL = I(m), I(vs), I(sang), I(lap * m)
    best = {"o_vs": 0.0, "o_pxs": 0.0, "o_nham": 0.0}
    for y in range(0, L.shape[0] - h + 1, h // 4):
        for x in range(0, L.shape[1] - w + 1, w // 4):
            s = lambda ii: ii[y + h, x + w] - ii[y, x + w] - ii[y + h, x] + ii[y, x]
            n = s(iM)
            if n < 0.8 * w * h:
                continue
            best["o_vs"] = max(best["o_vs"], s(iVS) / (n / SOI ** 2))
            best["o_pxs"] = max(best["o_pxs"], s(iPX) / n * 100)
            best["o_nham"] = max(best["o_nham"], s(iL) / n)
    return {k: round(float(v), 3) for k, v in (r | best).items()}


def mask_du_phong(p: Path) -> np.ndarray | None:
    """Ảnh không có mask SAM: dải cột độ màu thấp (c_max 18 — mặt cáp inspection_05 ngả xanh trời), cắt trong 790–1180 px
    (mask SAM inspection_05: x0 p10–p90 807–870 · x1 1089–1154)."""
    from khao_sat_mau_soi import dai_cap
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    d = dai_cap(lab, c_max=18)
    if d is None:
        return None
    x0, x1 = max(d[0], 790), min(d[1], 1180)
    m = np.zeros(lab.shape[:2], bool)
    m[:, x0:x1] = True
    return m


def _mot(arg):
    p, mpath, nhom = arg
    m = cv2.imread(str(mpath), 0) if mpath else None
    nguon = "sam"
    if m is None or (m > 0).sum() < 1000:
        m, nguon = mask_du_phong(p), "du_phong"
        if m is None:
            return {"anh": p.name, "nhom": nhom, "loi": "không mask"}
    else:
        m = m > 0
    return {"anh": p.name, "nhom": nhom, "nguon_mask": nguon} | dac_trung(p, m)


def auc(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(((a[:, None] > b[None, :]).sum() + 0.5 * (a[:, None] == b[None, :]).sum()) / (len(a) * len(b)))


def main():
    import pandas as pd
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    v_ten = mau_andy.ten("Vung day dac")
    viec = []
    for a in ds:
        if "inspection_05" not in a["path"] or a["thu_muc"] != "good":
            continue
        ten = Path(a["path"]).name
        viec.append((KHO / a["path"], X140F / "dai_cap" / "mask" / f"{a['ma']}.png", "V" if ten in v_ten else "R"))
    thieu = v_ten - {Path(x[0]).name for x in viec}
    viec += [(mau_andy.duong("Vung day dac")[0].parent / t, None, "V") for t in sorted(thieu)]  # 5 ảnh V không thuộc X140F → mask dự phòng
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(_mot, viec))
    df = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    ok = df[df.get("loi").isna()] if "loi" in df else df
    V, R = ok[ok.nhom == "V"], ok[ok.nhom == "R"]
    rng = np.random.default_rng(20261120)
    res = []
    for c in [c for c in ok.columns if c not in ("anh", "nhom", "loi", "nguon_mask")]:
        A = auc(V[c], R[c])
        bs = [auc(V[c].sample(len(V), replace=True, random_state=int(rng.integers(1e9))), R[c].sample(len(R), replace=True, random_state=int(rng.integers(1e9)))) for _ in range(500)]
        res.append({"dac_tinh": c, "auc": round(A, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                    "V_p50": round(float(V[c].median()), 3), "R_p50": round(float(R[c].median()), 3),
                    "R_p90": round(float(R[c].quantile(0.9)), 3), "V_p10": round(float(V[c].quantile(0.1)), 3)})
    res = sorted(res, key=lambda r: -abs(r["auc"] - 0.5))
    pd.DataFrame(res).to_csv(OUT / "auc.csv", index=False, encoding="utf-8")
    print(f"V {len(V)} ảnh · R {len(R)} ảnh (good inspection_05 còn lại) · thiếu mask / không trong X140F: {len(thieu)} · lỗi {len(df) - len(ok)}")
    for r in res:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
