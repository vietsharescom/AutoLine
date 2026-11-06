"""ALN-176 — phần thuần của scripts/cvat_crushed.py (dữ liệu giả, không đọc nhãn thật / CVAT)."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import cvat_crushed as K  # noqa: E402


def _bo(nhan, anh):
    return {"anh": anh, "nhan": {"anh": nhan}}


def _du():
    rong = {bo: _bo({}, []) for bo in K.BO}
    rong["pilot_t11"] = _bo({"P01": {"box": [{"lop": "long scratch", "muc": "light", "bbox": [0, 0, 5, 50]},
                                             {"lop": "crushed", "muc": "light", "bbox": [10, 20, 6, 40]}]},
                             "P02": {"box": [{"lop": "deposit", "muc": "light", "bbox": [1, 1, 2, 2]}]}},
                            [{"ma": "P01", "path": "a/p01.png", "sha256": "x"}, {"ma": "P02", "path": "a/p02.png", "sha256": "y"}])
    rong["stage1_L01"] = _bo({"L01-01": {"box": [{"lop": "crushed", "bbox": [0, 0, 1, 1], "box_id": "L01-L01-01-001"}]}},
                             [{"ma": "L01-01", "path": "b/l01.png", "sha256": "z"}])
    return rong


def test_gom_chi_anh_co_crushed():
    anh, box = K.gom(_du())
    assert [a["ma"] for a in anh] == ["P01", "L01-01"]
    assert [b["box_id"] for b in box] == ["pilot_t11|P01|1", "stage1_L01|L01-01|0"]
    assert box[0]["points"] == [10, 20, 16, 60] and box[0]["rotation"] == 0.0


def test_gom_trung_ten_tep_dung():
    d = _du()
    d["stage1_L01"]["anh"][0]["path"] = "khac/p01.png"
    with pytest.raises(SystemExit):
        K.gom(d)


def test_diem_cvat_box_xoay_khu_hoi():
    # box xoay 30° quanh tâm (100, 200), w 10 h 60 — dựng obb như cvat_t11._hinh rồi tính ngược
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import cvat_t11 as T
    bbox, xoay = T._hinh({"points": [95, 170, 105, 230], "rotation": 30})
    pts, rot = K.diem_cvat({"bbox": bbox, **xoay})
    assert rot == 30 and max(abs(a - b) for a, b in zip(pts, [95, 170, 105, 230])) < 0.2


def _keo(box, **doi):
    return [{"khung": (b["bo"], b["ma"]), "lop": doi.get(b["box_id"], ("crushed", b["muc"]))[0],
             "muc": doi.get(b["box_id"], ("crushed", b["muc"]))[1], "points": list(b["points"]), "rotation": b["rotation"]} for b in box]


def test_khop_doi_va_giu():
    _, box = K.gom(_du())
    kq, loi, thieu = K.khop(box, _keo(box, **{"pilot_t11|P01|1": ("long scratch", "important")}))
    assert not loi and not thieu
    assert kq["pilot_t11|P01|1"] == {"lop": "long scratch", "muc": "important", "muc_cu": "light", "doi": True}
    assert kq["stage1_L01|L01-01|0"]["doi"] is False


def test_khop_doi_chua_chon_muc_bao_thieu():
    _, box = K.gom(_du())
    _, loi, thieu = K.khop(box, _keo(box, **{"pilot_t11|P01|1": ("long scratch", K.C.CHUA_CHON)}))
    assert not loi and len(thieu) == 1
    # L01 không có mức gốc → đổi không bắt chọn mức
    _, _, thieu = K.khop(box, _keo(box, **{"stage1_L01|L01-01|0": ("long scratch", K.C.CHUA_CHON)}))
    assert not thieu


def test_khop_box_doi_cho_hoac_them_bao_loi():
    _, box = K.gom(_du())
    k = _keo(box)
    k[0]["points"][0] += 3
    k.append({"khung": ("pilot_t11", "P01"), "lop": "crushed", "muc": "light", "points": [0, 0, 1, 1], "rotation": 0.0})
    kq, loi, _ = K.khop(box, k)
    assert "pilot_t11|P01|1" not in kq and len(loi) == 3      # 1 không tìm thấy + 2 thừa (box dời · box thêm)


def test_nhan_moi_chi_doi_box_crushed():
    d = _du()
    _, box = K.gom(d)
    kq, _, _ = K.khop(box, _keo(box, **{"pilot_t11|P01|1": ("long scratch", "important")}))
    moi, so = K.nhan_moi(d["pilot_t11"]["nhan"], "pilot_t11", kq)
    assert so == 1
    assert moi["anh"]["P01"]["box"][1] == {"lop": "long scratch", "muc": "important", "bbox": [10, 20, 6, 40]}
    assert moi["anh"]["P01"]["box"][0] == d["pilot_t11"]["nhan"]["anh"]["P01"]["box"][0]
    assert d["pilot_t11"]["nhan"]["anh"]["P01"]["box"][1]["lop"] == "crushed"      # bản cũ không bị sửa
    moi, so = K.nhan_moi(d["stage1_L01"]["nhan"], "stage1_L01", kq)
    assert so == 0 and "muc" not in moi["anh"]["L01-01"]["box"][0]


def test_nhan_moi_thieu_ket_qua_dung():
    d = _du()
    with pytest.raises(SystemExit):
        K.nhan_moi(d["pilot_t11"]["nhan"], "pilot_t11", {})


def test_diem_cvat_khong_xoay():
    pts, rot = K.diem_cvat({"bbox": [1.5, 2.5, 3, 4]})
    assert pts == [1.5, 2.5, 4.5, 6.5] and rot == 0.0 and not math.isnan(pts[0])
