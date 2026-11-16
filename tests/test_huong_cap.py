"""Chuẩn hoá hướng cáp (QĐ 14 / FID-003, Andy Tin #1962) — src/autoline/huong_cap.py."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autoline import huong_cap as HC  # noqa: E402


def _cap(h=100, w=300, ngang=True, nghieng=0.0):
    m = np.zeros((h, w), bool)
    yy, xx = np.mgrid[0:h, 0:w]
    if ngang:
        m[np.abs((yy - h / 2) - np.tan(np.radians(nghieng)) * (xx - w / 2)) < 15] = True
    else:
        m[:, w // 2 - 15:w // 2 + 15] = True
    return m


def test_goc_pca_ngang_doc_nghieng():
    assert abs(HC.goc_truc_pca(_cap())) < 1
    assert abs(abs(HC.goc_truc_pca(_cap(ngang=False))) - 90) < 1
    assert abs(HC.goc_truc_pca(_cap(nghieng=10)) - 10) < 1.5     # như Hydro ≈ 10° (EXP-016)


def test_can_xoay_doc():
    assert HC.can_xoay_doc(_cap()) and HC.can_xoay_doc(_cap(nghieng=10))
    assert not HC.can_xoay_doc(_cap(ngang=False))
    assert not HC.can_xoay_doc(np.zeros((5, 5), bool))


def test_xoay_doc_cap_thanh_doc_va_box_khop():
    img = np.zeros((100, 300, 3), np.uint8)
    m = _cap()
    box = [200, 40, 50, 20]
    img[40:60, 200:250] = 255
    ix, mx, bx = HC.xoay_doc(img, m, box)
    assert ix.shape[:2] == (300, 100) and not HC.can_xoay_doc(mx)
    x, y, w, h = bx
    assert ix[y:y + h, x:x + w].min() == 255 and ix.sum() == img.sum()   # box đi theo đúng vùng sáng


def test_ve_goc_khu_dung():
    m = np.random.default_rng(0).random((37, 91)) > 0.5
    _, mx, _ = HC.xoay_doc(np.zeros((37, 91, 3)), m, [0, 0, 1, 1])
    assert (HC.ve_goc(mx) == m).all()
