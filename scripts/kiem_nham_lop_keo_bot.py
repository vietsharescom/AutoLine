#!/usr/bin/env python3
"""Kiểm GỌI TÊN: ngưỡng HỌ BĂNG KEO (Deposit 2) + SỦI BỌT (Deposit 3) có bật nhầm trên thư mục lỗi KHÁC không
(Andy Tin #2835 / #2836 "ok"). CHỈ LINEVUE · 0 USD · EXPLORATORY. Ngưỡng đọc từ defect_spec (không viết cứng lại).

Thư mục: data/raw/linevue/anomaly/* — bỏ inspection_14 + ảnh lô vẽ mù / Gold (CA-061 / 062, `anh_ve_mu`).
Dải cáp = dải trung vị mask SAM cùng video (lo_X140F); video không có mask (vd old_defect_folder) → không đo, ghi số bỏ.
  băng keo (mức ảnh): den_pct ≥ 50 · cam_pct ≥ 20 · keo_dai_toi ≥ 7,5 · keo_bac_mep ≥ 5 (khao_sat_deposit2.do)
  sủi bọt (mức ô 1,5 sợi): có ô trang ≥ 13 và ham ≥ 20 (khao_sat_deposit3.o_cua)

    python scripts/kiem_nham_lop_keo_bot.py → runs/STAGE1/khao_sat_mau_andy/kiem_nham_lop/{anh.csv, tom.json}
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_deposit2 as K2  # noqa: E402
import khao_sat_deposit3 as K3  # noqa: E402
import khao_sat_mau_andy as MA  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue" / "anomaly"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / "kiem_nham_lop"


def nguong():
    d = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    dep = next(r for r in d["thang_muc"] if r["node"] == "DEPOSIT")   # khối tiêu chí DEPOSIT nằm trong thang_muc
    return dep["bang_keo_deposit2"]


def mot(arg):
    p, band, thu_muc = arg
    r = K2.do((p, band, "V"))
    _, o = K3.o_cua(p, band)
    bot = [x for x in o if x["trang"] >= 13 and x["ham"] >= 20]
    return {"thu_muc": thu_muc, "anh": p.name, "video": MA.video(p.name), "den_max": r["den_max"], "cam_max": r["cam_max"],
            "keo_L": r["keo_L"], "bac": r["bac"], "o_bot": len(bot)}


def main() -> int:
    import pandas as pd
    n = nguong()
    mu = anh_ve_mu()
    ds = json.loads((K3.X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    band, viec, bo = {}, [], {"gold_ve_mu": 0, "khong_mask_video": 0}
    for d in sorted(p for p in KHO.iterdir() if p.is_dir()):
        for p in sorted(d.glob("*.jpg")):
            if "inspection_14" in p.name or p.name in mu:
                bo["gold_ve_mu"] += 1
                continue
            v = MA.video(p.name)
            if v not in band:
                try:
                    band[v] = K3.band_video(v, ds)
                except (ValueError, IndexError):
                    band[v] = None
            if band[v] is None:
                bo["khong_mask_video"] += 1
                continue
            viec.append((p, band[v], d.name))
    with ProcessPoolExecutor() as ex:
        df = pd.DataFrame(list(ex.map(mot, viec, chunksize=4)))
    df["den"] = df.den_max >= n["den_pct_min"]
    df["cam"] = df.cam_max >= n["cam_pct_min"]
    df["keo"] = (df.keo_L >= n["keo_dai_toi_min"]) | (df.bac >= n["keo_bac_mep_min"])
    df["bang_keo"] = df.den | df.cam | df.keo
    df["bot"] = df.o_bot > 0
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "anh.csv", index=False, encoding="utf-8")
    tom = {"bo": bo, "theo_thu_muc": {}}
    for t, g in df.groupby("thu_muc"):
        tom["theo_thu_muc"][t] = {"anh": len(g), **{k: f"{int(g[k].sum())} / {len(g)}" for k in ("bang_keo", "den", "cam", "keo", "bot")}}
    (OUT / "tom.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
