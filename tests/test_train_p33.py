"""ALN-EXP-049 (ALN-199, QĐ 198) — gộp nhãn train: test phần thuần."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("t049", next((ROOT / "experiments").glob("ALN-EXP-049_*/t.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)


def test_gop_nhan_bo_p17_p19_them_audit_dung_nguon():
    p = {"P01": {"box": [{"lop": "crushed", "bbox": [0, 0, 5, 5]}]}, "P17": {"box": [{"lop": "crushed", "bbox": [1, 1, 2, 2]}]},
         "P19": {"box": []}}
    l01 = {"L01-07": {"box": [{"lop": "long scratch", "bbox": [3, 3, 4, 4]}]}}
    them = {"pilot": {"P01": [[9, 9, 2, 8]], "P17": [[1, 1, 1, 1]]}, "l01": {"L01-07": [[5, 5, 2, 9]]}, "q4": {"Q01": [[0, 0, 1, 1]]}}
    out = M.gop_nhan(p, l01, them)
    assert set(out) == {"P01", "L01-07"}
    assert [b["nguon"] for b in out["P01"]["box"]] == ["andy_ve", "may_andy_xac_nhan"]
    assert out["L01-07"]["box"][-1] == {"lop": M.LOP_TAM_AUDIT, "bbox": [5, 5, 2, 9], "nguon": "may_andy_xac_nhan"}
    assert not any(m.startswith(("Q", "E3")) for m in out)
