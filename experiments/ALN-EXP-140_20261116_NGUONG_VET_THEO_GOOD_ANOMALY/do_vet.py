"""ALN-EXP-140 v0.3 (QĐ 364) — đo vết bằng khối pixel trên 120 ảnh mốc Andy xếp (NẶNG · NHẸ · CHẤP NHẬN · SẠCH) → ngưỡng.

1. Mask dải cáp: kho EXP-065 (`quet_nau_do.mask_sam`); thiếu → `dai_cap_065.chay` (Qwen + SAM 3 local) cho đúng ảnh thiếu.
2. Box: RF đã lưu (ALN-282 `rf_nhap.json`, toạ độ ảnh cắt + cat_x0) — không chạy lại RF (QĐ 339).
3. Vết: `goi_lop_khoi.khoi_v3` (= nen_theo_soi_v3, EXP-065 / 138) trong từng box → hợp các khối của ảnh → thành phần liên thông (8).
4. Mỗi vết: diện tích (sợi²) · bề rộng = 2 × khoảng cách tới biên − 1 trên skeleton (trung vị + p90, sợi) · dài skeleton (sợi).
   Mỗi ảnh: vết lớn nhất (rộng p90 · diện tích) · tổng diện tích · số vết.
5. NẶNG ↔ (CHẤP NHẬN + SẠCH): AUC từng thông số ảnh + ngưỡng Youden + bảng; NHẸ báo riêng. Luật A (vết dày) · B (tổng) · C (số vết).
Ảnh qua manifest ALN-DS-003 (kiểm sha). 0 USD.
"""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT", "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV",
          "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO",
          "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"):
    sys.path.insert(0, str(ROOT / p))
from autoline import bam_pixel as B  # noqa: E402

KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-140"
CM = OUT / "chon_muc"
A282 = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"
NHOM = {"nang": "NẶNG", "nhe": "NHẸ", "vet_chap_nhan": "CHẤP NHẬN", "sach": "SẠCH"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if not len(p) or not len(n):
        return None
    return float(((p[:, None] > n[None, :]).sum() + 0.5 * (p[:, None] == n[None, :]).sum()) / (len(p) * len(n)))


def do_vet(km, soi):
    """Mask vết (bool) → danh sách thành phần: diện tích / rộng trung vị / rộng p90 / dài (sợi)."""
    lab, n = ndi.label(km, structure=np.ones((3, 3)))
    out = []
    for i in range(1, n + 1):
        m = lab == i
        sl = ndi.find_objects(m.astype(int))[0]
        c = np.pad(m[sl], 2)
        sk = B.skeleton(c)
        d = ndi.distance_transform_edt(c)[sk]
        w = (2 * d - 1) if d.size else np.array([1.0])
        out.append({"dt": float(m.sum()) / soi ** 2, "rong": float(np.median(w)) / soi, "rong_p90": float(np.percentile(w, 90)) / soi,
                    "dai": float(sk.sum()) / soi})
    return out


def main():
    import goi_lop_khoi as K
    import quet_nau_do as Q
    import dai_cap_065 as DC
    K.OUT = OUT                                                       # khối v3 ghi tạm vào runs/ALN-EXP-140/pixel_v3
    ds = json.loads((CM / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    muc = json.loads((CM / "chon_muc_ket_qua.json").read_text(encoding="utf-8"))["muc"]
    thieu = {a["path"]: KHO / a["path"] for a in ds if Q.mask_sam(a["path"]) is None}
    print("mask dải cáp thiếu:", len(thieu), flush=True)
    if thieu:
        DC.chay(thieu)
    rf = json.loads((A282 / "rf_nhap.json").read_text(encoding="utf-8"))["anh"]
    cm = {Path(x["anh"]).stem: x for x in csv.DictReader(open(A282 / "chi_muc.csv", encoding="utf-8-sig"))}
    anh = []
    for a in ds:
        p = KHO / a["path"]
        if sha(p) != a["sha256"]:
            raise SystemExit(f"[EXP-140] sha lệch {a['path']}")
        x = cm[a["stem"]]
        key = f"{x['thu_muc_goc']}/{x['ten_track']}"
        x0 = int(x["cat_x0"] or 0)
        soi = K.soi_px(a["video"])
        mk = Q.mask_sam(a["path"])
        im = cv2.imread(str(p))
        H, W = im.shape[:2]
        hop = np.zeros((H, W), bool)
        bs = rf.get(key, [])
        n_khoi = 0
        for i, b in enumerate(bs):
            bx, by, bw, bh = b["bbox"]
            kv = K.khoi_v3(str(p), {"id": f"{a['ma']}-{i}", "bbox": [bx + x0, by, bw, bh]}, soi, mk, H, W) if mk is not None else None
            if kv is not None:
                hop |= kv
                n_khoi += 1
        vet = [v for v in do_vet(hop, soi) if v["dt"] >= 0.02]
        r = {"ma": a["ma"], "muc": muc.get(a["ma"]), "thu_muc": a["thu_muc"], "video": a["video"], "co_mask": mk is not None,
             "n_box_rf": len(bs), "n_box_ra_khoi": n_khoi, "n_vet": len(vet),
             "rong_p90_max": max([v["rong_p90"] for v in vet], default=0.0), "rong_max": max([v["rong"] for v in vet], default=0.0),
             "dt_max": max([v["dt"] for v in vet], default=0.0), "dt_tong": sum(v["dt"] for v in vet),
             "dai_max": max([v["dai"] for v in vet], default=0.0)}
        anh.append(r)
        print(f"  {a['ma']} {r['muc']:13s} box {len(bs):2d} khối {n_khoi:2d} vết {len(vet):2d} rộng p90 max {r['rong_p90_max']:.2f} "
              f"dt max {r['dt_max']:.2f} tổng {r['dt_tong']:.2f}", flush=True)
    # ---- phân tích
    nang = [r for r in anh if r["muc"] == "nang" and r["co_mask"]]
    chap = [r for r in anh if r["muc"] in ("vet_chap_nhan", "sach") and r["co_mask"]]
    nhe = [r for r in anh if r["muc"] == "nhe" and r["co_mask"]]
    bang = {}
    for k, luat in (("rong_p90_max", "A"), ("rong_max", "A"), ("dt_max", "A"), ("dai_max", "A"), ("dt_tong", "B"), ("n_vet", "C")):
        p_, n_ = [r[k] for r in nang], [r[k] for r in chap]
        best = None
        for t in sorted(set(p_ + n_)):
            tp, fp = sum(v >= t for v in p_), sum(v >= t for v in n_)
            j = tp / len(p_) - fp / len(n_)
            if best is None or j > best["youden"]:
                best = {"nguong": t, "bat_nang": f"{tp}/{len(p_)}", "nham_chap_nhan": f"{fp}/{len(n_)}", "youden": round(j, 3),
                        "nhe_vuot": f"{sum(r[k] >= t for r in nhe)}/{len(nhe)}"}
        bang[k] = {"luat": luat, "auc_nang_vs_chap": auc(p_, n_), "auc_nhe_vs_chap": auc([r[k] for r in nhe], n_),
                   "p50": {g: float(np.median([r[k] for r in anh if r["muc"] == g and r["co_mask"]] or [np.nan])) for g in NHOM},
                   "nguong_youden": best}
    kq = {"exp": "ALN-EXP-140 v0.3", "n_anh": len(anh), "n_co_mask": sum(r["co_mask"] for r in anh), "bang": bang, "anh": anh,
          "do_vet_sha256": sha(__file__)}
    (OUT / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(bang, ensure_ascii=False, indent=1))
    ve(anh, bang)


def ve(anh, bang):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "figs").mkdir(exist_ok=True)
    ks = ["rong_p90_max", "dt_max", "dt_tong", "n_vet"]
    ten = {"rong_p90_max": "Bề rộng vết dày nhất (p90, sợi)", "dt_max": "Diện tích vết lớn nhất (sợi²)", "dt_tong": "Tổng diện tích vết (sợi²)",
           "n_vet": "Số vết"}
    mau = {"nang": "#c62828", "nhe": "#ef8a17", "vet_chap_nhan": "#2e7d32", "sach": "#1565c0"}
    fig, ax = plt.subplots(1, 4, figsize=(15, 3.8))
    rng = np.random.default_rng(140)
    for a_, k in zip(ax, ks):
        for i, g in enumerate(NHOM):
            v = [r[k] for r in anh if r["muc"] == g and r["co_mask"]]
            a_.scatter(i + rng.uniform(-0.18, 0.18, len(v)), v, s=14, color=mau[g], alpha=0.8)
        t = (bang[k]["nguong_youden"] or {}).get("nguong")
        if t is not None:
            a_.axhline(t, ls="--", color="k", lw=0.8)
        au = bang[k]["auc_nang_vs_chap"]
        a_.set_title(f"{ten[k]}\nAUC NẶNG↔chấp nhận {au:.2f}" if au is not None else ten[k], fontsize=9)
        a_.set_xticks(range(4))
        a_.set_xticklabels(list(NHOM.values()), fontsize=8)
    fig.suptitle("EXP-140 — thông số vết (khối pixel) theo mức Andy xếp · nét đứt = ngưỡng Youden", fontsize=10)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "nguong_theo_muc.png", dpi=120)


if __name__ == "__main__":
    main()
