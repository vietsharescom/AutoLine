"""ALN-EXP-062 (QĐ 210) — phần thuần rs.py: 4 trạng thái vết · vùng giả định · IoMin · độ phủ · MDE mô phỏng."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NO = (0.0, 0.0)


def _rs():
    p = next((ROOT / "experiments").glob("ALN-EXP-062_*/rs.py"))
    sp = importlib.util.spec_from_file_location("rs062", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def test_trang_thai_vet_4_loai():
    R = _rs()
    refs = [{"id": "v1", "box": [0, 0, 10, 100]}, {"id": "v2", "box": [100, 0, 10, 100]},
            {"id": "v3", "box": [200, 0, 10, 100]}, {"id": "v4", "box": [205, 0, 10, 100]}]
    boxes = [[0, 0, 10, 100],                 # v1 đại diện IoU
             [100, 40, 10, 10],               # tâm trong v2, IoU nhỏ → lệch hình
             [195, 0, 30, 100]]               # tâm (210,50) trong cả v3 và v4 → gộp
    st = R.trang_thai_vet(boxes, refs, {"v1"}, NO)
    assert st["v1"]["trang_thai"] == "dai_dien_iou" and not st["v1"]["bi_gop"]
    assert st["v2"]["trang_thai"] == "lech_hinh"
    assert st["v3"]["bi_gop"] and st["v4"]["bi_gop"]
    st2 = R.trang_thai_vet([], refs, set(), NO)
    assert all(v["trang_thai"] == "mat_han" for v in st2.values())


def test_cum_vung_cung_lop_va_k():
    R = _rs()
    b = [("abrasion", [0, 0, 5, 5]), ("abrasion", [8, 0, 5, 5]), ("abrasion", [16, 0, 5, 5]),
         ("crushed", [24, 0, 5, 5]), ("abrasion", [200, 0, 5, 5])]
    v = R.cum_vung(b, khe=4)
    assert len(v) == 1
    lop, bb, idx = v[0]
    assert lop == "abrasion" and idx == [0, 1, 2] and bb == [0, 0, 21, 5]
    assert R.cum_vung(b, khe=4, k=4) == []


def test_iomin_va_do_phu():
    R = _rs()
    assert R.iomin([0, 0, 10, 10], [0, 0, 100, 100]) == pytest.approx(1.0)
    assert R.iomin([0, 0, 10, 10], [50, 50, 10, 10]) == 0.0
    assert R.do_phu([[0, 0, 50, 100]], [0, 0, 100, 100], buoc=1.0) == pytest.approx(0.5, abs=0.02)
    assert R.do_phu([], [0, 0, 100, 100]) == 0.0


def test_mde_mo_phong_tang_theo_it_video():
    R = _rs()
    d = [0.3, -0.5, 0.1, -0.2, 0.4, -0.3, 0.0, 0.2, -0.1, 0.25]
    m = R.mde_mo_phong(d, n_video=(5, 30), B=500)
    assert m[5] is not None and m[30] is not None and m[5] > m[30] > 0
    assert R.mde_mo_phong([0.1, 0.2]) is None
