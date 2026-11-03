"""FID-007 §3.7 T11 (ALN-044, bước 2 / J01): đọc annotation pilot CVAT là hàm thuần — test không cần máy CVAT."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("cvat_t11", ROOT / "scripts" / "cvat_t11.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)
C = T.C


@pytest.fixture(scope="module")
def tax():
    return C.load()


@pytest.fixture(scope="module")
def anh():
    return T.doc_pilot()


def _labels(tax):
    """Giả lập nhãn CVAT trả về: id CVAT khác class_id, mỗi thuộc tính có id riêng."""
    out, sid = [], 900
    for k, l in enumerate(T.cvat_labels_t11(tax)):
        at = []
        for a in l["attributes"]:
            at.append(dict(a, id=sid))
            sid += 1
        out.append({"id": 100 + k, "name": l["name"], "type": l["type"], "attributes": at})
    return out


def _lab(labels, name):
    return next(l for l in labels if l["name"] == name)


def _sid(label, attr):
    return next(a["id"] for a in label["attributes"] if a["name"] == attr)


def test_nhan_t11(tax):
    ls = T.cvat_labels_t11(tax)
    assert [l["name"] for l in ls[:7]] == [l["name"] for l in C.cvat_labels(tax)]
    assert ls[7]["name"] == "bat_dinh" and ls[8]["type"] == "tag"
    ly_do = ls[7]["attributes"][0]["values"]
    assert ly_do[0] == C.CHUA_CHON
    assert not set(ly_do) & set(C.UNCERTAINTY["may"] + C.UNCERTAINTY["chua_co_luat"])   # mã máy không cho người (D1b luật 1)
    assert set(ly_do[1:]) == set(C.UNCERTAINTY["nguoi_duyet"] + C.UNCERTAINTY["ngoai_pham_vi"])


def test_pilot_25_anh_khong_gold(anh):
    assert [a["ma"] for a in anh] == [f"P{i:02d}" for i in range(1, 26)]
    assert not any("new_inspection_09" in a["path"] or "new_inspection_14" in a["path"] for a in anh)


def test_doc_task(tax, anh):
    labels = _labels(tax)
    frames = [a["ten"] for a in anh]
    bent, bd, ca = _lab(labels, "bent strand"), _lab(labels, "bat_dinh"), _lab(labels, "ca_anh")
    muc_bent = tax["_by_name"]["bent strand"]["muc"][0]
    shapes = [{"label_id": bent["id"], "frame": 0, "points": [10, 20, 50, 80], "attributes": [{"spec_id": _sid(bent, "muc"), "value": muc_bent}]},
              {"label_id": bent["id"], "frame": 1, "points": [0, 0, 5, 5], "attributes": [{"spec_id": _sid(bent, "muc"), "value": C.CHUA_CHON}]},
              {"label_id": bd["id"], "frame": 2, "points": [0, 0, 9, 9], "attributes": [{"spec_id": _sid(bd, "ly_do"), "value": "ngoai_7_lop"}]},
              {"label_id": bd["id"], "frame": 3, "points": [0, 0, 9, 9], "attributes": [{"spec_id": _sid(bd, "ly_do"), "value": C.CHUA_CHON}]}]
    tags = [{"label_id": ca["id"], "frame": 4, "attributes": [{"spec_id": _sid(ca, "khong_loi"), "value": "true"},
                                                               {"spec_id": _sid(ca, "ghi_chu"), "value": "nền tối"}]},
            {"label_id": ca["id"], "frame": 5, "attributes": [{"spec_id": _sid(ca, "vuong_muc"), "value": "true"}]}]
    r = T.doc_task(shapes, tags, labels, frames, anh, tax)
    a = r["anh"]
    assert a["P01"]["box"] == [{"lop": "bent strand", "muc": muc_bent, "bbox": [10, 20, 40, 60]}]
    assert a["P03"]["bat_dinh"][0]["uncertainty_type"] == "ngoai_pham_vi"
    assert a["P05"]["co"]["khong_loi"] and a["P05"]["ghi_chu"] == "nền tối"
    assert a["P06"]["co"]["vuong_muc"] and not a["P06"]["co"]["khong_loi"]
    thieu = r["con_thieu"]
    assert "P02 box 1 bent strand: chưa chọn mức" in thieu
    assert "P04 bat_dinh 1: chưa chọn ly_do" in thieu
    assert any(x.startswith("P06:") for x in thieu)          # chỉ có cờ vướng, chưa có box / không lỗi / mờ
    assert not any(x.startswith(("P01:", "P03:", "P05:")) for x in thieu)
    assert r["so_box"] == 2 and r["so_bat_dinh"] == 2


def test_box_xoay_doc_goc_rotation(tax, anh):
    """CA-024: CVAT lưu box xoay = points chưa xoay + `rotation` (độ, theo chiều kim đồng hồ quanh tâm). Phải giữ góc, bbox = AABB bao."""
    labels = _labels(tax)
    frames = [a["ten"] for a in anh]
    cr = _lab(labels, "crushed")
    muc = tax["_by_name"]["crushed"]["muc"][0]
    at = [{"spec_id": _sid(cr, "muc"), "value": muc}]
    shapes = [{"label_id": cr["id"], "frame": 0, "points": [100, 100, 300, 120], "rotation": 90, "attributes": at},
              {"label_id": cr["id"], "frame": 1, "points": [100, 100, 300, 120], "rotation": 30, "attributes": at},
              {"label_id": cr["id"], "frame": 2, "points": [100, 100, 300, 120], "rotation": 0.0, "attributes": at}]
    a = T.doc_task(shapes, [], labels, frames, anh, tax)["anh"]
    b = a["P01"]["box"][0]
    assert b["bbox"] == [190.0, 10.0, 20.0, 200.0]                         # dải ngang xoay 90° → dải dọc
    assert b["rotation"] == 90 and b["obb"][0] == [210.0, 10.0]           # đỉnh (−100, −10) quanh tâm (200, 110)
    assert a["P02"]["box"][0]["bbox"] == [108.4, 51.3, 183.2, 117.3]      # (200 cos30 + 20 sin30) × (200 sin30 + 20 cos30)
    assert a["P03"]["box"][0] == {"lop": "crushed", "muc": muc, "bbox": [100, 100, 200, 20]}   # không xoay → như cũ


def test_khung_theo_ten_tep(tax, anh):
    """CVAT có thể trả tên kèm thư mục: ánh xạ theo tên tệp, không theo vị trí trong danh sách pilot."""
    labels = _labels(tax)
    frames = ["x/" + a["ten"] for a in reversed(anh)]
    ca = _lab(labels, "ca_anh")
    r = T.doc_task([], [{"label_id": ca["id"], "frame": 0, "attributes": [{"spec_id": _sid(ca, "mo"), "value": "true"}]}], labels, frames, anh, tax)
    assert r["anh"]["P25"]["co"]["mo"] and not r["anh"]["P01"]["co"]["mo"]
