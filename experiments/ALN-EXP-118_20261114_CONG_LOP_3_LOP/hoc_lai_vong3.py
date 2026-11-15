"""EXP-118 hướng 2 — VÒNG 3 (ALN-312, Andy chấm xong Tin #1551): độ đúng ứng viên + học lại trên gốc + vòng 1 + 2 + 3 (bỏ-1-video, embedding DINOv2).

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/hoc_lai_vong3.py
Ra: runs/ALN-EXP-118/hoc_lai_vong3.json · figs/tam_vong3_ket_qua.csv
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402
import hoc_lai as HL  # noqa: E402
import hoc_lai_vong2 as H2  # noqa: E402


def main():
    r1 = H2.doc("tam_cham_dep_abr_ANDY.xlsx", "tam_cham_dep_abr_may.json", HL.ma)
    r2 = H2.doc("tam_cham_vong2_ANDY.xlsx", "tam_cham_vong2_may.json", H2.ma)
    r3 = H2.doc("tam_cham_vong3_ANDY.xlsx", "tam_cham_vong3_may.json", H2.ma)
    with open(HERE / "figs/tam_vong3_ket_qua.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["o", "video", "anh_goc", "may", "p_scratch", "p_deposit", "p_abrasion", "andy_ma", "lop_andy", "andy_ghi_chu"])
        for u in r3:
            p = u["p"]
            w.writerow([u["o"], u["video"], u["anh_goc"], u["may"], p.get("scratch"), p.get("deposit"), p.get("abrasion"), u["andy_ma"], u["lop_andy"], u["andy_ghi_chu"]])
    ung = {k: dict(Counter(u["lop_andy"] for u in r3 if u["may"] == k)) for k in ("nghi_deposit", "nghi_abrasion", "khong_chac")}
    X0 = C.tap()
    m1, m2, m3 = H2.sang_mau(r1, "RF"), H2.sang_mau(r2, "V2_"), H2.sang_mau(r3, "V3_")
    E0, E1, E2, E3 = C.nhung(X0), C.nhung(m1), C.nhung(m2), C.nhung(m3)
    bo = ("C1_kNN", "C2_logistic")
    ket = {"ung_vien_vong3": ung, "andy_vong3": dict(Counter(u["lop_andy"] for u in r3)),
           "tap": {"goc": dict(Counter(x["lop"] for x in X0)), "vong1": dict(Counter(x["lop"] for x in m1)),
                   "vong2": dict(Counter(x["lop"] for x in m2)), "vong3": dict(Counter(x["lop"] for x in m3))},
           "goc_vong1_vong2": HL.oof(X0 + m1 + m2, np.vstack([E0, E1, E2]), bo),
           "goc_vong1_vong2_vong3": HL.oof(X0 + m1 + m2 + m3, np.vstack([E0, E1, E2, E3]), bo)}
    (ROOT / "runs/ALN-EXP-118/hoc_lai_vong3.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
