"""ALN-EXP-054 (QĐ 205) — phần thuần: luật chọn ngưỡng khoá · nguồn box · xếp loại 3 mức."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("pn054", next((ROOT / "experiments").glob("ALN-EXP-054_*/pn.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)

B0 = {"P03": 0.16, "R03": 0.39, "R_tam": 0.77, "thao_tac_anh": 4.2}


def test_chon_nguong_thao_tac_thap_nhat_trong_gioi_han():
    uv = {0.1: {"P03": 0.17, "R03": 0.39, "R_tam": 0.77, "thao_tac_anh": 4.0},
          0.2: {"P03": 0.18, "R03": 0.375, "R_tam": 0.755, "thao_tac_anh": 3.8},
          0.3: {"P03": 0.19, "R03": 0.31, "R_tam": 0.68, "thao_tac_anh": 3.6}}
    assert M.chon_nguong_box(B0, uv) == 0.2              # 0.3 vượt giới hạn recall


def test_chon_nguong_bat_buoc_precision_tang():
    uv = {0.1: {"P03": 0.16, "R03": 0.39, "R_tam": 0.77, "thao_tac_anh": 3.0}}
    assert M.chon_nguong_box(B0, uv) is None


def test_nguon_box():
    assert M.nguon_box(["G3", "R1"]) == "gpt" and M.nguon_box(["R0"]) == "rf"


def test_xep_loai():
    assert M.xep_loai(False, []) == "KHÔNG ĐẠT"
    assert M.xep_loai(True, [[-0.5, -0.1], [-0.4, -0.02]]) == "ĐẠT"
    assert M.xep_loai(True, [[-0.5, -0.1], [-0.4, 0.05]]) == "CHƯA ĐỦ BẰNG CHỨNG"
