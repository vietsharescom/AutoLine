"""ALN-EXP-059 / 060 (QĐ 207) — phần thuần."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _m(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def test_trung_binh_theo_loai():
    M = _m("ALN-EXP-059_*/ga.py", "ga059")
    assert M.trung_binh_theo_loai({"a": 2, "b": 4, "c": 1}, {"a": "good", "b": "good", "c": "anomaly"}) == {"good": 3.0, "anomaly": 1.0}


def test_muc_rf():
    M = _m("ALN-EXP-060_*/vg.py", "vg060")
    assert M.muc_rf(None, 0.0) == "khong_thay"
    assert M.muc_rf(0.05, 0.2) == "yeu" and M.muc_rf(0.2, 0.2) == "trung_binh" and M.muc_rf(0.5, 0.6) == "manh"
