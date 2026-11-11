"""EXP-071 — hàm tương quan trái ↔ phải (bent: một khe hẹp khi khe kế rộng → âm) + hướng lệch."""
import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_sp = importlib.util.spec_from_file_location("cap071", ROOT / "experiments/ALN-EXP-071_20261110_CAP_SPACED_BENT/cap_spaced_bent.py")
M = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(M)


def _diem(xb):
    """3 khe: a cố định 0, b = xb(y), c cố định 66 → 40 hàng."""
    pts = []
    for y in range(40):
        pts += [(y, 0, 0), (y, int(round(xb(y))), 1), (y, 66, 2)]
    return np.array(pts, np.int64)


def test_bent_tuong_quan_am():
    # khe giữa dịch ngang (sợi cong): g_ab tăng thì g_bc giảm
    c = M.tuong_quan_trai_phai(_diem(lambda y: 33 + 6 * np.sin(y / 5)))
    assert c is not None and c < -0.9


def test_khong_doi_khong_tinh():
    # khe thẳng, khoảng không đổi → không đủ biến thiên → None
    assert M.tuong_quan_trai_phai(_diem(lambda y: 33)) is None


def test_huong_lech():
    d = np.array([(y, 10 + y, 0) for y in range(30)], np.int64)   # 45°
    assert abs(M.huong_lech(d, 0.0) - 45) < 1
