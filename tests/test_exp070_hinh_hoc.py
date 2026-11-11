"""EXP-070 (QĐ 228) — kiểm đặc trưng hình học khe trên ảnh tổng hợp: khe thẳng song song (G1 ≈ 0, G2 ≈ 0),
khe cong (G2 > 0), khe rộng (G3 tăng)."""
import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_P = ROOT / "experiments/ALN-EXP-070_20261110_LOP_HINH_DANG/hinh_hoc_khe.py"
_spec = importlib.util.spec_from_file_location("hinh_hoc_khe", _P)
HH = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(HH)

SOI = 30.0
H, W = 300, 300


def _anh(cong=0.0, rong_tu=None, nghieng=0.15):
    """Sợi sáng dọc (nghiêng nhẹ), khe tối mỗi SOI px; cong: lệch sin ở giữa; rong_tu: từ hàng đó trở xuống 1 khe dời xa."""
    G = np.full((H, W), 200.0, np.float32)
    yy = np.arange(H)
    for k in range(-3, 14):
        x = 10 + k * SOI + nghieng * yy
        if cong:
            x = x + cong * np.exp(-((yy - 150) / 30.0) ** 2)
        if rong_tu is not None and k == 5:
            x = np.where(yy >= rong_tu, x + 0.6 * SOI, x)
        for y, xc in zip(yy, x):
            for dx in (-1, 0, 1):
                xi = int(round(xc)) + dx
                if 0 <= xi < W:
                    G[y, xi] = 60.0
    return G


def _do(G, R):
    mk = np.ones(G.shape, bool)
    kh = HH.do_khe(G, mk, SOI)
    assert kh is not None
    kh["G"] = G
    ch = HH.chuan_khung(kh, [[200, 200, 1, 1]], SOI)   # box giả ở góc → chuẩn tính trên gần cả ảnh
    return HH.dac_trung(kh, R, ch, SOI)


def test_khe_thang_g1_g2_nho():
    f = _do(_anh(), [60, 60, 180, 180])
    assert f is not None
    assert f["G1"] < 3.0
    assert f["G2"] < 0.03


def test_khe_cong_g2_lon_hon():
    f0 = _do(_anh(), [60, 60, 180, 180])
    f1 = _do(_anh(cong=12.0), [60, 60, 180, 180])
    assert f1["G2"] > f0["G2"] + 0.02
    assert f1["G1"] > f0["G1"]


def test_khe_rong_g3_tang():
    f0 = _do(_anh(), [60, 160, 220, 120])
    f1 = _do(_anh(rong_tu=150), [60, 160, 220, 120])
    assert f1["G3"] > f0["G3"] + 0.2
