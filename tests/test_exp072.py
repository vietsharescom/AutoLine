"""EXP-072 — hàm đặc trưng vùng scratch dày đặc trên dữ liệu tổng hợp (mật độ / khoảng cách / phân tán góc / nhãn tên GPT)."""
import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_sp = importlib.util.spec_from_file_location("vdd", ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/vung_day_dac.py")
V = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(V)

SOI = 50.0


def _vet(cx, cy, w, h, n=40):
    return {"tam_xy": [cx, cy], "x": [cx - w / 2, cy - h / 2, w, h], "so_px": n, "ti_le_tuong_phan": 0.4}


def test_mat_do_va_khoang_cach():
    box = [0, 0, 200, 200]                       # 4 × 4 sợi = 16 sợi²
    day = [_vet(20 + 40 * i, 100, 4, 40) for i in range(5)]     # 5 vết cách 40 px = 0,8 sợi
    f = V.dac_trung_box(day, box, SOI, 200 * 200)
    assert f["so_vet"] == 5
    assert abs(f["mat_do"] - 5 / 16) < 1e-9
    assert abs(f["kc_nn"] - 0.8) < 1e-9
    roi = V.dac_trung_box([_vet(100, 100, 4, 40)], box, SOI, 200 * 200)
    assert roi["mat_do"] < f["mat_do"] and np.isnan(roi["kc_nn"])


def test_phan_tan_goc():
    box = [0, 0, 300, 300]
    cung = [_vet(30 + 50 * i, 150, 4, 60) for i in range(5)]           # cùng hướng dọc
    tan = [_vet(30 + 50 * i, 150, w, h) for i, (w, h) in enumerate([(4, 60), (60, 4), (40, 40), (4, 60), (60, 4)])]
    a = V.dac_trung_box(cung, box, SOI, 300 * 300)
    b = V.dac_trung_box(tan, box, SOI, 300 * 300)
    assert a["phan_tan"] < 0.05 and b["phan_tan"] > 0.3
    assert a["huong_tb"] < 5


def test_vet_ngoai_box_bo_qua_va_nhan_ten():
    f = V.dac_trung_box([_vet(500, 500, 4, 40)], [0, 0, 100, 100], SOI, 100 * 100)
    assert f["so_vet"] == 0 and f["phu_ngang"] == 0.0
    assert V.nhan("Long scratches") == "vung" and V.nhan("Surface gouges") == "vung"
    assert V.nhan("Long scratch") == "roi" and V.nhan("Gouge") == "roi" and V.nhan("Surface nick") == "roi"
    assert V.nhan("Scraping") == "khong_ro" and V.nhan("") == "khong_ro" and V.nhan("Strand damage") == "khong_ro"
