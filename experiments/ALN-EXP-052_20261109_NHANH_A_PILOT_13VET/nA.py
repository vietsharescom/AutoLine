"""ALN-EXP-052 (nhánh A, QĐ 203) — pilot 23 + 12 vết Andy xác nhận, KHÔNG L01, KHÔNG âm khó, bỏ ô chứa vùng bat_dinh.

    python scripts/run_exp.py ALN-EXP-052 -- python experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/nA.py --buoc tat_ca

Dùng lại ak.py (EXP-050): bo_l01=True, am_kho=False, bo_o_bat_dinh=True; thư mục runs/ALN-199/nhanh_a. 0 USD, GPU máy Andy (QĐ 201).
"""
import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-199" / "nhanh_a"


def _replace_thu_lai():
    """Windows khoá tạm checkpoint vừa ghi (WinError 5, EXP-051) → thử lại ≤ 30 × 2 s. Không đổi train."""
    import os
    import time
    goc = os.replace

    def thay(a, b, *k, **kw):
        for i in range(30):
            try:
                return goc(a, b, *k, **kw)
            except PermissionError:
                if i == 29:
                    raise
                time.sleep(2)
    os.replace = thay


def _ak():
    sp = importlib.util.spec_from_file_location("ak050", next((ROOT / "experiments").glob("ALN-EXP-050_*/ak.py")))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    m.RUNS = RUNS
    return m


def _doc(p):
    return lambda s: json.loads((p / f"p33_hydro1_s{s}.json").read_text(encoding="utf-8"))


def main(argv=None):
    _replace_thu_lai()
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_lieu", "train", "du_doan", "cham", "tat_ca"))
    a = ap.parse_args(argv)
    ak = _ak()
    r = ROOT / "runs" / "ALN-199"
    for b in (("du_lieu", "train", "du_doan", "cham") if a.buoc == "tat_ca" else (a.buoc,)):
        if b == "du_lieu":
            ak.buoc_du_lieu(bo_l01=True, am_kho=False, bo_o_bat_dinh=True)
        elif b == "cham":
            ak.buoc_cham(moi="nhanh_a", them_raw={"p33ak": _doc(r / "am_kho" / "q4" / "preds"), "p23ak": _doc(r / "khong_l01" / "q4" / "preds")},
                         out_json=HERE / "ket_qua.json",
                         loai="ALN-EXP-052 — nhánh A (pilot + 12 vết, không L01, không âm khó, bỏ ô bat_dinh) vs p23 / p33 / p33ak / p23ak; Q4 cùng video train → chỉ hướng")
        else:
            getattr(ak, f"buoc_{b}")()


if __name__ == "__main__":
    main()
