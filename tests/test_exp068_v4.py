"""EXP-068 (QĐ 230): đo pixel v4 thấy MẢNG TO mà v3 nuốt vào nền + nhánh vết MÀU bắt mảng vàng không tối. Ảnh tổng hợp, < 10 s."""
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))

SOI = 30.0
H, W = 420, 300


def _nen_soi():
    """Sọc sợi dọc: mỗi sợi sáng giữa, tối 2 mép; khe tối hẹp mỗi 1,05 sợi."""
    kc = SOI * 1.05
    xx = np.arange(W)
    pha = (xx % kc) / kc
    hang = 170 + 50 * np.sin(np.pi * pha) ** 0.6
    hang[(pha < 0.06) | (pha > 0.94)] = 70
    rng = np.random.default_rng(0)
    g = np.tile(hang, (H, 1)) + rng.normal(0, 3, (H, W))
    return np.clip(g, 0, 255)


def _ghi(tmp_path, rgb, ten):
    p = tmp_path / f"{ten}.png"
    Image.fromarray(rgb.astype(np.uint8), "RGB").save(p)
    return p


def _phu(ket, o):
    """Tỉ lệ diện tích ô `o` (y0, y1, x0, x1) được vết (loai) có tâm trong ô phủ (theo so_px)."""
    y0, y1, x0, x1 = o
    def f(loai):
        s = sum(v["so_px"] for v in ket["vet"] if v["loai"] == loai and x0 <= v["tam_xy"][0] <= x1 and y0 <= v["tam_xy"][1] <= y1)
        return s / ((y1 - y0) * (x1 - x0))
    return f


@pytest.fixture
def mask():
    return np.ones((H, W), bool)


def test_v4_thay_mang_to_v3_nuot(tmp_path, mask):
    import nen_theo_soi_v3 as V3
    import nen_theo_soi_v4 as V4
    g = _nen_soi()
    o = (150, 270, 90, 210)                       # mảng tối 4 × 4 sợi
    g[o[0]:o[1], o[2]:o[3]] -= 70
    rgb = np.repeat(np.clip(g, 0, 255)[..., None], 3, 2)
    p = _ghi(tmp_path, rgb, "mang_toi")
    V3.K = 2.0
    k3, a3 = V3.do("t3", {"path": str(p), "box": None, "soi": SOI}, mask=mask, out=tmp_path, ve_hinh=False, tra_mang=True)
    k4, a4 = V4.do("t4", {"path": str(p), "box": None, "soi": SOI}, mask=mask, out=tmp_path, mau=False, tra_mang=True)

    def phu_ngoai_khe(k, a):
        # khe bị loại khỏi vùng đo ở CẢ v3 và v4 (thiết kế) → mẫu số = pixel mảng ngoài khe
        (x0, y0), khe = a["o0"], a["khe"]
        n = int((~khe[o[0] - y0:o[1] - y0, o[2] - x0:o[3] - x0]).sum())
        s = sum(v["so_px"] for v in k["vet"] if v["loai"] == "toi" and o[2] <= v["tam_xy"][0] <= o[3] and o[0] <= v["tam_xy"][1] <= o[1])
        return s / max(1, n)
    p3, p4 = phu_ngoai_khe(k3, a3), phu_ngoai_khe(k4, a4)
    assert p3 < 0.30, p3
    assert p4 >= 0.70, p4


def test_v4_nhanh_mau_bat_mang_vang(tmp_path, mask):
    import nen_theo_soi_v4 as V4
    g = _nen_soi()
    rgb = np.repeat(g[..., None], 3, 2)
    o = (150, 270, 90, 210)
    # vàng: giữ độ sáng gần như cũ, đổi màu (R ↑ nhẹ, B ↓ mạnh)
    rgb[o[0]:o[1], o[2]:o[3], 0] += 15
    rgb[o[0]:o[1], o[2]:o[3], 2] -= 90
    p = _ghi(tmp_path, np.clip(rgb, 0, 255), "mang_vang")
    k4 = V4.do("t4m", {"path": str(p), "box": None, "soi": SOI}, mask=mask, out=tmp_path, mau=True)
    assert k4["so_vet_mau"] >= 1
    assert _phu(k4, o)("mau") >= 0.5
