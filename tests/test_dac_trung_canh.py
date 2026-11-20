"""Andy Tin #2621 / #2622: bộ 4 đặc trưng cạnh (scripts/dac_trung_canh.py) — kiểm trên ảnh tổng hợp biết trước đáp án."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import dac_trung_canh as DC  # noqa: E402


def test_lech_goc_gap_ve_0_90():
    assert DC.lech_goc(10, 170) == 20 and DC.lech_goc(0, 90) == 90 and DC.lech_goc(45, 45) == 0


def _anh():
    """Nền = sọc dọc mờ (sợi chạy dọc, hướng 90°) · vết = vạch sáng nét chạy NGANG (0°) giữa ảnh."""
    H = W = 120
    x = np.arange(W)
    g = np.tile(100 + 10 * np.sin(x / 3.0), (H, 1)).astype(np.float32)
    m = np.zeros((H, W), bool)
    m[58:63, 20:100] = True
    g[59:62, 20:100] = 220
    hop_le = np.zeros((H, W), bool)
    hop_le[10:110, 5:115] = True
    nen = DC.vanh_nen(m, hop_le & ~m, soi=30)
    return g, m, nen


def test_vanh_nen_cach_vet():
    """Lỗi bắt được 20/11: vành sát mép vết → hướng 'sợi' bị chính mép vết làm lệch (0° thay 90°)."""
    from scipy import ndimage as ndi
    g, m, nen = _anh()
    assert not (nen & ndi.binary_dilation(m, iterations=DC.KHE)).any() and nen.sum() > 500


def test_huong_soi_va_lech_canh():
    g, m, nen = _anh()
    r = DC.do_vet(g, m, nen)
    assert abs(DC.lech_goc(r["huong_soi"], 90)) < 10, r["huong_soi"]          # sợi dọc
    assert r["lech_canh_soi"] > 60, r                                         # cạnh vết ngang ⟂ sợi
    assert r["nang_luong"] > 0 and r["coh_soi"] > 0.5


def test_vet_khong_noi_thi_nang_luong_thap():
    g, m, nen = _anh()
    g2 = g.copy()
    g2[59:62, 20:100] = g[40, 20:100]                                        # xoá vạch: vết = nền
    assert DC.do_vet(g2, m, nen)["nang_luong"] < DC.do_vet(g, m, nen)["nang_luong"]


def test_thieu_diem_tra_none():
    g, m, nen = _anh()
    assert DC.do_vet(g, np.zeros_like(m), nen) is None
