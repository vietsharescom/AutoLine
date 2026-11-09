"""ALN-197 — task CVAT vẽ lại MÙ 23 ảnh pilot theo REF-016 v1.4 + Class Card REF-017 v0.2 (QĐ 172 / 175 / 177 / 180 / 182).
Phần thuần: cấu hình nhãn + đọc annotation (parent_region_id tự tính từ ID shape CVAT — REF-016 v1.4 (11))."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
import cvat_197 as M  # noqa: E402
from autoline import classes as C  # noqa: E402

TAX = C.load()


def _lab():
    labs = M.cvat_labels_197(TAX)
    for i, l in enumerate(labs, 1):
        l["id"] = i
        for j, a in enumerate(l.get("attributes", []), 1):
            a["id"] = i * 100 + j
    return labs


def _sh(labs, ten, frame, pts, sid, **at):
    l = next(x for x in labs if x["name"] == ten)
    spec = {a["name"]: a["id"] for a in l["attributes"]}
    return {"id": sid, "label_id": l["id"], "frame": frame, "points": pts, "rotation": 0,
            "attributes": [{"spec_id": spec[k], "value": v} for k, v in at.items()]}


def test_nhan_du_lop_va_thuoc_tinh():
    labs = M.cvat_labels_197(TAX)
    ten = {l["name"] for l in labs}
    assert {c["name"] for c in TAX["classes"]} <= ten
    assert {"abrasion", "bat_dinh", "ca_anh"} <= ten
    for l in labs:
        if l["type"] == "rectangle" and l["name"] != "bat_dinh":
            at = {a["name"] for a in l["attributes"]}
            assert {"loai_box", "day_dac"} <= at, l["name"]
    w = next(l for l in labs if l["name"] == "welded strand")
    assert "welded_doc" in {a["name"] for a in w["attributes"]}
    ca = next(l for l in labs if l["name"] == "ca_anh")
    assert {"vung_hon_hop", "vet_lon_trong_vung", "tinh_trang_be_mat"} <= {a["name"] for a in ca["attributes"]}


def test_doc_task_parent_region_tu_tinh():
    labs = _lab()
    anh = [{"ma": "P01", "ten": "a.jpg"}]
    sh = [_sh(labs, "long scratch", 0, [0, 0, 100, 400], 11, muc="light", loai_box="region", day_dac="true"),
          _sh(labs, "long scratch", 0, [20, 50, 40, 150], 12, muc="important", loai_box="instance"),
          _sh(labs, "abrasion", 0, [30, 60, 50, 120], 13, loai_box="instance"),      # khác lớp → không parent
          _sh(labs, "long scratch", 0, [500, 50, 520, 150], 14, muc="light", loai_box="instance")]  # ngoài vùng
    r = M.doc_task_197(sh, [], labs, ["a.jpg"], anh, TAX)
    b = {x["cvat_id"]: x for x in r["anh"]["P01"]["box"]}
    assert b[12]["parent_region_id"] == 11
    assert b[13]["parent_region_id"] is None
    assert b[14]["parent_region_id"] is None
    assert b[11]["loai_box"] == "region" and b[11]["day_dac"] is True
    assert r["quy_uoc_ve"] == "REF016_v1.4" and r["class_card"] == "REF017_v0.2"


def test_doc_task_bao_thieu():
    labs = _lab()
    anh = [{"ma": "P01", "ten": "a.jpg"}, {"ma": "P02", "ten": "b.jpg"}]
    sh = [_sh(labs, "crushed", 0, [0, 0, 10, 10], 1, loai_box="instance")]       # chưa chọn mức
    r = M.doc_task_197(sh, [], labs, ["a.jpg", "b.jpg"], anh, TAX)
    assert any("P01" in x and "mức" in x for x in r["con_thieu"])
    assert any(x.startswith("P02") for x in r["con_thieu"])                    # ảnh chưa làm


def test_abrasion_khong_bat_muc():
    labs = _lab()
    anh = [{"ma": "P01", "ten": "a.jpg"}]
    sh = [_sh(labs, "abrasion", 0, [0, 0, 10, 10], 1, loai_box="instance")]
    r = M.doc_task_197(sh, [], labs, ["a.jpg"], anh, TAX)
    assert r["con_thieu"] == []


# ---------------------------------------------------------------- QĐ 191 — máy điền sẵn
def test_nhan_nhap_may_va_nguon():
    labs = M.cvat_labels_197(TAX)
    nm = next(l for l in labs if l["name"] == "nhap_may")
    assert nm["type"] == "rectangle"
    for l in labs:
        if l["type"] == "rectangle" and l["name"] != "bat_dinh":
            at = {a["name"] for a in l["attributes"]}
            assert {"nguon", "box_id"} <= at, l["name"]


def test_dung_nhap_bo_trung():
    nguoi = [{"lop": "long scratch", "muc": "light", "bbox": [100, 100, 20, 200]}]
    may = [[101, 102, 20, 196], [400, 100, 20, 100]]            # cái đầu trùng box người (IoU ≥ 0,5) → bỏ
    audit = [[402, 101, 19, 99], [700, 100, 20, 100]]           # cái đầu trùng box máy đã giữ → bỏ
    out = M.dung_nhap("P01", nguoi, may, audit)
    assert [b["nguon"] for b in out] == ["nguoi_cu", "may_u2", "may_audit"]
    assert [b["box_id"] for b in out] == ["P01-h0", "P01-m1", "P01-a1"]
    assert out[0]["lop"] == "long scratch" and out[1]["lop"] == "nhap_may" and out[2]["lop"] == "nhap_may"


def test_dem_thao_tac():
    nhap = [{"box_id": "a", "lop": "long scratch", "bbox": [0, 0, 10, 100]},
            {"box_id": "b", "lop": "nhap_may", "bbox": [50, 0, 10, 100]},
            {"box_id": "c", "lop": "nhap_may", "bbox": [90, 0, 10, 100]},
            {"box_id": "d", "lop": "crushed", "bbox": [200, 0, 10, 100]}]
    cuoi = [{"box_id": "a", "lop": "long scratch", "bbox": [0, 0, 10, 100]},          # giữ
            {"box_id": "b", "lop": "abrasion", "bbox": [50, 0, 10, 100]},             # đổi lớp (nhap_may → lớp)
            {"box_id": "d", "lop": "crushed", "bbox": [200, 20, 10, 60]},             # kéo sửa
            {"box_id": "", "lop": "deposit", "bbox": [300, 0, 10, 10]}]               # thêm; c bị xoá
    d = M.dem_thao_tac(nhap, cuoi)
    assert d == {"giu": 1, "doi_lop": 1, "keo": 1, "xoa": 1, "them": 1, "con_nhap_may": 0}


def test_danh_sach_bo_p17_p19():
    anh = M.doc_pilot_197()
    ma = [a["ma"] for a in anh]
    assert len(ma) == 23 and "P17" not in ma and "P19" not in ma
