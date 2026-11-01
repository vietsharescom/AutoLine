"""Rà pilot luật vẽ (ALN-044, ALN-FID-007 v1.1 §3.7, bước 2 / J01): kiểm box bằng classes.py · so vòng 1 ↔ vòng 2 · đếm vướng / B3."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("ra_pilot", ROOT / "docs" / "records" / "references" / "ALN-REF-011" / "ra_pilot.py")
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def _b(x, y, w, h, lop, muc):
    return {"x": x, "y": y, "w": w, "h": h, "lop": lop, "muc": muc, "ghi": ""}


def _anh(box=(), **kw):
    a = {"box": list(box), "khong_loi": False, "ngoai_7_lop": False, "mo": False, "vuong": [], "ghi_chu": "", "giay": 30}
    a.update(kw)
    return a


V1 = {"anh": {"P01": _anh([_b(0, 0, 100, 100, "broken strand", "partial"), _b(300, 300, 50, 50, "deposit", "light")]),
              "P02": _anh([_b(10, 10, 40, 40, "không chắc", "không chắc")], vuong=["hai lớp chồng nhau"]),
              "P03": _anh(khong_loi=True)}}
V2 = {"anh": {"P01": _anh([_b(2, 2, 100, 100, "broken strand", "complete"), _b(600, 600, 30, 30, "crushed", "light")]),
              "P03": _anh(mo=True)}}


def test_kiem_box():
    tax = R.C.load()
    assert R.kiem_box(_b(0, 0, 9, 9, "welded strand", "deep"), tax) == "box_chac"
    assert R.kiem_box(_b(0, 0, 9, 9, "không chắc", "không chắc"), tax) == "bat_dinh_lop"
    assert R.kiem_box(_b(0, 0, 9, 9, "crushed", "không chắc"), tax) == "bat_dinh_muc"
    assert R.kiem_box(_b(0, 0, 9, 9, "crushed", ""), tax) == "chua_xong"
    assert R.kiem_box(_b(0, 0, 9, 9, "welded strand", "light"), tax).startswith("loi")      # mức sai lớp


def test_doc_ban_xuat(tmp_path):
    p = tmp_path / "v1.json"
    p.write_text(json.dumps({"trang": "k", "xuat_luc": "t", "con_thieu": [], "ket_qua": V1}), encoding="utf-8")
    assert R.doc(p) == V1


def test_tong_hop():
    t = R.tong_hop(V1, R.C.load())
    assert t["so_anh"] == 3 and t["loai"]["box_chac"] == 2 and t["loai"]["bat_dinh_lop"] == 1
    assert t["vuong"] == {"hai lớp chồng nhau": 1} and t["co"]["khong_loi"] == 1 and t["giay"] == 90


def test_so_sanh_vong():
    rows = R.so_sanh(V1, V2, ["P01", "P03"])
    loai = sorted(r["loai"] for r in rows)
    assert loai == ["chỉ vòng 1", "chỉ vòng 2", "cờ ảnh khác", "khác mức"]
    assert all(r["nguyen_nhan"] == "" for r in rows)                           # nguyên nhân do người phân loại
    k = next(r for r in rows if r["loai"] == "khác mức")
    assert k["ma"] == "P01" and "partial" in k["chi_tiet"] and "complete" in k["chi_tiet"]


def test_b3_box_gan_trung():
    a = {"anh": {"P09": _anh([_b(0, 0, 100, 100, "spaced strand", "light"), _b(5, 5, 100, 100, "welded strand", "partial")])}}
    assert R.dem_b3(a) == [("P09", 1, 2)]
