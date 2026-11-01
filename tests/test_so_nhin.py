"""Sổ đếm lượt nhìn fold Hydro (QĐ 67, ALN-CONS-031, R28 — leak_guard không phủ): chỉ ghi thêm, lần thứ mấy do máy đếm, sửa dòng cũ → phát hiện."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("so_nhin", ROOT / "scripts" / "so_nhin.py")
SN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SN)


def test_dem_lan_tu_dong(tmp_path):
    p = tmp_path / "so.jsonl"
    assert SN.ghi("ALN-EXP-016", [1, 2], "mo_ta", "a" * 64, path=p) == {1: 1, 2: 1}
    assert SN.ghi("ALN-EXP-016", [1], "cham", "b" * 64, path=p) == {1: 2}
    assert SN.dem(path=p) == {1: 2, 2: 1}


def test_muc_dich_la_tu_choi(tmp_path):
    with pytest.raises(SN.SoNhinError, match="muc_dich"):
        SN.ghi("ALN-EXP-016", [1], "xem_choi", "a" * 64, path=tmp_path / "so.jsonl")


def test_fold_ngoai_1_5_tu_choi(tmp_path):
    with pytest.raises(SN.SoNhinError, match="fold"):
        SN.ghi("ALN-EXP-016", [6], "cham", "a" * 64, path=tmp_path / "so.jsonl")


def test_thieu_config_sha_tu_choi(tmp_path):
    with pytest.raises(SN.SoNhinError, match="config_sha"):
        SN.ghi("ALN-EXP-016", [1], "cham", "", path=tmp_path / "so.jsonl")


def test_sua_dong_cu_bi_phat_hien(tmp_path):
    p = tmp_path / "so.jsonl"
    SN.ghi("ALN-EXP-016", [1], "cham", "a" * 64, path=p)
    SN.ghi("ALN-EXP-016", [1], "cham", "b" * 64, path=p)
    rows = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()]
    rows[0]["fold"] = [3]
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    with pytest.raises(SN.SoNhinError, match="chuoi"):
        SN.dem(path=p)


def test_xoa_dong_bi_phat_hien(tmp_path):
    p = tmp_path / "so.jsonl"
    for _ in range(3):
        SN.ghi("ALN-EXP-016", [1], "cham", "a" * 64, path=p)
    lines = p.read_text(encoding="utf-8").splitlines()
    p.write_text(lines[0] + "\n" + lines[2] + "\n", encoding="utf-8")
    with pytest.raises(SN.SoNhinError, match="chuoi"):
        SN.dem(path=p)


def test_so_rong_dem_0(tmp_path):
    assert SN.dem(path=tmp_path / "chua_co.jsonl") == {}


def test_nhat_ky_tiep_xuc_du_truong(tmp_path):
    """CONS-032 P1.3 (QĐ 68): loại nội dung · tệp · người · quyết định bị ảnh hưởng."""
    p = tmp_path / "so.jsonl"
    SN.ghi("ALN-RPT-009", [1, 2, 3, 4], "dat_luat", "c" * 64, path=p, loai_noi_dung="anh", tep=["ca_kho_bent_spaced.html"],
           nguoi="andy", quyet_dinh="H-01 luật bent ↔ spaced v1")
    r = json.loads(p.read_text(encoding="utf-8").splitlines()[0])
    assert r["loai_noi_dung"] == "anh" and r["tep"] == ["ca_kho_bent_spaced.html"] and r["nguoi"] == "andy" and r["quyet_dinh"].startswith("H-01")


def test_loai_noi_dung_la_tu_choi(tmp_path):
    with pytest.raises(SN.SoNhinError, match="loai_noi_dung"):
        SN.ghi("X", [1], "cham", "a" * 64, path=tmp_path / "so.jsonl", loai_noi_dung="video")


def test_nguoi_la_tu_choi(tmp_path):
    with pytest.raises(SN.SoNhinError, match="nguoi"):
        SN.ghi("X", [1], "cham", "a" * 64, path=tmp_path / "so.jsonl", nguoi="ai_do")


def test_dat_luat_phai_ghi_quyet_dinh(tmp_path):
    with pytest.raises(SN.SoNhinError, match="quyet_dinh"):
        SN.ghi("X", [1], "dat_luat", "a" * 64, path=tmp_path / "so.jsonl")


def test_dong_cu_khong_truong_moi_van_doc_duoc(tmp_path):
    p = tmp_path / "so.jsonl"
    p.write_text(json.dumps({"truoc": SN.GOC, "ts": "t", "exp": "X", "fold": [1], "muc_dich": "mo_ta", "config_sha": "a" * 64, "ghi_chu": ""}) + "\n", encoding="utf-8")
    assert SN.dem(path=p) == {1: 1}


def test_repo_so_hop_le():
    SN.dem()
