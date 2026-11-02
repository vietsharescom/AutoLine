"""FID-007 v1.6 §3.7 T11 (QĐ 83): so GPT M1 với nhãn mù vòng 1 — hàm thuần, không gọi API."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("t11_m1", ROOT / "scripts" / "t11_m1.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)


def _vong1():
    return {"anh": {"P01": {"box": [{"lop": "crushed", "muc": "light", "bbox": [1, 1, 9, 9]}, {"lop": "deposit", "muc": "light", "bbox": [2, 2, 9, 9]}],
                            "bat_dinh": [{"ly_do": "khong_phai_loi", "bbox": [3, 3, 9, 9]}]},
                    "P02": {"box": [{"lop": "crushed", "muc": "light", "bbox": [4, 4, 9, 9]}], "bat_dinh": []}}}


def _pilot():
    return {"anh": [{"ma": "P01", "path": "anomaly/a.jpg"}, {"ma": "P02", "path": "good/b.jpg"}]}


def test_don_vi():
    u = T.don_vi(_vong1(), _pilot())
    assert [x["id"] for x in u] == ["P01#b1", "P01#b2", "P01#u1", "P02#b1"]
    assert u[2]["andy"] == "bat_dinh:khong_phai_loi" and u[3]["tep"] == "good/b.jpg"


def test_so_khop():
    u = T.don_vi(_vong1(), _pilot())
    m1 = {"P01#b1": {"status": "suggested", "suggested_class": "crushed"},
          "P01#b2": {"status": "suggested", "suggested_class": "welded strand"},
          "P01#u1": {"status": "uncertain", "suggested_class": None},
          "P02#b1": {"status": "uncertain", "suggested_class": None}}
    r = T.so_khop(u, m1)
    assert r["box_lop"] == {"n": 3, "trung": 1, "khac_lop": 1, "uncertain": 1}
    assert r["ti_le_trung"] == round(1 / 3, 4)
    assert r["nham_nhieu_nhat"] == [("deposit → welded strand", 1)]
    assert r["bat_dinh"] == {"n": 1, "uncertain": 1}
    assert r["theo_lop"]["crushed"] == {"n": 2, "trung": 1, "uncertain": 1}


def test_so_khop_ho_so_ngoai_lop():
    """--ho-so (QĐ 84 B11): GPT trả not_defect / out_of_scope → tách riêng, không tính trùng / khác lớp; selective accuracy chỉ trên phần dám chọn lớp."""
    u = T.don_vi(_vong1(), _pilot())
    m1 = {"P01#b1": {"status": "suggested", "suggested_class": "crushed"},
          "P01#b2": {"status": "suggested", "suggested_class": "not_defect"},
          "P01#u1": {"status": "suggested", "suggested_class": "not_defect"},
          "P02#b1": {"status": "suggested", "suggested_class": "long scratch"}}
    r = T.so_khop(u, m1)
    assert r["box_lop"] == {"n": 3, "trung": 1, "not_defect": 1, "khac_lop": 1}
    assert r["selective_accuracy"] == 0.5 and r["bat_dinh"] == {"n": 1, "not_defect": 1}


def test_thieu_ket_qua_la_error():
    u = T.don_vi(_vong1(), _pilot())
    r = T.so_khop(u, {})
    assert r["box_lop"]["error"] == 3 and r["bat_dinh"]["error"] == 1
