"""ALN-EXP-056 (QĐ 206) — phân loại quan hệ box RF bị U2 loại với box chặn."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("u2056", next((ROOT / "experiments").glob("ALN-EXP-056_*/u2.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)


def test_quan_he():
    assert M.quan_he([110, 110, 10, 50], [100, 100, 40, 200]) == "rf_trong_chan"
    assert M.quan_he([100, 100, 40, 200], [110, 110, 10, 50]) == "chan_trong_rf"
    assert M.quan_he([100, 100, 40, 100], [120, 150, 40, 100]) == "giao"
