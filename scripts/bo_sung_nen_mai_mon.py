#!/usr/bin/env python3
"""Bổ sung NỀN good cùng video cho ảnh `anomaly/Abrasion 3` thiếu good đã đo (Andy Tin #2737): đo `dac_trung` cho MỌI ảnh
good/ (thư mục gốc, không thư mục mẫu) + ảnh Abrasion 3 của các video đó — CÙNG một kiểu mask (dải cáp dò theo màu
`khao_sat_mau_soi.dai_cap`, không SAM) để V ↔ R không lệch mask. Video không có ảnh good (vd inspection_20 / _22) → ghi lại, bỏ.

    python scripts/bo_sung_nen_mai_mon.py   → runs/STAGE1/k_mai_mon_video/bo_sung_nen.csv (cột như do.csv: anh, video, nhom V / R, vt, o_vs, coh …)
"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/STAGE1/k_mai_mon_video"
V_DIR = KHO / "anomaly/Abrasion 3"
DA_CO = ROOT / "runs/STAGE1/khao_sat_mau_andy/anomaly_Abrasion_3_cung_mask/do.csv"


def video(ten: str) -> str:
    m = re.search(r"(inspection_\d+)", ten)
    return m.group(1) if m else "khac"


def _do(arg):
    import khao_sat_vung_day_dac as KS
    from khao_sat_mau_soi import dai_cap
    p, nhom = arg
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    d = dai_cap(lab)
    if d is None:
        return {"anh": p.name, "video": video(p.name), "nhom": nhom, "loi": "không dò được dải cáp"}
    m = np.zeros(lab.shape[:2], bool); m[:, d[0]:d[1]] = True
    return {"anh": p.name, "video": video(p.name), "nhom": nhom, "rong_cap": int(d[1] - d[0])} | KS.dac_trung(p, m)


def main() -> int:
    da = pd.read_csv(DA_CO)
    co_nen = set(da[da.nhom == "R"].video)
    can = sorted({video(p.name) for p in V_DIR.glob("*.jpg")} - co_nen)
    good = {v: sorted(KHO.glob(f"good/*{v}_*.jpg")) for v in can}
    viec = []
    for v in can:
        print(f"{v}: good {len(good[v])} ảnh" + ("" if good[v] else " — KHÔNG có ảnh good → bỏ"))
        if good[v]:
            viec += [(p, "R") for p in good[v]] + [(p, "V") for p in sorted(V_DIR.glob(f"*{v}_*.jpg"))]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(_do, viec, chunksize=4))
    d = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "bo_sung_nen.csv", index=False, encoding="utf-8-sig")
    print(d.groupby(["video", "nhom"]).agg(n=("anh", "size"), rong=("rong_cap", "median")).to_string())
    if "loi" in d:
        print("lỗi dò dải:", int(d["loi"].notna().sum()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
