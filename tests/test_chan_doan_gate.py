"""ALN-EXP-053 (QĐ 204) — chẩn đoán gate / 12 box: test phần thuần."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("cd053", next((ROOT / "experiments").glob("ALN-EXP-053_*/cd.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)


def test_loc_diem_giu_box_dat_nguong():
    rf = [{"id": "a", "score": 0.05}, {"id": "b", "score": 0.3}, {"id": "c", "score": 0.29}]
    assert [b["id"] for b in M.loc_diem(rf, 0.3)] == ["b"]
    assert len(M.loc_diem(rf, 0.0)) == 3


def test_ty_le_qua_gate_theo_anh_bo_anh_khong_box():
    assert M.ty_le_qua_gate([0.5, 0.2, None, 0.3], 0.3) == 2 / 3
    assert M.ty_le_qua_gate([None], 0.3) == 0.0


def test_vi_tri_ngoai():
    assert M.vi_tri_ngoai(1, 2, 5) == "duoi" and M.vi_tri_ngoai(6, 2, 5) == "tren" and M.vi_tri_ngoai(3, 2, 5) == "trong"
