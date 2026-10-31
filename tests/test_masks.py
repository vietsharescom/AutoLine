"""ALN-FID-005 v1.3 §5 canary 005.M1–M4 — mask. Chinh sach rong: rong–rong -> UNDEFINED, rong–co -> 0."""
import numpy as np
import pytest

from autoline import geometry, masks as M


def khoi(h, w, x0, y0, x1, y1):
    a = np.zeros((h, w), np.uint8)
    a[y0:y1, x0:x1] = 1
    return a


# ---------------------------------------------------------------- M1 / M2 mask hong
@pytest.mark.parametrize("seg", [[[0, 0, 1, 1]], [], [[0, 0, 4, 0]]])
def test_t005_M1_polygon_duoi_3_dinh(seg):
    with pytest.raises(M.MaskError):
        M.decode(seg, 5, 5)


def test_t005_M2_rle_sai_kich_thuoc():
    rle = geometry.encode_rle(np.ones((4, 4), np.uint8))
    with pytest.raises(M.MaskError):
        M.decode(rle, 5, 5)


def test_t005_M2_khong_doc_duoc():
    with pytest.raises(M.MaskError):
        M.decode({"size": [5, 5]}, 5, 5)


# ---------------------------------------------------------------- M3 chinh sach rong
def test_t005_M3_rong_rong_undefined():
    e = np.zeros((6, 6), np.uint8)
    assert M.mask_iou(e, e) == M.UNDEFINED
    assert M.dice(e, e) == M.UNDEFINED
    assert M.cldice(e, e) == M.UNDEFINED


def test_t005_M3_rong_co_bang_0():
    e, a = np.zeros((6, 6), np.uint8), khoi(6, 6, 1, 1, 3, 3)
    assert M.mask_iou(e, a) == 0.0 and M.mask_iou(a, e) == 0.0
    assert M.dice(e, a) == 0.0
    assert M.cldice(e, a) == 0.0


def test_t005_M3_tinh_tay():
    a, b = khoi(6, 6, 0, 0, 2, 2), khoi(6, 6, 1, 0, 3, 2)   # giao 2, hop 6
    assert M.mask_iou(a, b) == pytest.approx(2 / 6)
    assert M.dice(a, b) == pytest.approx(2 * 2 / 8)
    assert M.mask_iou(a, a) == 1.0 and M.dice(a, a) == 1.0


def test_t005_M3_obb():
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    assert M.obb_iou(sq, sq) == pytest.approx(1.0)
    assert M.obb_iou(sq, [(0.5, 0), (1.5, 0), (1.5, 1), (0.5, 1)]) == pytest.approx(0.5 / 1.5)
    assert M.angle_diff(10, 170) == pytest.approx(20)


# ---------------------------------------------------------------- M4 encode -> decode
def test_t005_M4_khu_tung_pixel():
    a = (np.random.default_rng(7).random((31, 17)) > 0.6).astype(np.uint8)
    rle = M.canonical_rle(a)
    assert np.array_equal(M.decode(rle, 31, 17), a)
    assert rle == geometry.encode_rle(a)


def test_t005_M4_rle_khong_nen():
    a = khoi(4, 3, 0, 1, 2, 3)
    # RLE khong nen COCO: dem theo cot (Fortran), bat dau bang so 0
    unc = {"size": [4, 3], "counts": [1, 2, 2, 2, 5]}
    assert np.array_equal(M.decode(unc, 4, 3), a)
