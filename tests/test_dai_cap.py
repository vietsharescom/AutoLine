"""ALN-EXP-019 §3.2 — hàm thuần của autoline.dai_cap (đáp án tính tay)."""
import numpy as np

from autoline import dai_cap as dc


def test_parse_rel1000_quy_ve_pixel():
    raw = 'xx [{"bbox_2d": [100, 0, 300, 1000], "label": "cable"}] yy'
    assert dc.parse_rel1000(raw, 1920, 1080) == [(192.0, 0.0, 384.0, 1080.0)]


def test_parse_rong_va_hong():
    assert dc.parse_rel1000("[]", 100, 100) == []
    assert dc.parse_rel1000("none", 100, 100) == []
    assert dc.parse_rel1000("khong co ngoac", 100, 100) is None
    assert dc.parse_rel1000("[{bad json]", 100, 100) is None
    assert dc.parse_rel1000('[{"bbox_2d": [500, 10, 400, 20]}]', 100, 100) == []      # đảo toạ độ → bỏ


def test_box_cap_chon_box_cao_nhat():
    assert dc.box_cap([(0, 0, 50, 10), (0, 0, 5, 900)]) == (0, 0, 5, 900)
    assert dc.box_cap([]) is None


def test_khung_cat_le_va_kep():
    m = np.zeros((100, 200), bool)
    m[10:90, 50:60] = True
    assert dc.khung_cat(m, 16) == [34, 0, 76, 100]
    assert dc.khung_cat(np.zeros((5, 5), bool), 16) is None


def test_gian_noi_mask():
    m = np.zeros((50, 50), bool)
    m[25, 25] = True
    g = dc.gian(m, 3)
    assert g[25, 22] and g[25, 28] and not g[25, 20]


def test_co_chat_luong():
    cfg = {"co_mask_min": 0.01, "co_mask_max": 0.4, "co_iou_min": 0.9}
    assert dc.co_chat_luong(0.2, 0.95, cfg) == []
    assert dc.co_chat_luong(0.005, 0.8, cfg) == ["mask_lt_1pct", "sam3_iou_lt_0.9"]
    assert dc.co_chat_luong(0.5, 0.95, cfg) == ["mask_gt_40pct"]


def test_crop_edge_risk():
    m = np.zeros((100, 200), bool)
    m[0:100, 50:60] = True
    crop = [40, 0, 70, 100]
    r = dc.crop_edge_risk(m, crop, [(45, 10, 10, 10), (65, 10, 10, 10)])
    assert r["box_bi_cat"] == [1]                       # box 2 vượt x2 = 70
    assert r["mask_cham_bien"] is False                 # y1 = 0 / y2 = H là biên ảnh, không tính
    assert dc.crop_edge_risk(m, crop, [(45, -2, 10, 10)])["box_bi_cat"] == []   # lệch mép ảnh (y < 0) ≠ crop cắt
    m2 = np.zeros((100, 200), bool)
    m2[:, 40:60] = True
    assert dc.crop_edge_risk(m2, crop, [])["mask_cham_bien"] is True
