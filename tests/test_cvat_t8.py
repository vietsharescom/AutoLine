"""FID-007 §4 T8 + T12a (bước 2 / J01, QĐ 55): phần kiểm round-trip CVAT là hàm thuần — test không cần máy CVAT."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("cvat_t8", ROOT / "scripts" / "cvat_t8.py")
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)
C = T.C


@pytest.fixture(scope="module")
def tax():
    return C.load()


def _labels(tax):
    """Giả lập nhãn CVAT trả về sau khi tạo project: id CVAT KHÁC class_id (ánh xạ phải theo tên)."""
    out = []
    for k, l in enumerate(C.cvat_labels(tax)):
        a = dict(l["attributes"][0], id=500 + k)
        out.append({"id": 100 + k, "name": l["name"], "type": l["type"], "attributes": [a]})
    return out


def _shape(labels, name, muc):
    l = next(x for x in labels if x["name"] == name)
    return {"type": "rectangle", "label_id": l["id"], "points": [1, 2, 30, 40], "attributes": [{"spec_id": l["attributes"][0]["id"], "value": muc}]}


def _du(tax, labels):
    sh = [_shape(labels, c["name"], c["muc"][-1]) for c in tax["classes"]]
    sh.append(_shape(labels, "deposit", C.CHUA_CHON))                      # box cố ý để trống mức → validator phải chặn
    return sh


def test_doc_shape_theo_ten(tax):
    lb = _labels(tax)
    anns = T.doc_shapes([_shape(lb, "crushed", "light")], lb)
    assert anns == [{"lop": "crushed", "muc": "light", "bbox": [1, 2, 29, 38]}]


def test_kiem_dat(tax):
    lb = _labels(tax)
    r = T.kiem_t8(_du(tax, lb), lb, T.ten_project(tax), tax)
    assert r["ket_luan"] == "ĐẠT" and r["lop_du"] == 7 and r["chan_dung"] == 1 and not r["loi"]


@pytest.mark.parametrize("pha", ["thieu_lop", "muc_sai", "nhan_lech", "ten_cu", "khong_box_trong"])
def test_kiem_canary(tax, pha):
    lb = _labels(tax)
    sh = _du(tax, lb)
    ten = T.ten_project(tax)
    if pha == "thieu_lop":
        sh = [s for s in sh if s["label_id"] != lb[2]["id"]]               # mất bent strand
    elif pha == "muc_sai":
        sh[0]["attributes"][0]["value"] = "superficial"                     # broken strand + superficial
    elif pha == "nhan_lech":
        lb[6]["attributes"][0]["values"] = lb[6]["attributes"][0]["values"][:-1]   # CVAT mất 1 mức của deposit
    elif pha == "ten_cu":
        ten = ten.replace(tax["manifest_sha256"][:12], "0" * 12)            # project mang hash manifest khác
    else:
        sh = sh[:-1]                                                         # không có box để trống mức → chưa kiểm được validator
    assert T.kiem_t8(sh, lb, ten, tax)["ket_luan"] == "KHÔNG ĐẠT"


def test_ten_project_doc_lai(tax):
    assert T.doc_ten_project(T.ten_project(tax)) == {k: v for k, v in C.version_info(tax).items() if k != "manifest_sha256"} | {
        "manifest_sha256_12": tax["manifest_sha256"][:12]}
