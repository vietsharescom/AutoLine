"""ALN-EXP-139 4H — cắt vùng bao chung (tăng tốc) không làm đổi chỉ số bam_pixel."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP"
sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("cham_4h", EXP / "cham_4h.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
from autoline import bam_pixel as B  # noqa: E402


def _vet(seed):
    rng = np.random.default_rng(seed)
    ref = np.zeros((160, 220), bool)
    may = np.zeros_like(ref)
    y = int(rng.integers(40, 100))
    ref[y:y + 3, 60:170] = True                         # vạch mảnh
    may[y + int(rng.integers(-2, 3)):y + 4, 70:180] = True
    may[20:22, 20:22] = True                            # nhiễu nhỏ
    return may, ref


@pytest.mark.parametrize("lop", ["LONG_SCRATCH", "CRUSHED"])
@pytest.mark.parametrize("seed", range(3))
def test_cat_chung_khong_doi_chi_so(lop, seed):
    may, ref = _vet(seed)
    soi = 30.0
    a = B.chat_luong(lop, B.loc_nhieu_may(may, soi)[0], ref, soi)
    mc, rc = C.cat_chung(may, ref, soi)
    assert mc.shape[0] < may.shape[0] or mc.shape[1] < may.shape[1]
    b = B.chat_luong(lop, B.loc_nhieu_may(mc, soi)[0], rc, soi)
    for k, v in a.items():
        assert b[k] == pytest.approx(v) if isinstance(v, float) else b[k] == v, k


def test_muc_bang_chung():
    assert [C.muc_bang_chung(n) for n in (0, 5, 12, 30)] == ["NOT_AVAILABLE", "EXPLORATORY", "PRELIMINARY", "≥30"]


def test_so_box():
    ref = np.zeros((50, 50), bool); ref[10:20, 10:20] = True; ref[10, 10] = True
    tam_giac = np.tril(np.ones((10, 10), bool))
    r2 = np.zeros_like(ref); r2[10:20, 10:20] = tam_giac
    x = C.so_box(r2, r2)
    assert x["box_iou"] == 1.0 and x["ref_du_box"] == pytest.approx(1 - 55 / 100)
    may = np.zeros_like(ref); may[10:20, 15:25] = True
    assert C.so_box(may, ref)["box_iou"] == pytest.approx(50 / 150)
    assert C.so_box(np.zeros_like(ref), ref)["box_iou"] == "NOT_EVALUABLE"
