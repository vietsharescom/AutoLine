#!/usr/bin/env python3
"""Khảo sát xu hướng bề mặt cáp LỚN (Andy Tin #2671 — thư mục `data/raw/linevue/Big cable`, 127 ảnh good, old_video 2 / 3 / 4).

Andy thấy khi quét: (1) chấm nhỏ rải rác · (2) chấm đen nhiều, nhất là HAI BIÊN cáp hay trong KHE giữa hai sợi (có thể mốc)
· (3) mài mòn sáng lên dọc CẠNH cáp. James + Andy: loại này ĐẠT. Câu hỏi: xu hướng / tính chất đặc biệt + mức của box mài mòn Y143-24.

Mỗi ảnh, trong dải cáp (khao_sat_mau_soi.dai_cap), chia 3 vùng ngang: BIÊN TRÁI 15 % · GIỮA · BIÊN PHẢI 15 %:
  cham_toi / cham_sang   chấm nhỏ (3–150 px, không dài) tối / sáng hơn nền 15 × 15 ≥ 12 L*, đếm / sợi² theo vùng
  cham_toi_khe           phần chấm tối nằm trong KHE (pixel nền tối nhất 25 % của cáp)
  sang_canh              L* p90 biên − L* trung vị giữa (mài mòn sáng dọc cạnh) · hang_sang_canh = tỉ lệ hàng có biên sáng hơn giữa ≥ 15 L*
    python scripts/khao_sat_cap_lon.py → runs/STAGE1/khao_sat_cap_lon/do.csv + tom_tat.json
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
from khao_sat_mau_soi import dai_cap  # noqa: E402

THU_MUC = ROOT / "data" / "raw" / "linevue" / "Big cable"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_cap_lon"
SOI = 56.0  # cáp B (configs/chuan_v02_khoa.yaml soi_px_theo_cap)
BIEN = 0.15


def cham(L: np.ndarray, toi: bool) -> np.ndarray:
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    m = ((nen - L) >= 12) if toi else ((L - nen) >= 12)
    n, lb, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    ok = np.zeros(n, bool)
    ok[1:] = (st[1:, 4] >= 3) & (st[1:, 4] <= 150) & (np.maximum(st[1:, 2], st[1:, 3]) <= 25)
    tam = np.zeros_like(m, dtype=np.uint8)
    for i in np.nonzero(ok)[0]:
        x, y = int(st[i, 0] + st[i, 2] // 2), int(st[i, 1] + st[i, 3] // 2)
        tam[y, x] = 1
    return tam.astype(bool)  # 1 điểm / chấm


def do_anh(p: Path) -> dict:
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    dc = dai_cap(lab)
    r = {"anh": p.name, "video": p.name.split("_k_")[0].replace("val_normal_old_old_", "")}
    if dc is None:
        return r | {"rong_cap": None}
    x0, x1 = dc
    L = lab[:, x0:x1, 0]
    w = x1 - x0
    b = max(1, int(w * BIEN))
    vung = {"bien_trai": slice(0, b), "giua": slice(b, w - b), "bien_phai": slice(w - b, w)}
    ct, cs = cham(L, True), cham(L, False)
    khe = L < np.percentile(cv2.GaussianBlur(L, (0, 0), 3), 25)
    r |= {"rong_cap": int(w)}
    for k, sl in vung.items():
        dt = L[:, sl].size / SOI ** 2
        r[f"cham_toi_{k}"] = round(ct[:, sl].sum() / dt, 2)
        r[f"cham_sang_{k}"] = round(cs[:, sl].sum() / dt, 2)
    r["cham_toi_tong"] = round(ct.sum() / (L.size / SOI ** 2), 2)
    r["cham_toi_khe_ti"] = round(float((ct & khe).sum() / max(ct.sum(), 1)), 3)
    giua = np.median(L[:, vung["giua"]], 1)
    for k in ("bien_trai", "bien_phai"):
        p90 = np.percentile(L[:, vung[k]], 90, axis=1)
        r[f"sang_canh_{k}"] = round(float(np.median(p90 - giua)), 2)
        r[f"hang_sang_canh_{k}"] = round(float(((p90 - giua) >= 15).mean()), 3)
    return r


def main():
    import pandas as pd
    fs = mau_andy.duong("Big cable")
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(do_anh, fs, chunksize=8))
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    cot = [c for c in df.columns if c.startswith(("cham", "sang", "hang")) or c == "rong_cap"]
    tt = {"so_anh": len(df), "khong_thay_cap": int(df.rong_cap.isna().sum()),
          "toan_bo": {c: [round(float(df[c].quantile(q)), 3) for q in (0.1, 0.5, 0.9)] for c in cot},
          "theo_video": {v: {c: round(float(g[c].median()), 3) for c in cot} | {"n": len(g)} for v, g in df.groupby("video")}}
    (OUT / "tom_tat.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tt, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
