"""gom_vung (QĐ 397, Andy Tin #2675): box RF điểm thấp chồng nhau ≥ 3 → 1 box vùng; bỏ box trùng box đang hiện / dưới ngưỡng điểm."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import gom_vung as G  # noqa: E402

CFG = {"diem_min": 0.04, "trung_hien_iomin": 0.5, "lien_ket_iomin": 0.3, "so_box_min": 3}


def _b(x0, y0, x1, y1, s):
    return {"points": [x0, y0, x1, y1], "score": s}


def test_cum_3_box_thanh_vung():
    r = G.gom([_b(100, 0, 140, 200, 0.1), _b(105, 100, 145, 400, 0.06), _b(110, 250, 150, 600, 0.05)], [], CFG)  # chồng ≥ 30 % liên tiếp
    assert len(r) == 1 and r[0]["so_box"] == 3 and r[0]["xyxy"] == [100, 0, 150, 600]


def test_2_box_le_khong_thanh_vung():
    assert G.gom([_b(100, 0, 140, 200, 0.1), _b(105, 150, 145, 400, 0.06)], [], CFG) == []


def test_bo_duoi_nguong_va_trung_box_hien():
    thap = [_b(100, 0, 140, 200, 0.1), _b(105, 150, 145, 400, 0.03), _b(110, 350, 150, 600, 0.05), _b(300, 0, 340, 100, 0.2)]
    assert G.gom(thap, [[90, 0, 160, 650]], CFG) == []   # mọi box ≥ ngưỡng đều nằm trong box đang hiện, box 0,03 dưới ngưỡng
