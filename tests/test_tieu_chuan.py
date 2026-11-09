"""Bảng yêu cầu kỹ thuật (configs/tieu_chuan_ky_thuat.yaml — Andy phiên 31): mã không trùng · cột bắt buộc đủ ·
trạng thái hợp lệ · mọi link ảnh / tài liệu tồn tại · đủ 3 tầng."""
import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("tieu_chuan", ROOT / "scripts" / "tieu_chuan.py")
TC = importlib.util.module_from_spec(sp)
sp.loader.exec_module(TC)
D = yaml.safe_load((ROOT / "configs" / "tieu_chuan_ky_thuat.yaml").read_text(encoding="utf-8"))


def test_khong_loi():
    assert TC.kiem(D) == []


def test_du_3_tang():
    tang = {r["tang"].split()[0] for r in D["dong"]}
    assert {"1", "2", "3"} <= tang


def test_kiem_bat_loi_link_chet_va_trung_id():
    gia = {"dong": [{"id": "X", "tang": "1", "ten": "a", "don_vi": "px", "trang_thai": "CO", "anh": ["khong/ton/tai.png"]},
                    {"id": "X", "tang": "1", "ten": "b", "don_vi": "px", "trang_thai": "SAI"}]}
    loi = " ".join(TC.kiem(gia))
    assert "không tồn tại" in loi and "trùng id" in loi and "CO / TAM / CHUA" in loi
