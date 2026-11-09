"""ALN-EXP-064 (QĐ 211) — phần thuần cb.py: phân loại lệch hình L1–L5 · T3 phóng box giữ tâm / hướng, cắt trong ảnh ·
T1 / T2 oracle thay / gộp đúng box · iou."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _cb():
    p = next((ROOT / "experiments").glob("ALN-EXP-064_*/cb.py"))
    sp = importlib.util.spec_from_file_location("cb064", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


CB = _cb()


def chua(b, r):
    """tâm b trong r (không nới) — đủ cho dữ liệu giả."""
    cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
    return r[0] <= cx <= r[0] + r[2] and r[1] <= cy <= r[1] + r[3]


def test_iou():
    assert CB.iou((0, 0, 10, 10), (0, 0, 10, 10)) == pytest.approx(1.0)
    assert CB.iou((0, 0, 10, 10), (5, 0, 10, 10)) == pytest.approx(50 / 150)
    assert CB.iou((0, 0, 10, 10), (20, 20, 5, 5)) == 0.0


def test_ly_do_L1_vo_manh():
    ref = (0, 0, 20, 100)
    may = [(0, 0, 20, 45), (0, 50, 20, 45)]          # 2 mảnh, bao ngoài IoU 0,95
    assert CB.ly_do(ref, [], may, soi=30, chua=chua) == "L1"


def test_ly_do_L2_nguoi_gom_vung():
    ref = (0, 0, 100, 300)
    khac = [(10, 10, 10, 10), (50, 200, 10, 10)]      # tâm 2 vết khác nằm trong box người
    may = [(40, 100, 20, 60)]
    assert CB.ly_do(ref, khac, may, soi=200, chua=chua) == "L2"
    # cạnh ngắn người ≥ 2 × sợi
    assert CB.ly_do((0, 0, 70, 300), [], may, soi=30, chua=chua) == "L2"


def test_ly_do_L3_L4_L5():
    ref = (0, 0, 30, 200)
    assert CB.ly_do(ref, [], [(0, 60, 30, 80)], soi=40, chua=chua) == "L3"      # dài 80 < 100
    assert CB.ly_do(ref, [], [(10, 10, 10, 180)], soi=40, chua=chua) == "L4"    # ngắn 10 < 15
    assert CB.ly_do(ref, [], [(0, 30, 30, 150)], soi=40, chua=chua) == "L5"


def test_phong_giu_tam_huong_cat_anh():
    b = CB.phong((100, 100, 20, 100), 2.0, 1000, 1000)    # dọc → phóng cao
    assert b == pytest.approx((100, 50, 20, 200))
    b = CB.phong((100, 100, 100, 20), 1.5, 1000, 1000)    # ngang → phóng rộng
    assert b == pytest.approx((75, 100, 150, 20))
    b = CB.phong((0, 0, 20, 100), 2.0, 1000, 1000)        # cắt mép trên
    assert b[1] == 0 and b[3] == pytest.approx(150)
    assert CB.phong((5, 5, 10, 10), 1.0, 100, 100) == pytest.approx((5, 5, 10, 10))


def test_t1_thay_box_nguoi_mot_lan():
    refs = [{"id": "a", "box": (0, 0, 20, 100)}, {"id": "b", "box": (200, 0, 20, 100)}]
    U = [(0, 30, 20, 40), (500, 500, 10, 10)]
    out = CB.t1(U, refs, {"a", "b"}, chua)
    assert out[0] == (0, 0, 20, 100) and out[1] == (500, 500, 10, 10) and len(out) == 2


def test_t2_gop_manh_thanh_bao():
    refs = [{"id": "a", "box": (0, 0, 20, 100)}]
    U = [(0, 0, 20, 45), (0, 50, 20, 45), (300, 300, 5, 5)]
    out = CB.t2(U, refs, {"a"}, chua)
    assert len(out) == 2 and (0, 0, 20, 95) in [tuple(x) for x in out]
