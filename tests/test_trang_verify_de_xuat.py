"""ALN-345 (QĐ 360–362): trang verify đề xuất máy — bẫy không lộ lên trang, không lọt vào nhãn, tính bắt bẫy đúng."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import nhan_verify_de_xuat as N  # noqa: E402
import trang_verify_de_xuat as T  # noqa: E402


def _goi():
    return {"ten": "thu", "roi": [{"ma": "R1", "anh": "a.png", "w": 100, "h": 80, "de_xuat": [
        {"id": "p1", "box": [10, 10, 20, 20], "lop": "DEPOSIT"},
        {"id": "p2", "box": [40, 10, 20, 20], "lop": "LONG_SCRATCH"},
        {"id": "p3", "box": [70, 10, 20, 20], "lop": "CRUSHED"}]}]}


def test_goi_lo_bay_bi_tu_choi():
    g = _goi()
    g["roi"][0]["de_xuat"][0]["bay"] = True
    with pytest.raises(ValueError, match="bẫy"):
        T.kiem_goi(g)


def test_sinh_trang_khong_doc_bay(tmp_path):
    (tmp_path / "goi_verify.json").write_text(json.dumps(_goi()), encoding="utf-8")
    (tmp_path / "bay.json").write_text(json.dumps({"bay": [{"roi": "R1", "id": "p2", "loai": "T2"}]}), encoding="utf-8")
    html = T.sinh_trang(tmp_path).read_text(encoding="utf-8")
    assert '"loai": "T2"' not in html and "T2" not in html.split("<script>")[1].split("const LOP")[0]


def _kq(qd2, lop2=None, box3=None, qd3="giu"):
    return {"roi": {"R1": {"active_seconds": 12, "log": [[0.5, "giu", "p1"], [1.0, qd2, "p2"]], "them": [
        {"box": [1, 1, 5, 5], "lop": "ABRASION"}, {"box": [2, 2, 5, 5], "lop": None}], "de_xuat": [
        {"id": "p1", "box_may": [10, 10, 20, 20], "lop_may": "DEPOSIT", "qd": "giu", "lop": None, "box": None},
        {"id": "p2", "box_may": [40, 10, 20, 20], "lop_may": "LONG_SCRATCH", "qd": qd2, "lop": lop2, "box": None},
        {"id": "p3", "box_may": [70, 10, 20, 20], "lop_may": "CRUSHED", "qd": qd3, "lop": None, "box": box3}]}}}


BAY = {"bay": [{"roi": "R1", "id": "p2", "loai": "T2"}, {"roi": "R1", "id": "p3", "loai": "T1"}]}


def test_bay_khong_bao_gio_vao_nhan_ke_ca_khi_giu():
    th = N.tong_hop(_kq("giu"), BAY)
    ids = {x["id"] for x in th["nhan"]}
    assert "p2" not in ids and "p3" not in ids and "p1" in ids and "+0" in ids


def test_bat_bay_dung_loai():
    th = N.tong_hop(_kq("giu", lop2="CRUSHED", box3=[60, 10, 20, 20]), BAY)
    v = th["bat_bay"]["theo_loai"]
    assert v["T2"]["bat"] == 1 and v["T1"]["bat"] == 1 and th["bat_bay"]["co_neo_cao"] == []


def test_giu_nguyen_bay_la_truot_va_bat_co():
    th = N.tong_hop(_kq("giu"), BAY)
    v = th["bat_bay"]["theo_loai"]
    assert v["T2"]["truot"] == 1 and v["T1"]["truot"] == 1 and set(th["bat_bay"]["co_neo_cao"]) == {"T1", "T2"}


def test_doi_lop_khong_bat_duoc_bay_vi_tri():
    assert N.bat_duoc("T1", {"qd": "giu", "lop": "DEPOSIT", "lop_may": "CRUSHED", "box": None, "box_may": [0, 0, 1, 1]}) is False
    assert N.bat_duoc("T3", {"qd": "bo"}) is True
    assert N.bat_duoc("T4", {"qd": None}) is None


def test_cong_va_vet_them_chua_lop():
    th = N.tong_hop(_kq("bo"), BAY)
    assert th["cong"]["active_seconds_tong"] == 12 and th["cong"]["n_nguoi_them"] == 1
    assert any("chưa gán lớp" in x[1] for x in th["khong_chac"])


def test_trang_duyet_nhanh_sinh_va_khong_lo_bay(tmp_path):
    """Andy Tin #2018: trang duyệt nhanh — sinh được ô ảnh + trang; gói lộ bẫy bị từ chối."""
    from PIL import Image
    import trang_duyet_nhanh as D
    Image.new("RGB", (100, 80), (90, 90, 90)).save(tmp_path / "a.png")
    (tmp_path / "goi_verify.json").write_text(json.dumps(_goi()), encoding="utf-8")
    out = D.sinh(tmp_path)
    assert out.exists() and (tmp_path / "o" / "p1.jpg").exists() and (tmp_path / "o" / "R1_toan.jpg").exists()
    g = _goi(); g["roi"][0]["de_xuat"][1]["loai_bay"] = "T2"
    (tmp_path / "goi_verify.json").write_text(json.dumps(g), encoding="utf-8")
    with pytest.raises(ValueError):
        D.sinh(tmp_path)
