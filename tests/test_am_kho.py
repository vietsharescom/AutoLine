"""ALN-EXP-050 (QĐ 200) — âm khó: test phần thuần, viết trước code."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _M():
    sp = importlib.util.spec_from_file_location("ak050", next((ROOT / "experiments").glob("ALN-EXP-050_*/ak.py")))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def test_1_chi_lay_rac_anh_train():
    M = _M()
    rows = [{"nhan": "rac_that", "nhom": "A", "ma": "P01", "box": [1, 1, 5, 5]}, {"nhan": "rac_that", "nhom": "B", "ma": "Q03", "box": [1, 1, 5, 5]},
            {"nhan": "rac_that", "nhom": "C", "ma": "P02", "box": [1, 1, 5, 5]}, {"nhan": "vet_dung", "nhom": "A", "ma": "P01", "box": [1, 1, 5, 5]},
            {"nhan": "rac_that", "nhom": "A", "ma": "P17", "box": [1, 1, 5, 5]}, {"nhan": "rac_that", "nhom": "B", "ma": "L01-03", "box": [2, 2, 5, 5]}]
    out = M.chon_rac_train(rows, {"P01", "P02", "L01-03"})
    assert [(r["ma"], r["box"]) for r in out] == [("P01", [1, 1, 5, 5]), ("L01-03", [2, 2, 5, 5])]


def test_2_o_am_kho_trong_anh_chua_tam():
    M = _M()
    for box, crop in (((900, 500, 20, 60), (800, 0, 1200, 1080)), ((5, 5, 10, 10), (0, 0, 400, 1080)), ((1900, 1060, 15, 15), (1500, 0, 1920, 1080))):
        x0, y0, x1, y1 = M.o_am_kho(box, crop, 1920, 1080, 512)
        cx, cy = box[0] + box[2] / 2, box[1] + box[3] / 2
        assert x1 - x0 == 512 and y1 - y0 == 512
        assert 0 <= x0 and 0 <= y0 and x1 <= 1920 and y1 <= 1080
        assert x0 <= cx <= x1 and y0 <= cy <= y1


def test_3_vet_trong_o_giu_nhan_va_4_lap_3():
    M = _M()
    lbl = [{"bbox": [700, 300, 20, 100], "class_id": "long scratch"}]
    o = M.dung_o_am_kho([{"ma": "P01", "box": [690, 380, 30, 30]}], {"P01": (600, 0, 1000, 1080)}, {"P01": (1920, 1080)},
                        {"P01": lbl}, 512, 0.5, lap=3)
    assert len(o) == 3 and len({k for k, _, _, _ in o}) == 3
    for k, ma, t, nhan in o:
        assert ma == "P01" and len(nhan) == 1 and nhan[0]["class_id"] == "long scratch"


def test_5_o_cham_bat_dinh():
    M = _M()
    t = (100, 100, 612, 612)
    assert M.o_cham_bat_dinh(t, [[600, 600, 50, 50]])          # giao góc
    assert not M.o_cham_bat_dinh(t, [[612, 100, 30, 30]])      # chạm mép, không giao
    assert not M.o_cham_bat_dinh(t, [])