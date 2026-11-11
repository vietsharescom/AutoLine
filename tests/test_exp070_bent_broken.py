"""EXP-070 §4b — G9 / G10 / G11 trên dữ liệu tổng hợp (không đọc ảnh)."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-070_20261110_LOP_HINH_DANG"))
import bent_broken as BB  # noqa: E402

SOI = 33.0
CH = {"kc0": 33.0, "th0": 0.0, "w0": 300.0}


def _diem(duong):
    return np.array([(y, int(round(x)), i) for i, L in enumerate(duong) for y, x in L], np.int64)


def _mk(H=400, W=300):
    mk = np.zeros((H, W), bool)
    mk[:, 20:280] = True
    return mk


def test_g9_dau_mut_dut_trong_vung():
    mk = _mk()
    lien = [[(y, 100.0) for y in range(0, 400)]]
    dut = [[(y, 100.0) for y in range(0, 200)], [(y, 100.0) for y in range(230, 400)]]
    R = [60, 100, 100, 200]
    for duong, ky_vong in ((lien, 0.0), (dut, 1.0)):
        d = _diem(duong)
        f = BB.dac_trung_moi(d, BB.dau_mut(d, mk), BB.bien_mask(mk, SOI), R, CH, SOI, mk)
        assert (f["G9"] > 0) == (ky_vong > 0)


def test_g11_gay_khuc_lon_hon_cong_muot():
    mk = _mk()
    ys = np.arange(100, 300)
    cong = [[(y, 100 + 0.002 * (y - 200) ** 2) for y in ys]]
    gay = [[(y, 100.0 if y < 200 else 115.0) for y in ys]]
    R = [60, 90, 120, 220]
    out = []
    for duong in (cong, gay):
        d = _diem(duong)
        out.append(BB.dac_trung_moi(d, BB.dau_mut(d, mk), BB.bien_mask(mk, SOI), R, CH, SOI, mk))
    assert out[1]["G11"] > out[0]["G11"]
    assert out[1]["G11b"] > out[0]["G11b"]


def test_g10_loi_mep():
    mk = _mk()
    mk2 = mk.copy()
    mk2[180:200, 280:300] = True     # sợi lòi ra ngoài mép phải
    d = _diem([[(y, 250.0) for y in range(0, 400)]])
    R = [200, 150, 100, 80]
    f0 = BB.dac_trung_moi(d, BB.dau_mut(d, mk), BB.bien_mask(mk, SOI), R, CH, SOI, mk)
    f1 = BB.dac_trung_moi(d, BB.dau_mut(d, mk2), BB.bien_mask(mk2, SOI), R, CH, SOI, mk2)
    assert f1["G10"] > f0["G10"]
