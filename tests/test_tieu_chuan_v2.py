"""Bảng tiêu chuẩn v2 theo lớp lỗi (Andy Tin #1068): mọi chỉ tiêu có định nghĩa · mọi mã nguồn có trong `dong` · đủ 4 mức · sinh được workbook."""
import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("tieu_chuan_v2", ROOT / "scripts" / "tieu_chuan_v2.py")
T2 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(T2)
D = yaml.safe_load((ROOT / "configs" / "tieu_chuan_ky_thuat.yaml").read_text(encoding="utf-8"))


def test_khong_loi():
    assert T2.kiem(D) == []


def test_du_lop_chinh():
    assert {"scratch", "abrasion", "crushed", "deposit", "welded strand"} <= {L["lop"] for L in D["bang_loi"]}


def test_kiem_bat_nguon_sai():
    gia = {"dong": [{"id": "A"}], "chi_tieu": [{"ma": "x", "nguon": "A"}],
           "bang_loi": [{"lop": "l", "chi_tieu": [{"ma": "y", "nguon": "B", "trang_thai": "SAI"}], "muc": {}}]}
    loi = " ".join(T2.kiem(gia))
    assert "chưa định nghĩa" in loi and "không có" in loi and "thiếu mức" in loi
