"""EXP-118 hướng 2 — VÒNG 2 (Andy chấm xong Tin #1547): độ đúng ứng viên + học lại trên 223 + vòng 1 + vòng 2 (bỏ-1-video, embedding DINOv2).

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/hoc_lai_vong2.py
Ra: runs/ALN-EXP-118/hoc_lai_vong2.json · figs/tam_vong2_ket_qua.csv
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402
import hoc_lai as HL  # noqa: E402


def ma(s, ghi):
    s = (s or "").strip().lower()
    g = (ghi or "").lower()
    if "trùng" in g:
        return "trung"
    if "không phải lỗi" in g or "khg lỗi" in g:
        return "khong_loi"
    if s.startswith("c"):
        return "crushed"
    return {"s": "scratch", "d": "deposit", "a": "abrasion", "k": "khac"}.get(s, "khac")


def doc(tam, fjson, ham):
    M = {u["o"]: u for u in json.loads((ROOT / "runs/ALN-EXP-118" / fjson).read_text(encoding="utf-8"))}
    ws = openpyxl.load_workbook(HERE / "figs" / tam)["Chấm"]
    out = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if r[0]:
            u = M[int(r[0])]
            out.append(u | {"andy_ma": r[3], "andy_ghi_chu": r[4], "lop_andy": ham(r[3], r[4])})
    return out


def sang_mau(rows, tien_to):
    return [{"id": f"{tien_to}{u['o']:02d}", "anh": u["anh_goc"], "path": u["anh_cat"], "video": u["video"], "box": u["box"], "lop": u["lop_andy"], "soi": u["soi"]}
            for u in rows if u["lop_andy"] in C.LOP]


def main():
    r1 = doc("tam_cham_dep_abr_ANDY.xlsx", "tam_cham_dep_abr_may.json", HL.ma)
    r2 = doc("tam_cham_vong2_ANDY.xlsx", "tam_cham_vong2_may.json", ma)
    with open(HERE / "figs/tam_vong2_ket_qua.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["o", "video", "anh_goc", "may", "andy_ma", "lop_andy", "andy_ghi_chu"])
        for u in r2:
            w.writerow([u["o"], u["video"], u["anh_goc"], u["may"], u["andy_ma"], u["lop_andy"], u["andy_ghi_chu"]])
    ung = {k: dict(Counter(u["lop_andy"] for u in r2 if u["may"] == k)) for k in ("nghi_deposit", "nghi_abrasion", "khong_chac")}
    X0 = C.tap()
    m1, m2 = sang_mau(r1, "RF"), sang_mau(r2, "V2_")
    E0, E1, E2 = C.nhung(X0), C.nhung(m1), C.nhung(m2)
    ket = {"ung_vien_vong2": ung, "andy_vong2": dict(Counter(u["lop_andy"] for u in r2)),
           "tap": {"goc": dict(Counter(x["lop"] for x in X0)), "vong1": dict(Counter(x["lop"] for x in m1)), "vong2": dict(Counter(x["lop"] for x in m2))},
           "chi_goc": HL.oof(X0, E0, ("C1_kNN", "C2_logistic")),
           "goc_vong1": HL.oof(X0 + m1, np.vstack([E0, E1]), ("C1_kNN", "C2_logistic")),
           "goc_vong1_vong2": HL.oof(X0 + m1 + m2, np.vstack([E0, E1, E2]), ("C1_kNN", "C2_logistic"))}
    (ROOT / "runs/ALN-EXP-118/hoc_lai_vong2.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
