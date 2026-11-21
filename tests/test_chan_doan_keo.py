"""chan_doan_keo (Andy Tin #2656): luật bắt ranh tối ngang trên cáp xám — ảnh tổng hợp, không cần kho ảnh."""
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import chan_doan_keo as K  # noqa: E402


def _anh(buoc: float, xam_duoi=(0, 0, 0)):
    """Nền nâu, cáp xám dọc x 800–1100 có vân xiên; nửa dưới cáp tối đi `buoc` (thang 0–255)."""
    im = np.zeros((1080, 1920, 3), np.float32)
    im[:] = (60, 110, 160)  # BGR nâu
    yy, xx = np.mgrid[0:1080, 800:1100]
    van = 20 * np.sin((xx + yy * 0.6) / 6.0)
    for c in range(3):
        im[:, 800:1100, c] = 150 + van
    im[600:, 800:1100] -= buoc
    im[600:, 800:1100] += np.array(xam_duoi, np.float32)
    lab = cv2.cvtColor(np.clip(im, 0, 255).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    return lab


def test_ranh_toi_ngang_gan_co():
    r = K.chan_doan_lab(_anh(40), K.nap())
    assert r["cap"] is not None and r["nghi_keo"], r
    assert abs(r["ranh_y"] - 600) <= 30


def test_khong_ranh_khong_co():
    r = K.chan_doan_lab(_anh(0), K.nap())
    assert r["cap"] is not None and not r["nghi_keo"], r


def test_doi_sac_manh_khong_phai_keo():
    """Tối đi nhưng ngả màu mạnh (đỏ / cam) → không phải dạng keo này (dab vượt ngưỡng)."""
    r = K.chan_doan_lab(_anh(40, xam_duoi=(-30, 0, 40)), K.nap())
    assert not r["dat"]["dab"], r
