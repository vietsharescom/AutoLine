#!/usr/bin/env python3
"""Đặc tính nổi bật XƯỚC DỌC TRỤC (case 2 — Andy Tin #2657 / #2681 · `data/raw/linevue/Suoc doc`, 24 ảnh inspection_40 good).

Nhóm V = 24 ảnh Andy chỉ ↔ nhóm R = ảnh good CÙNG video inspection_40 còn lại có mask SAM (lo_X140F/dai_cap). Ảnh V không có mask
→ mask = dải cột trung vị của mask SAM cùng video. Đặc tính (trên mask co 0,15 sợi):
  vs / vt                vạch SÁNG / TỐI mảnh / sợi² (như khao_sat_vung_day_dac)
  doc_max_soi            vạch (sáng hoặc tối, top/black-hat ≥ 8 L*) CHẠY THẲNG ĐỨNG: gộp ngang 5 px → mỗi cột đếm số hàng có vạch;
                         lấy cột cao nhất, đổi ra sợi — xước dọc trục đi thẳng, sợi xoắn đi chéo nên cắt cột rất ngắn
  doc_lien_soi           đoạn LIỀN dài nhất ở cột đó (cho khe ≤ 0,5 sợi)
  so_duong_doc           số cột-vạch (cách nhau ≥ 1 sợi) có ≥ 3 sợi chiều dài — đếm "line"
  tong_doc_soi           tổng chiều dài các đường dọc ≥ 1 sợi (≈ "gom lại" của luật QĐ 396)
→ runs/STAGE1/khao_sat_suoc_doc/{do.csv, auc.csv}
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
import khao_sat_vung_day_dac as KV  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
V_DIR = KHO / "Suoc doc"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_suoc_doc"
SOI = 69.3
VIDEO = "inspection_40"


def duong_doc(line: np.ndarray, m: np.ndarray) -> dict:
    H = line.shape[0]
    g = cv2.dilate(line.astype(np.uint8), np.ones((1, 5), np.uint8)).astype(bool) & m
    cot = g.sum(0).astype(float)
    if cot.max() == 0:
        return {"doc_max_soi": 0.0, "doc_lien_soi": 0.0, "so_duong_doc": 0, "tong_doc_soi": 0.0}
    x = int(cot.argmax())
    col = g[:, x]
    khe, run, best, cur = int(0.5 * SOI), 0, 0, 0
    gap = 0
    for v in col:
        if v:
            cur += 1 + gap if cur else 1
            gap = 0
        else:
            gap += 1
            if gap > khe:
                cur, gap = 0, 0
        best = max(best, cur)
    # đường dọc: cực đại cục bộ cách nhau ≥ 1 sợi
    so, tong, da = 0, 0.0, []
    for x in np.argsort(-cot):
        if cot[x] < SOI:
            break
        if any(abs(x - y) < SOI for y in da):
            continue
        da.append(x)
        tong += cot[x] / SOI
        so += cot[x] >= 3 * SOI
    return {"doc_max_soi": round(cot.max() / SOI, 3), "doc_lien_soi": round(best / SOI, 3), "so_duong_doc": int(so), "tong_doc_soi": round(tong, 3)}


def do(arg):
    p, mpath, band, nhom = arg
    m = cv2.imread(str(mpath), 0) if mpath else None
    if m is None:
        m = np.zeros((1080, 1920), np.uint8)
        m[:, band[0]:band[1]] = 1
        nguon = "trung_vi_video"
    else:
        nguon = "sam"
    m = m > 0
    r = {"anh": p.name, "nhom": nhom, "nguon_mask": nguon} | KV.dac_trung(p, m)
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    mm = cv2.erode(m.astype(np.uint8), np.ones((21, 21), np.uint8)).astype(bool)
    th = L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KV.K)
    bh = cv2.morphologyEx(L, cv2.MORPH_CLOSE, KV.K) - L
    return r | duong_doc((th >= 8) | (bh >= 8), mm)


def main():
    import pandas as pd
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    v_ten = mau_andy.ten("Suoc doc")
    xs = []
    viec = []
    for a in ds:
        if VIDEO not in a["path"]:
            continue
        mp = X140F / "dai_cap" / "mask" / f"{a['ma']}.png"
        mk = cv2.imread(str(mp), 0)
        if mk is not None:
            c = np.where((mk > 0).mean(0) > 0.5)[0]
            if len(c):
                xs.append((c.min(), c.max()))
        if a["thu_muc"] == "good":
            ten = Path(a["path"]).name
            viec.append((KHO / a["path"], mp, None, "V" if ten in v_ten else "R"))
    band = (int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs])))
    thieu = sorted(v_ten - {Path(x[0]).name for x in viec})
    viec += [(mau_andy.duong("Suoc doc")[0].parent / t, None, band, "V") for t in thieu]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(do, viec))
    df = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    V, R = df[df.nhom == "V"], df[df.nhom == "R"]
    res = []
    rng = np.random.default_rng(20261120)
    for c in [c for c in df.columns if c not in ("anh", "nhom", "nguon_mask")]:
        A = KV.auc(V[c], R[c])
        bs = [KV.auc(V[c].sample(len(V), replace=True, random_state=int(rng.integers(1e9))),
                     R[c].sample(len(R), replace=True, random_state=int(rng.integers(1e9)))) for _ in range(500)]
        res.append({"dac_tinh": c, "auc": round(A, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                    "V_p10": round(float(V[c].quantile(0.1)), 3), "V_p50": round(float(V[c].median()), 3),
                    "R_p50": round(float(R[c].median()), 3), "R_p90": round(float(R[c].quantile(0.9)), 3)})
    res = sorted(res, key=lambda r: -abs(r["auc"] - 0.5))
    pd.DataFrame(res).to_csv(OUT / "auc.csv", index=False, encoding="utf-8")
    print(f"V {len(V)} ảnh ({len(thieu)} mask trung vị video {band}) · R {len(R)} ảnh good {VIDEO} còn lại")
    for r in res:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
