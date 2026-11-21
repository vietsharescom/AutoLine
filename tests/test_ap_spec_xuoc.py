"""Tin #2721: chạy thử technical spec xước phải ĐỌC ngưỡng từ defect_spec (không chép tay) và gắn cờ đúng chiều."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ap_spec_xuoc as A  # noqa: E402


def test_nguong_doc_tu_defect_spec():
    n = A.nguong()
    assert (n["vs"], n["o_vs"], n["o_pxs"], n["ct"]) == (3.85, 7.5, 16, 2.0)


def test_co_dung_chieu():
    n = A.nguong()
    tren = {"vs": 3.85, "o_vs": 7.5, "o_pxs": 16, "coh": 0.92, "ct": 2.0}
    duoi = {"vs": 3.84, "o_vs": 7.4, "o_pxs": 16, "coh": 0.93, "ct": 1.99}
    assert all(A.co(tren, n).values())
    assert not any(A.co(duoi, n).values())          # coh = 0,93 không < 0,93 → không cờ nặng


def test_loai_cap_theo_be_rong():
    assert A.soi_px(150)[0] == "C" and A.soi_px(300)[0] == "A" and A.soi_px(500)[0] == "B"
