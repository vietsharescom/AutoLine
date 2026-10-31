"""ALN-FID-005 v1.3 §5 canary 005.G1, 005.G2 — hinh hoc. Du lieu dung tay, ket qua tinh tay.
Quy uoc: box xywh, pixel anh goc; pixel (x, y) phu [x, x + 1) x [y, y + 1); y huong xuong."""
import math

import numpy as np
import pytest

from autoline import geometry as G


def m(h, w, pts):
    a = np.zeros((h, w), np.uint8)
    for x, y in pts:
        a[y, x] = 1
    return a


def test_t005_version():
    assert G.GEOMETRY_VERSION == "autoline.geometry 1.0"


# ---------------------------------------------------------------- G1 mask rong / nhieu manh
def test_t005_G1_mask_rong():
    e = np.zeros((10, 10), np.uint8)
    assert G.mask_aabb(e) is None
    assert G.mask_obb(e) is None
    assert G.n_parts(e) == 0
    assert G.reference_point(e) is None
    c = G.box_checks(e, (2, 2, 4, 4))
    assert c["fill_ratio"] == 0.0 and c["outside_ratio"] is None and c["n_parts"] == 0


def test_t005_G1_nhieu_manh():
    a = m(10, 10, [(1, 1), (8, 8)])
    assert G.n_parts(a) == 2
    o = G.mask_obb(a)
    assert o["n_parts"] == 2 and o["obb_multi_part"] is True


def test_t005_G1_box_checks_tinh_tay():
    a = m(10, 10, [(2, 2), (3, 2), (9, 9)])            # 2 pixel trong box (2, 2, 2, 2), 1 ngoai
    c = G.box_checks(a, (2, 2, 2, 2))
    assert c["fill_ratio"] == pytest.approx(3 / 4)       # pixel mask / dien tich box
    assert c["outside_ratio"] == pytest.approx(1 / 3)
    assert c["touches_edge"] == ["top", "left", "right"]
    assert c["n_parts"] == 2


# ---------------------------------------------------------------- G2 quy uoc bien pixel
def test_t005_G2_mot_pixel_la_1x1_bien_pixel():
    assert G.mask_aabb(m(10, 10, [(3, 4)])) == [3.0, 4.0, 1.0, 1.0]   # tam pixel se cho 3,5 / w 0


def test_t005_G2_hang_5_pixel_0_do():
    o = G.mask_obb(m(10, 10, [(x, 2) for x in range(2, 7)]))
    assert o["w"] == pytest.approx(5, abs=1e-4) and o["h"] == pytest.approx(1, abs=1e-4)
    assert o["theta"] == pytest.approx(0, abs=1e-4)
    assert o["cx"] == pytest.approx(4.5, abs=1e-4) and o["cy"] == pytest.approx(2.5, abs=1e-4)


def test_t005_G2_cot_5_pixel_90_do():
    o = G.mask_obb(m(10, 10, [(4, y) for y in range(1, 6)]))
    assert o["w"] == pytest.approx(5, abs=1e-4) and o["h"] == pytest.approx(1, abs=1e-4)
    assert o["theta"] == pytest.approx(90, abs=1e-4)


def test_t005_G2_cham_mep_va_ngoai_anh():
    assert G.normalize_box((90, 0, 10, 5), 100, 50) == ([90.0, 0.0, 100.0, 5.0], None)    # cham mep phai
    assert G.normalize_box((-5, 10, 20, 5), 100, 50) == ([0.0, 10.0, 15.0, 15.0], None)  # cat theo anh
    assert G.normalize_box((120, 0, 10, 10), 100, 50) == (None, "bad_box")               # ngoai han
    assert G.normalize_box((1, 1, 0, 3), 100, 50) == (None, "bad_box")                   # dien tich 0
    assert G.normalize_box((1, 1, 1, 1), 100, 50) == ([1.0, 1.0, 2.0, 2.0], None)        # rong 1 px


@pytest.mark.parametrize("box", [(math.nan, 0, 1, 1), (0, 0, math.inf, 1), (0, 0, -1, 1), ("a", 0, 1, 1)])
def test_t005_G2_box_hong(box):
    assert G.normalize_box(box, 100, 100) == (None, "bad_box")


def test_t005_G2_prompt_type():
    assert G.prompt_type((5, 5, 0, 0)) == "point"
    assert G.prompt_type((5, 5, 2, 3)) == "box"
    assert G.prompt_type((5, 5, 0, 3)) == "bad"
    assert G.prompt_type(None) == "bad"


def test_t005_G2_rle_khu_hai_chieu():
    a = (np.random.default_rng(1).random((13, 7)) > 0.5).astype(np.uint8)
    assert np.array_equal(G.decode_rle(G.encode_rle(a)), a)
