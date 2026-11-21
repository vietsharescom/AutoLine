"""Tin #2721: chạy thử technical spec xước phải ĐỌC ngưỡng từ defect_spec (không chép tay) và gắn cờ đúng chiều."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ap_spec_xuoc as A  # noqa: E402


def test_nguong_doc_tu_defect_spec():
    n = A.nguong()
    assert (n["vs"], n["o_vs"], n["o_pxs"], n["ct"]) == (3.85, 7.5, 16, 2.0)
    assert n["o_noi_lom_tat_cap"] == ["B", "C"]          # QĐ 403


def test_co_dung_chieu():
    n = A.nguong()
    tren = {"vs": 3.85, "o_vs": 7.5, "o_pxs": 16, "coh": 0.92, "ct": 2.0}
    duoi = {"vs": 3.84, "o_vs": 7.4, "o_pxs": 16, "coh": 0.93, "ct": 1.99}
    assert all(A.co(tren, n).values())
    assert not any(A.co(duoi, n).values())          # coh = 0,93 không < 0,93 → không cờ nặng


def test_loai_cap_theo_be_rong():
    assert A.soi_px(150)[0] == "C" and A.soi_px(300)[0] == "A" and A.soi_px(500)[0] == "B"


def test_vai_qd402_doc_tu_spec():
    """QĐ 402 (Tin #2750): phân vai chính / phụ / tham khảo đọc từ defect_spec."""
    v = A.nguong()["vai"]
    assert v["gom_lai_khong_dat"] == "chinh" and v["gop_box"] == "chinh" and v["roi_chap_nhan"] == "chinh"
    assert v["vung_day_dac"] == "phu" and v["noi_lom_lam_cham"] == "phu"
    assert v["nang_nghi_khong_dat"] == "tham_khao"


def test_z_theo_video_chi_dung_nen_cung_video():
    """Nền = good cùng video (≥ 5 ảnh); video không có nền → NaN, không mượn nền video khác."""
    import numpy as np
    import pandas as pd
    rows = [{"video": "v1", "nen": True, **{c: x for c in A.CHI_SO_Z}} for x in (1, 2, 3, 4, 5)]
    rows += [{"video": "v1", "nen": False, **{c: 9.0 for c in A.CHI_SO_Z}},
             {"video": "v2", "nen": False, **{c: 9.0 for c in A.CHI_SO_Z}}]
    d = pd.DataFrame(rows)
    z = A.z_theo_video(d, d.nen)
    assert z.loc[5, "z_ct"] > 3 and abs(z.loc[2, "z_ct"]) < 1e-9     # trung vị nền = 3
    assert np.isnan(z.loc[6, "z_ct"])
