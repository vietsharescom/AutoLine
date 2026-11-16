"""ALN-342 — trang verify EXP-139 Bước 1H: quy ước mask vùng cắt (độ dài loạt theo hàng) + luật Reference (README §3 1H)."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP"
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(EXP))


def _nap(ten):
    spec = importlib.util.spec_from_file_location(ten, EXP / f"{ten}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T = _nap("trang_verify_1h")
N = _nap("nhan_verify_1h")
from autoline.geometry import decode_rle, encode_rle  # noqa: E402


@pytest.mark.parametrize("seed", range(5))
def test_rle_hang_khu_hoan_toan(seed):
    m = (np.random.default_rng(seed).random((37, 53)) > 0.6).astype(np.uint8)
    assert np.array_equal(T.giai_rle_hang(T.rle_hang(m), 37, 53), m)


def test_rle_hang_bat_dau_bang_1_va_rong():
    m = np.ones((2, 3), np.uint8)
    assert T.rle_hang(m) == [0, 6]
    assert T.rle_hang(np.zeros((2, 3), np.uint8)) == [6]


def test_khung_cat_trong_anh_va_chua_box():
    x0, y0, x1, y1 = T.khung_cat([1900, 1070, 15, 8], 30, 1920, 1080)
    assert 0 <= x0 < 1900 and 0 <= y0 < 1070 and x1 == 1920 and y1 == 1080


def _mau(mk):
    return {"ma": "H139-900", "lop": "CRUSHED", "vet": "C1_x", "cap": 1, "video": "C01_A01", "khung": "k.png",
            "box_xywh": [10, 10, 5, 5], "soi_px": 30.0, "mask_chuyen_gia_rle": encode_rle(mk)}


def test_dat_giu_mask_chuyen_gia():
    mk = np.zeros((40, 60), np.uint8); mk[10:15, 10:15] = 1
    r, e = N.tao_reference(_mau(mk), {"quyet": "DAT", "active_seconds": 7})
    assert e is None and r["reference_method"] == "LEGACY_VERIFIED" and r["trang_thai_reference"] == "verified"
    assert np.array_equal(decode_rle(r["mask_rle"]), mk) and r["iou_voi_mask_chuyen_gia"] == 1.0


def test_sua_dan_ve_khung_goc_giu_phan_ngoai_cat():
    mk = np.zeros((40, 60), np.uint8); mk[10:15, 10:15] = 1; mk[0, 59] = 1      # 1 px ngoài vùng cắt
    cat = [5, 5, 25, 25]
    moi = np.zeros((20, 20), np.uint8); moi[6:8, 6:12] = 1
    r, e = N.tao_reference(_mau(mk), {"quyet": "SUA", "cat": cat, "mask_sua": T.rle_hang(moi)})
    assert e is None and r["reference_method"] == "HUMAN_CORRECTED"
    full = decode_rle(r["mask_rle"])
    assert full[11:13, 11:17].all() and full[0, 59] == 1 and full.sum() == 12 + 1
    assert r["px_ngoai_cat_giu_nguyen"] == 1


@pytest.mark.parametrize("q", ["SAI_CHO", "KHONG_DU"])
def test_sai_cho_khong_du_la_legacy(q):
    mk = np.zeros((40, 60), np.uint8); mk[1, 1] = 1
    r, e = N.tao_reference(_mau(mk), {"quyet": q})
    assert e is None and r["reference_method"] is None and r["trang_thai_reference"] == "legacy_reference"


@pytest.mark.parametrize("dong,loi", [(None, "chưa quyết"), ({"quyet": None}, "chưa quyết"),
                                      ({"quyet": "SUA", "mask_sua": None}, "không vẽ")])
def test_khong_tu_doan(dong, loi):
    mk = np.zeros((40, 60), np.uint8); mk[1, 1] = 1
    r, e = N.tao_reference(_mau(mk), dong)
    assert r is None and loi in e


def test_sua_thanh_rong_bi_tu_choi():
    mk = np.zeros((40, 60), np.uint8); mk[10, 10] = 1
    r, e = N.tao_reference(_mau(mk), {"quyet": "SUA", "cat": [0, 0, 60, 40], "mask_sua": [2400]})
    assert r is None and "rỗng" in e


def test_trang_khong_doc_output_may():
    src = (EXP / "trang_verify_1h.py").read_text(encoding="utf-8")
    assert "may_hydro" not in src.split('"""', 2)[2], "trang 1H không được đưa output máy vào (README §3 1H)"


def test_30_vet_dau_trai_du_7_lop():
    mau = [{"ma": f"{l}{i}", "lop": l} for l in T.THU_TU_LOP for i in range(15 if l != "BENT_STRAND" else 9)]
    dau = T.thu_tu_xoay_vong(mau)[:30]
    from collections import Counter
    c = Counter(m["lop"] for m in dau)
    assert set(c) == set(T.THU_TU_LOP) and min(c.values()) >= 4
    assert len(T.thu_tu_xoay_vong(mau)) == len(mau)
