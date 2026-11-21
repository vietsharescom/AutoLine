#!/usr/bin/env python3
"""Mài mòn ở HAI BIÊN cáp (Andy Tin #2682 — `data/raw/linevue/Abrassion`, 82 ảnh inspection_04 good).

V = 82 ảnh Andy chỉ ↔ R04 = good inspection_04 còn lại (có mask) ↔ Rkhac = good inspection_* khác (bỏ 4 thư mục mẫu Andy).
Mask cáp SAM (lo_X140F/dai_cap); ảnh không mask → dải cột trung vị mask cùng video. Mỗi biên = 18 % bề rộng mask phía ngoài; GIỮA = 30 % giữa.
  sang_<b>     L* p90 biên − L* trung vị giữa                 hang_sang_<b>  tỉ lệ hàng biên sáng hơn giữa ≥ 15 L*
  rong_sang_<b> bề rộng (sợi) dải sáng (≥ trung vị giữa + 15) tính từ mép vào, trung vị theo hàng
  ranh_<b>     % pixel rãnh tối (black-hat ≥ 8) ở biên ÷ ở giữa (mài phẳng → rãnh mờ)
  vach_<b>     vạch sáng mảnh / sợi² ở biên                    nham_<b>       |Laplace| biên ÷ giữa
  hai_bien_*   nhỏ hơn của trái / phải (cả hai biên cùng có)
→ runs/STAGE1/khao_sat_abrasion_bien/{do.csv, auc.csv}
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
V_DIR = KHO / "Abrassion"
MAU_KHAC = ("Vung day dac", "Suoc doc", "Big cable", "Little cable")
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_abrasion_bien"
SOI = 69.3
VIDEO = "inspection_04"


def do(arg):
    p, mp, band, nhom = arg
    mk = cv2.imread(str(mp), 0) if mp else None
    if mk is None:
        mk = np.zeros((1080, 1920), np.uint8)
        mk[:, band[0]:band[1]] = 1
    m = mk > 0
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    c = np.where(m.mean(0) > 0.5)[0]
    if len(c) < 100:
        return {"anh": p.name, "nhom": nhom, "loi": 1}
    x0, x1 = int(c.min()), int(c.max())
    w = x1 - x0
    b = int(0.18 * w)
    vung = {"trai": slice(x0, x0 + b), "phai": slice(x1 - b, x1), "giua": slice(x0 + int(0.35 * w), x1 - int(0.35 * w))}
    giua = np.median(L[:, vung["giua"]], 1)
    bh = (cv2.morphologyEx(L, cv2.MORPH_CLOSE, KV.K) - L) >= 8
    th = (L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KV.K)) >= 8
    vs = KV._thanh(th, True)
    lap = np.abs(cv2.Laplacian(L, cv2.CV_32F))
    r = {"anh": p.name, "nhom": nhom, "rong_cap": w}
    ranh_g = bh[:, vung["giua"]].mean() + 1e-6
    nham_g = lap[:, vung["giua"]].mean() + 1e-6
    for k in ("trai", "phai"):
        S = L[:, vung[k]]
        p90 = np.percentile(S, 90, axis=1)
        r[f"sang_{k}"] = float(np.median(p90 - giua))
        r[f"hang_sang_{k}"] = float(((p90 - giua) >= 15).mean())
        sang = S >= (giua[:, None] + 15)
        if k == "phai":
            sang = sang[:, ::-1]
        # bề rộng dải sáng liền từ mép vào
        rong = np.argmin(np.concatenate([sang, np.zeros((S.shape[0], 1), bool)], 1), axis=1)
        r[f"rong_sang_{k}"] = float(np.median(rong) / SOI)
        r[f"ranh_{k}"] = float(bh[:, vung[k]].mean() / ranh_g)
        r[f"vach_{k}"] = float(vs[:, vung[k]].sum() / (S.size / SOI ** 2))
        r[f"nham_{k}"] = float(lap[:, vung[k]].mean() / nham_g)
    for k in ("sang", "hang_sang", "rong_sang", "vach"):
        r[f"hai_bien_{k}"] = min(r[f"{k}_trai"], r[f"{k}_phai"])
    r["hai_bien_ranh"] = max(r["ranh_trai"], r["ranh_phai"])
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}


def main():
    import pandas as pd
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    v_ten = mau_andy.ten("Abrassion")
    bo = set().union(*[mau_andy.ten(d) for d in MAU_KHAC])
    xs, viec = [], []
    for a in ds:
        t = Path(a["path"]).name
        mp = X140F / "dai_cap" / "mask" / f"{a['ma']}.png"
        if VIDEO in a["path"]:
            mk = cv2.imread(str(mp), 0)
            if mk is not None:
                cc = np.where((mk > 0).mean(0) > 0.5)[0]
                if len(cc):
                    xs.append((cc.min(), cc.max()))
        if a["thu_muc"] != "good" or "inspection_" not in a["path"] or t in bo:
            continue
        nhom = "V" if t in v_ten else ("R04" if VIDEO in a["path"] else "Rkhac")
        viec.append((KHO / a["path"], mp, None, nhom))
    band = (int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs])))
    thieu = sorted(v_ten - {Path(x[0]).name for x in viec})
    viec += [(mau_andy.duong("Abrassion")[0].parent / t, None, band, "V") for t in thieu]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(do, viec, chunksize=8))
    df = pd.DataFrame(rows)
    if "loi" in df:
        df = df[df["loi"].isna()].drop(columns="loi")
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    V = df[df.nhom == "V"]
    res = []
    for c in [c for c in df.columns if c not in ("anh", "nhom", "rong_cap")]:
        row = {"dac_tinh": c, "V_p50": round(float(V[c].median()), 3), "V_p10": round(float(V[c].quantile(0.1)), 3)}
        for g in ("R04", "Rkhac"):
            R = df[df.nhom == g]
            row[f"auc_{g}"] = round(KV.auc(V[c], R[c]), 3)
            row[f"{g}_p50"] = round(float(R[c].median()), 3)
            row[f"{g}_p90"] = round(float(R[c].quantile(0.9)), 3)
        res.append(row)
    res = sorted(res, key=lambda r: -abs(r["auc_Rkhac"] - 0.5))
    pd.DataFrame(res).to_csv(OUT / "auc.csv", index=False, encoding="utf-8")
    print(f"V {len(V)} ({len(thieu)} mask trung vị {band}) · R04 {(df.nhom == 'R04').sum()} · Rkhac {(df.nhom == 'Rkhac').sum()}")
    for r in res:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
