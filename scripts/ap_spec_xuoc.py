#!/usr/bin/env python3
"""Chạy thử technical spec XƯỚC (defect_spec.yaml LONG_SCRATCH.nguong_chot_qd400 — QĐ 400) trên ảnh LineVue (Andy Tin #2721).

Ngưỡng ĐỌC TỪ defect_spec (không chép tay). Đặc tính đo bằng `khao_sat_vung_day_dac.dac_trung` (cùng hàm đã đặt ngưỡng).
Ảnh: mọi ảnh có mask dải cáp SAM (`runs/STAGE1/lo_X140F`, 917 ảnh good / anomaly của khách); sợi px theo bề rộng dải cáp
(configs/stage1_nhap.yaml loai_cap). Tách tập:
  da_dung   — ảnh đã dùng đặt ngưỡng (có trong CSV khảo sát phiên 68) → tự chứng
  doc_lap   — ảnh chưa dùng → kiểm độc lập (GT = thư mục good / anomaly của KHÁCH — khác chuẩn, chỉ so tỉ lệ cờ)
Ảnh vẽ mù (`ve_mu` trong runs/STAGE1/lo_*/may.json) chỉ vào số tổng, không xuất tên (CA-061).

    python scripts/ap_spec_xuoc.py          → runs/STAGE1/ap_spec_xuoc/{do.csv, tom_tat.json}
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_vung_day_dac as KS  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "ap_spec_xuoc"
CSV_KHAO_SAT = ["khao_sat_vung_day_dac/do.csv", "khao_sat_suoc_doc/do.csv", "khao_sat_mau_andy/Suoc_noi_gan/do.csv",
                "khao_sat_mau_andy/Crush/do.csv", "so_sanh_nhom_mau/anomaly_Srcatch__Abrassion/do.csv",
                "so_sanh_nhom_mau/anomaly_Abrassion__Abrassion/do.csv", "so_sanh_nhom_mau/anomaly_Srcatch__Suoc_doc/do.csv",
                "khao_sat_mau_andy/anomaly_Deposit/do.csv"]


def nguong() -> dict:
    s = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    q = next(t for t in s["thang_muc"] if t["node"] == "LONG_SCRATCH")["nguong_chot_qd400"]
    return {"phien_ban": s["phien_ban"],
            "vs": q["vung_day_dac"]["ca_anh_vach_sang_min_soi2"], "o_vs": q["vung_day_dac"]["o_vach_sang_min_soi2"],
            "o_pxs": q["nang_nghi_khong_dat"]["o_pxs_min"], "coh_nang": q["nang_nghi_khong_dat"]["ho_tro_coh_max"],
            "ct": q["noi_lom_lam_cham"]["cham_toi_min_soi2"],
            "o_noi_lom_tat_cap": list(q["noi_lom_lam_cham"].get("o_tat_tren_cap") or []),   # QĐ 403
            "vai": {k: v["vai"] for k, v in q.items() if isinstance(v, dict) and "vai" in v}}   # QĐ 402


# QĐ 402 (Andy Tin #2750) — đo lại có chuẩn hoá theo good CÙNG VIDEO (cách QĐ 401). Nền = good tập ĐÃ DÙNG cùng video
# (≥ NEN_MIN ảnh) — không lấy good độc lập làm nền chính nó. Video không có nền → NaN (người xem).
CHI_SO_Z = ("vs", "o_vs", "o_pxs", "ct")
NEN_MIN = 5


def z_theo_video(d, nen_mask) -> "pd.DataFrame":
    d = d.copy()
    for c in CHI_SO_Z:
        d["z_" + c] = np.nan
    for v, g in d.groupby("video"):
        r = d[nen_mask & (d.video == v)]
        if len(r) < NEN_MIN:
            continue
        for c in CHI_SO_Z:
            s = (r[c].quantile(.75) - r[c].quantile(.25)) / 1.349 or 1e-6
            d.loc[g.index, "z_" + c] = (g[c] - r[c].median()) / s
    return d


def soi_px(rong: float) -> tuple[str, float]:
    for r in yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]["loai_cap"]:
        if r["dai_min"] <= rong < r["dai_max"]:
            return r["loai"], r["soi_px"]
    return "A", 69.3


def co(r: dict, n: dict) -> dict:
    return {"co_day_dac": r["vs"] >= n["vs"], "co_o_day_dac": r["o_vs"] >= n["o_vs"],
            "co_nang": r["o_pxs"] >= n["o_pxs"] and r["coh"] < n["coh_nang"], "co_noi_lom": r["ct"] >= n["ct"]}


def _mot(a: dict) -> dict:
    m = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma']}.png"), 0)
    if m is None or (m > 0).sum() < 1000:
        return {"ma": a["ma"], "loi": "không mask"}
    m = m > 0
    rong = float(np.median(m.sum(1)[m.sum(1) > 0]))
    cap, soi = soi_px(rong)
    KS.SOI = soi                      # dac_trung dùng biến module SOI (mặc định cáp A)
    return {"ma": a["ma"], "anh": Path(a["path"]).name, "thu_muc": a["thu_muc"], "rong_cap": round(rong, 1), "cap": cap,
            **KS.dac_trung(KHO / a["path"], m)}


def main() -> int:
    import pandas as pd
    n = nguong()
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    da_dung = set()
    for f in CSV_KHAO_SAT:
        p = ROOT / "runs/STAGE1" / f
        if p.exists():
            da_dung |= {Path(x).name for x in pd.read_csv(p)["anh"].astype(str)}
    mu = set()
    for f in (ROOT / "runs/STAGE1").glob("lo_*/may.json"):
        mu |= {b.get("path_anh") or b.get("anh_ten") or "" for b in json.loads(f.read_text(encoding="utf-8"))["box"] if b.get("ve_mu")}
        ds_lo = f.parent / "danh_sach.json"
        if ds_lo.exists():
            ma_mu = {b["anh"] for b in json.loads(f.read_text(encoding="utf-8"))["box"] if b.get("ve_mu")}
            mu |= {Path(x["path"]).name for x in json.loads(ds_lo.read_text(encoding="utf-8"))["anh"] if x["ma"] in ma_mu}
    with ProcessPoolExecutor() as ex:
        rows = [r for r in ex.map(_mot, ds, chunksize=8) if "loi" not in r]
    d = pd.DataFrame(rows)
    d["tap"] = np.where(d.anh.isin(da_dung), "da_dung", "doc_lap")
    d["ve_mu"] = d.anh.isin(mu)
    d["video"] = d.anh.str.extract(r"(inspection_\d+|old_video_\d|old_defect_folder|video_\d)", expand=False).fillna("khac")
    for k, v in d.apply(lambda r: co(r, n), axis=1, result_type="expand").items():
        d[k] = v
    d = z_theo_video(d, (d.tap == "da_dung") & (d.thu_muc == "good") & ~d.ve_mu)
    OUT.mkdir(parents=True, exist_ok=True)
    d.loc[~d.ve_mu].to_csv(OUT / "do.csv", index=False, encoding="utf-8-sig")
    tt = {"nguong_tu_defect_spec": n, "so_anh": len(d), "ve_mu_chi_tinh_tong": int(d.ve_mu.sum()),
          "theo_tap_thu_muc": {}}
    # QĐ 402: video nào có cả good + anomaly trong tập độc lập (so công bằng); good / anomaly khác video = lệch miền
    dl = d[(d.tap == "doc_lap") & ~d.ve_mu]
    tt["doc_lap_video"] = {v: {"good": int((g.thu_muc == "good").sum()), "anomaly": int((g.thu_muc == "anomaly").sum()),
                               "co_nen": bool(g["z_vs"].notna().all())} for v, g in dl.groupby("video")}
    from sklearn.metrics import roc_auc_score
    z = dl.dropna(subset=["z_vs"])
    y = z.thu_muc == "anomaly"
    tt["doc_lap_z_theo_video"] = {"n": len(z), "anomaly": int(y.sum()), "good": int((~y).sum())}
    for c in CHI_SO_Z:
        tt["doc_lap_z_theo_video"][c] = {
            "auc_tho": round(float(roc_auc_score(y, z[c])), 3) if 0 < y.sum() < len(z) else None,
            "auc_z": round(float(roc_auc_score(y, z["z_" + c])), 3) if 0 < y.sum() < len(z) else None,
            **{f"z>={k}": {"anomaly": round(float((z[y]["z_" + c] >= k).mean()), 3), "good": round(float((z[~y]["z_" + c] >= k).mean()), 3)}
               for k in (2, 3)}}
    for (tap, tm), g in d.groupby(["tap", "thu_muc"]):
        tt["theo_tap_thu_muc"][f"{tap}|{tm}"] = {"n": len(g), **{k: int(g[k].sum()) for k in ("co_day_dac", "co_o_day_dac", "co_nang", "co_noi_lom")},
                                                 "trung_vi": {k: round(float(g[k].median()), 3) for k in ("vs", "o_vs", "o_pxs", "ct")}}
    (OUT / "tom_tat.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tt, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
