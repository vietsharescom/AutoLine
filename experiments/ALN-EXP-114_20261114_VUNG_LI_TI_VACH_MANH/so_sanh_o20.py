"""EXP-114 phụ — ô 20 (chấm nhô / rỗ, OTHER) so với DEPOSIT và scratch (Andy Tin #1514 / #1516). DÙNG LẠI số pixel đã đo
(runs/ALN-EXP-067/*/px, QĐ 227) + cùng hàm đặc trưng EXP-072 (vết tối / sáng tương phản ≥ 0,30, nới 0,25 sợi). Không đo mới.

  python experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/so_sanh_o20.py
"""
import ast
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
sys.path.insert(0, str(E72))
sys.path.insert(0, str(E65))
sys.path.insert(0, str(ROOT / "src"))
import vung_day_dac as V  # noqa: E402
import quet_nau_do as Q  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

DT = ["so_vet", "mat_do", "phu_dt", "kc_nn"]


def do_box(anh, box, soi):
    stem = Path(anh).stem
    px, _ = V.tim_px("Li_" + stem, stem)
    if px is None:
        return None
    mk = Q.mask_sam(anh)
    x, y, w, h = box
    p = V.NOI * soi
    bx = [x - p, y - p, w + 2 * p, h + 2 * p]
    if mk is not None:
        X0, Y0 = int(max(0, bx[0])), int(max(0, bx[1]))
        X1, Y1 = int(min(mk.shape[1], bx[0] + bx[2])), int(min(mk.shape[0], bx[1] + bx[3]))
        dt = int(mk[Y0:Y1, X0:X1].sum())
    else:
        dt = int(bx[2] * bx[3])
    vt = [v for v in px["vet"] if v["ti_le_tuong_phan"] >= V.TL]
    return {"toi": V.dac_trung_box([v for v in vt if v["loai"] == "toi"], bx, soi, dt),
            "sang": V.dac_trung_box([v for v in vt if v["loai"] == "sang"], bx, soi, dt)}


def main():
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    e3, q4 = Q.tap_cam()
    rows = [r for r in csv.DictReader(open(E65 / "nhom_andy_v5_20261113.csv", encoding="utf-8-sig"))
            if r["nhom_andy"] == "deposit" and r["anh_goc"] not in e3 and r["anh_goc"] not in q4]
    dep = []
    for r in rows:
        soi = (bang.get(BR.khoa_video(r["anh_goc"])) or {}).get("soi_px", 69.3)
        k = do_box(r["anh_goc"], [float(v) for v in ast.literal_eval(r["box"])], soi)
        if k:
            dep.append(k)
    sc = {b["id"]: b for b in json.loads((ROOT / "runs/ALN-EXP-072/ket_qua.json").read_text(encoding="utf-8"))["box_linevue"] if "toi" in b}
    cham = {int(r["o"]): r for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    o20 = sc[cham[20]["id"]]
    R = [sc[cham[o]["id"]] for o in cham if cham[o]["andy_V_R"] == "R" and o != 20 and cham[o]["id"] in sc]
    ket = {"n": {"deposit": len(dep), "deposit_csv": len(rows), "scratch_R": len(R)}, "so_sanh": {}}
    for nh in ("toi", "sang"):
        for d in DT:
            z = o20["toi" if nh == "toi" else "sang_V0"][d]
            dv = np.array([k[nh][d] for k in dep], float)
            rv = np.array([b["toi" if nh == "toi" else "sang_V0"][d] for b in R], float)
            q = lambda a: [round(float(x), 3) for x in np.nanpercentile(a, [10, 50, 90])] if np.isfinite(a).any() else None
            hang = lambda a: round(float((a[np.isfinite(a)] < z).mean() * 100), 0) if np.isfinite(z) and np.isfinite(a).any() else None
            ket["so_sanh"][f"{nh}.{d}"] = {"o20": None if not np.isfinite(z) else round(float(z), 3), "deposit_p10_p50_p90": q(dv), "o20_hang_trong_deposit_%": hang(dv),
                                           "scratchR_p10_p50_p90": q(rv), "o20_hang_trong_scratchR_%": hang(rv)}
    out = ROOT / "runs/ALN-EXP-114/so_sanh_o20_deposit.json"
    out.write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(ket["n"])
    for k, v in ket["so_sanh"].items():
        print(f"{k:14s} o20 {v['o20']} | deposit {v['deposit_p10_p50_p90']} (o20 hạng {v['o20_hang_trong_deposit_%']}%) | scratch R {v['scratchR_p10_p50_p90']} (hạng {v['o20_hang_trong_scratchR_%']}%)")


if __name__ == "__main__":
    main()
