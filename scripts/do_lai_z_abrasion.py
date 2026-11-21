#!/usr/bin/env python3
"""Đo lại `ABRASION.z_canh` / `ABRASION.z_nham` (machine_spec, EXP-095 AUC 0,929 / 0,90 trên nhãn v2) trên box ABRASION Andy
đã xác nhận theo NHÃN HIỆN HÀNH (kho runs/STAGE1/nhan_tich_luy: OP04 · X141 · X113V1 · X113V2 — KHÔNG GE20 vẽ mù) — Andy Tin #2732.

Cùng thước EXP-095 (`do_dac_trung.do_khung`): vùng vết = lõi box co 15 % ∩ dải cáp SAM; nền = 6 ô cùng cỡ cùng khung, cách box > 2 sợi,
cùng khoảng cách tới mép. z = (giá trị − trung vị nền cùng video) ÷ MAD nền cùng video (< 10 ô nền → cả tập; MAD ≈ 0 → 0,5 σ).
Mask dải cáp: runs/STAGE1/lo_X140F/dai_cap/mask (SAM) theo tên ảnh. Chuẩn chấm khác nhau giữa kho → báo riêng từng kho (G2b).

    python scripts/do_lai_z_abrasion.py   → runs/STAGE1/do_lai_z_abrasion/{do.json, tom_tat.json}
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
E95 = ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO"
for p in (E95, ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT", ROOT / "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV",
          ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", ROOT / "src"):
    sys.path.insert(0, str(p))
KHO = ROOT / "runs/STAGE1/nhan_tich_luy"
X140F = ROOT / "runs/STAGE1/lo_X140F"
OUT = ROOT / "runs/STAGE1/do_lai_z_abrasion"
LO = ("OP04", "X141", "X113V1", "X113V2")
CHI = ("canh", "nham", "coh", "L_p90")


def _mask_theo_ten():
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    return {Path(a["path"]).name: X140F / "dai_cap/mask" / f"{a['ma']}.png" for a in ds}


def khung():
    out = []
    for lo in LO:
        L = json.loads((KHO / f"{lo}.json").read_text(encoding="utf-8"))
        for a in L["anh"]:
            ab = [b for b in a.get("nhan", []) if b.get("lop") == "ABRASION"]
            if not ab:
                continue
            out.append({"bo": "LineVue", "path": str(ROOT / "data/raw/linevue" / a["path"]), "tep": a["path"], "video": a.get("video"),
                        "cap": None, "soi_csv": {"A": 69.3, "B": 56.0, "C": 43.6}.get(a.get("cap")), "lo": lo,
                        "boxes": [{"box": b["box"]} for b in a.get("nhan", [])],
                        "dich": [{"box": b["box"], "lop": "abrasion", "vet": b["id"], "muc": b.get("muc"), "seg": None} for b in ab]})
    return out


def zhoa(recs):
    nen = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for z in r["nen"]:
            for m in CHI:
                if z.get(m) is not None:
                    nen[r["video"]][m].append(z[m]); nen["*"][m].append(z[m])
    def thang(v, m):
        x = np.array(nen[v][m] if len(nen[v][m]) >= 10 else nen["*"][m])
        med = np.median(x); mad = np.median(np.abs(x - med)) * 1.4826
        return med, (mad if mad > 1e-9 else 0.5 * x.std() + 1e-9)
    for r in recs:
        for m in CHI:
            med, s = thang(r["video"], m)
            r["vung"][f"z_{m}"] = (r["vung"][m] - med) / s
            for z in r["nen"]:
                z[f"z_{m}"] = (z[m] - med) / s
    return recs


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    x = np.r_[p, n]; rk = np.argsort(np.argsort(x)) + 1.0
    return float((rk[:len(p)].sum() - len(p) * (len(p) + 1) / 2) / (len(p) * len(n)))


def youden(p, n):
    best = (-1, None)
    for t in np.unique(np.r_[p, n]):
        j = (np.asarray(p) >= t).mean() - (np.asarray(n) >= t).mean()
        if j > best[0]:
            best = (j, float(t))
    return best[1]


def main() -> int:
    import quet_nau_do as Q
    import do_dac_trung as D95
    mt = _mask_theo_ten()
    goc = Q.mask_sam                                   # dự phòng: mask SAM kho EXP-065 (khoá theo đường dẫn tương đối)
    Q.mask_sam = lambda tep: (cv2.imread(str(mt[Path(tep).name]), 0) > 0) if Path(tep).name in mt and mt[Path(tep).name].exists() else goc(tep)
    ks = khung()
    recs, bo_qua = [], 0
    for k in ks:
        r = D95.do_khung(k)
        if r is None:
            bo_qua += 1
            continue
        for v in r["vet"]:
            recs.append(v | {"lo": k["lo"]})
    recs = zhoa(recs)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "do.json").write_text(json.dumps(recs, ensure_ascii=False), encoding="utf-8")
    tt = {"so_khung": len(ks), "khung_khong_mask": bo_qua, "so_vet": len(recs), "theo": {}}
    nhom = {"giu (loi + chap_nhan)": lambda r: r["muc"] in ("loi", "chap_nhan"), "loi": lambda r: r["muc"] == "loi",
            "chap_nhan": lambda r: r["muc"] == "chap_nhan", "bo (Andy bỏ)": lambda r: r["muc"] == "bo"}
    for m in ("z_canh", "z_nham", "z_coh", "z_L_p90"):
        d = {}
        for ten, f in nhom.items():
            for lo in ("*",) + LO:
                R = [r for r in recs if f(r) and (lo == "*" or r["lo"] == lo)]
                if len(R) < 3:
                    continue
                P = [r["vung"][m] for r in R]
                N = [z[m] for r in R for z in r["nen"]]
                chieu = 1 if m != "z_coh" else -1
                a = auc(np.multiply(P, chieu), np.multiply(N, chieu))
                t = youden(np.multiply(P, chieu), np.multiply(N, chieu))
                d[f"{ten}|{lo}"] = {"n_vet": len(R), "n_nen": len(N), "auc_vet_nen": round(a, 3), "nguong_z_youden": round(chieu * t, 2),
                                    "bat": round(float((np.multiply(P, chieu) >= t).mean()), 3), "nen_vuot": round(float((np.multiply(N, chieu) >= t).mean()), 3),
                                    "z_vet_p50": round(float(np.median(P)), 2)}
        G = [r["vung"][m] for r in recs if nhom["giu (loi + chap_nhan)"](r)]
        B = [r["vung"][m] for r in recs if r["muc"] == "bo"]
        LL = [r["vung"][m] for r in recs if r["muc"] == "loi"]
        CN = [r["vung"][m] for r in recs if r["muc"] == "chap_nhan"]
        d["giu_vs_bo"] = round(auc(G, B), 3) if len(G) > 2 and len(B) > 2 else None
        d["loi_vs_chap_nhan"] = round(auc(LL, CN), 3) if len(LL) > 2 and len(CN) > 2 else None
        tt["theo"][m] = d
    (OUT / "tom_tat.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tt, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
