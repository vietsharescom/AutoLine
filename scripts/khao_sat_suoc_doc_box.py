#!/usr/bin/env python3
"""Xước dọc trục (case 2, Andy Tin #2681) — lượt 3: chỉ số luật QĐ 396 ("gom lại" tổng phủ chuỗi, luat_anh.py) trên BOX RF THÔ top-7
(lo_X140F/nhap.json) cho V = Suoc doc ↔ R40 (good inspection_40 còn lại) ↔ Rkhac (good inspection_* khác) → runs/STAGE1/khao_sat_suoc_doc/box_rf.csv
"""
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_vung_day_dac as KV  # noqa: E402
import luat_anh as LA  # noqa: E402

SOI = 69.3


def main():
    cfg = LA.nap()
    n = json.loads((ROOT / "runs/STAGE1/lo_X140F/nhap.json").read_text(encoding="utf-8"))
    top = {}
    for b in n["box"]:
        top.setdefault(b["frame"], []).append(b["points"])
    ds = json.loads((ROOT / "runs/STAGE1/lo_X140F/danh_sach.json").read_text(encoding="utf-8"))["anh"]
    import mau_andy
    V, VD = mau_andy.ten("Suoc doc"), mau_andy.ten("Vung day dac")
    rows = []
    for a in ds:
        t = Path(a["path"]).name
        if a["thu_muc"] != "good" or "inspection_" not in a["path"] or t in VD:
            continue
        g = "V" if t in V else ("R40" if "inspection_40" in a["path"] else "Rkhac")
        ch = LA.chuoi(top.get(a["ma"], []), SOI, cfg["chuoi"])
        rows.append({"ma": a["ma"], "anh": t, "nhom": g, "so_box": len(top.get(a["ma"], [])),
                     "tong_phu_soi": round(sum(LA.phu_soi(c, SOI) for c in ch), 3),
                     "chuoi_max_soi": round(max([LA.dai_soi(c, SOI) for c in ch] or [0]), 3)})
    df = pd.DataFrame(rows)
    df.to_csv(ROOT / "runs/STAGE1/khao_sat_suoc_doc/box_rf.csv", index=False, encoding="utf-8")
    Vd = df[df.nhom == "V"]
    for g in ("R40", "Rkhac"):
        R = df[df.nhom == g]
        print(g, len(R), "AUC tong_phu", round(KV.auc(Vd.tong_phu_soi, R.tong_phu_soi), 3),
              "· vượt 7,8:", int((R.tong_phu_soi >= 7.8).sum()), "/", len(R), "· V", int((Vd.tong_phu_soi >= 7.8).sum()), "/", len(Vd))
    return 0


if __name__ == "__main__":
    sys.exit(main())
