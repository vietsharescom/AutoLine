"""Chuẩn hoá HƯỚNG CÁP (QĐ 14 / FID-003; Andy Tin #1962): trục cáp từ mask cáp bằng PCA → nếu cáp nằm ngang hơn dọc thì xoay 90°
để cáp DỌC (giả định của các engine pixel quét khe theo hàng, vd EXP-065 `nen_theo_soi_v2.tim_khe`). Dùng cho mọi khách.

Dùng lại quy ước xoay của ALN-EXP-020 (`g3.py`): PIL ROTATE_90 = ngược chiều kim đồng hồ = np.rot90(k=1);
điểm (x, y) trên ảnh rộng W → (y, W − 1 − x). Đối chiếu góc với EXP-016 `goc_truc_cap` (m1_khung.csv `goc_deg`).
"""
from __future__ import annotations

import math

import numpy as np


def goc_truc_pca(mask) -> float | None:
    """Góc trục chính của mask cáp, độ, trong (−90, 90]: 0 = ngang (dọc theo x), ±90 = dọc. Mask rỗng / < 2 px → None."""
    ys, xs = np.nonzero(np.asarray(mask) > 0)
    if xs.size < 2:
        return None
    x, y = xs - xs.mean(), ys - ys.mean()
    cxx, cyy, cxy = (x * x).mean(), (y * y).mean(), (x * y).mean()
    g = 0.5 * math.degrees(math.atan2(2 * cxy, cxx - cyy))     # hướng trục phương sai lớn nhất (y hướng xuống)
    return g if g > -90 else g + 180


def can_xoay_doc(mask) -> bool:
    """Cáp gần ngang hơn gần dọc (|góc| < 45°) → cần xoay 90° để dọc."""
    g = goc_truc_pca(mask)
    return g is not None and abs(g) < 45


def xoay_doc(img, mask, box_xywh):
    """Xoay 90° ngược kim (np.rot90 k=1, như EXP-020). Trả (img_x, mask_x, box_x). Ảnh rộng W: (x, y) → (y, W − 1 − x)."""
    W = np.asarray(mask).shape[1]
    x, y, w, h = box_xywh
    return (np.ascontiguousarray(np.rot90(img, 1)), np.ascontiguousarray(np.rot90(mask, 1)),
            [y, W - (x + w), h, w])


def ve_goc(mask_xoay):
    """Mask trên ảnh đã xoay → về hệ ảnh gốc (np.rot90 k=−1)."""
    return np.ascontiguousarray(np.rot90(mask_xoay, -1))
