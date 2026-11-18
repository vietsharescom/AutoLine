"""EXP-141 B10 (QĐ 378, Andy Tin #2317): trang duyệt có ảnh gốc + mask + đặc tính + lớp máy, cờ 4 loại, số trực tiếp."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import trang_duyet_b10 as T  # noqa: E402


def _goi(tmp_path, co="do", mask=True):
    Image.fromarray(np.full((200, 300, 3), 120, np.uint8)).save(tmp_path / "a.jpg")
    if mask:
        mk = np.zeros((200, 300), np.uint8)
        mk[50:80, 100:130] = 255
        Image.fromarray(mk).save(tmp_path / "m.png")
    g = {"ten": "t", "lop_chon": ["LONG_SCRATCH", "ABRASION"], "dinh_nghia": {"LONG_SCRATCH": "x"}, "nguong_canh": 88,
         "roi": [{"ma": "A1", "anh": "a.jpg", "w": 300, "h": 200,
                  "de_xuat": [{"id": "A1-p0", "box": [90, 40, 50, 50], "lop": "LONG_SCRATCH", "co": co, "xs": 0.8,
                               "mask": "m.png" if mask else None, "dac_tinh": {"d_canh": 101.0, "dt": 0.3}}]}]}
    (tmp_path / "goi_verify.json").write_text(json.dumps(g), encoding="utf-8")
    return g


def test_sinh_co_goc_mask_dac_tinh(tmp_path):
    _goi(tmp_path)
    html = T.sinh(tmp_path).read_text(encoding="utf-8")
    assert (tmp_path / "o" / "A1-p0.jpg").exists() and (tmp_path / "o" / "A1-p0_m.jpg").exists()
    for s in ("active_seconds", "ve_them", "cờ đỏ đúng", "s / ảnh", "d_canh", "lop_chon"):
        assert s in html


def test_khong_mask_van_hien(tmp_path):
    _goi(tmp_path, co="chua_do", mask=False)
    T.sinh(tmp_path)
    assert (tmp_path / "o" / "A1-p0.jpg").exists() and not (tmp_path / "o" / "A1-p0_m.jpg").exists()


def test_co_la_bi_tu_choi(tmp_path):
    g = _goi(tmp_path, co="xanh")
    with pytest.raises(ValueError):
        T.kiem_goi(g)


def test_id_trung_bi_tu_choi(tmp_path):
    g = _goi(tmp_path)
    g["roi"][0]["de_xuat"].append(dict(g["roi"][0]["de_xuat"][0]))
    with pytest.raises(ValueError):
        T.kiem_goi(g)


def test_lo_y_ve_mu_an_co_cau_hoi(tmp_path):
    """TASK §9 S1: lô Y — ảnh vẽ mù (không đề xuất), cờ ẩn ("an"), lớp máy rỗng, câu hỏi chấm in trên đầu (CA-055)."""
    g = _goi(tmp_path, co="an")
    g["roi"][0]["de_xuat"][0]["lop"] = ""
    g["roi"].append({"ma": "A2", "anh": "a.jpg", "w": 300, "h": 200, "ve_mu": True, "de_xuat": []})
    g["tieu_de"], g["cau_hoi"] = "Lô Y", "✓ = khách gọi LỖI"
    (tmp_path / "goi_verify.json").write_text(json.dumps(g), encoding="utf-8")
    html = T.sinh(tmp_path).read_text(encoding="utf-8")
    assert "CÂU HỎI CHẤM" in html and "✓ = khách gọi LỖI" in html and "<b>Lô Y</b>" in html and "VẼ MÙ" in html