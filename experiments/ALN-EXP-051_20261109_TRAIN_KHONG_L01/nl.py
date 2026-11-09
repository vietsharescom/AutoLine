"""ALN-EXP-051 (QĐ 202) — train lại KHÔNG L01: pilot 23 + 12 vết Andy xác nhận (pilot) + âm khó 17 box rác pilot; công thức EXP-050.

    python scripts/run_exp.py ALN-EXP-051 -- python experiments/ALN-EXP-051_20261109_TRAIN_KHONG_L01/nl.py --buoc tat_ca

Dùng lại ak.py (EXP-050) với bo_l01=True, thư mục riêng runs/ALN-199/khong_l01. 0 USD, GPU máy Andy (QĐ 201).
"""
import argparse
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-199" / "khong_l01"


def _ak():
    sp = importlib.util.spec_from_file_location("ak050", next((ROOT / "experiments").glob("ALN-EXP-050_*/ak.py")))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    m.RUNS = RUNS
    return m


def _replace_thu_lai():
    """Windows: rfdetr đổi tên checkpoint vừa ghi bị khoá tạm (WinError 5, 2 lượt 101839z / 102725z) → thử lại ≤ 30 lần × 2 s. Không đổi train."""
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


def main(argv=None):
    _replace_thu_lai()
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_lieu", "train", "du_doan", "cham", "tat_ca"))
    a = ap.parse_args(argv)
    ak = _ak()
    ak_dir = ROOT / "runs" / "ALN-199" / "am_kho" / "q4" / "preds"
    for b in (("du_lieu", "train", "du_doan", "cham") if a.buoc == "tat_ca" else (a.buoc,)):
        if b == "du_lieu":
            ak.buoc_du_lieu(bo_l01=True)
        elif b == "cham":
            ak.buoc_cham(moi="p23ak", them_raw={"p33ak": lambda s: __import__("json").loads((ak_dir / f"p33_hydro1_s{s}.json").read_text(encoding="utf-8"))},
                         out_json=HERE / "ket_qua.json",
                         loai="ALN-EXP-051 — p23ak (pilot + 12 vết + âm khó, không L01) vs p23 / p33 / p33ak; Q4 cùng video train → chỉ hướng")
        else:
            getattr(ak, f"buoc_{b}")()


if __name__ == "__main__":
    main()
