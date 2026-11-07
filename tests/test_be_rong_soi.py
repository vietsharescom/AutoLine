"""ALN-EXP-044 §3.1 / §3.3 (QĐ 163) — đo bề rộng sợi bằng chu kỳ độ sáng + luật gộp vết dài QĐ 133 Q1. Viết trước code."""
import numpy as np
import pytest

from autoline import be_rong_soi as B


def _anh_soc(chu_ky, rong=320, cao=400, x0=100, nhieu=0.0, seed=0):
    """Ảnh xám có dải cáp dọc [x0, x0 + rong) mang sọc dọc chu kỳ `chu_ky` px; mask = dải."""
    rng = np.random.default_rng(seed)
    x = np.arange(x0 + rong + 100)
    hang = 128 + 60 * np.sin(2 * np.pi * x / chu_ky)
    anh = np.tile(hang, (cao, 1)) + nhieu * rng.standard_normal((cao, x.size))
    mask = np.zeros_like(anh, dtype=bool)
    mask[:, x0:x0 + rong] = True
    return anh.astype(np.float32), mask


@pytest.mark.parametrize("chu_ky", [40, 75, 110])
def test_do_chu_ky_dung(chu_ky):
    anh, mask = _anh_soc(chu_ky, nhieu=10)
    kq = B.do_soi(anh, mask)
    assert kq["soi_px"] is not None
    assert abs(kq["soi_px"] - chu_ky) <= 0.05 * chu_ky


@pytest.mark.parametrize("chu_ky", [60, 75, 90])
def test_soi_det_khe_toi_manh(chu_ky):
    """Cáp LineVue thường: 3–4 sợi dẹt sáng, ngăn bằng khe tối rộng ~3 px (ảnh mẫu inspection_04 / _29)."""
    rng = np.random.default_rng(2)
    x = np.arange(600)
    hang = np.full(x.size, 180.0)
    for k in range(0, 600, chu_ky):
        hang[k:k + 3] = 60.0
    anh = np.tile(hang, (400, 1)) + 8 * rng.standard_normal((400, 600))
    anh += np.linspace(-30, 30, 600)[None, :]          # bóng đổ ngang dải
    mask = np.zeros_like(anh, dtype=bool)
    mask[:, 140:420] = True                              # dải 280 px → ~3–4 sợi
    kq = B.do_soi(anh.astype(np.float32), mask)
    assert kq["soi_px"] is not None
    assert abs(kq["soi_px"] - chu_ky) <= 0.05 * chu_ky


def _soc_cheo(chu_ky_ngang, goc_do, rong=320, cao=400, x0=100):
    """Khe tối mảnh chạy chéo góc `goc_do` so với trục dọc; khoảng cách theo hàng ngang = chu_ky_ngang."""
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:cao, 0:x0 + rong + 100]
    u = xx - yy * np.tan(np.radians(goc_do))          # toạ độ ngang dọc theo sợi
    anh = np.where(np.mod(u, chu_ky_ngang) < 3, 60.0, 180.0) + 8 * rng.standard_normal(u.shape)
    mask = np.zeros(u.shape, dtype=bool)
    mask[:, x0:x0 + rong] = True
    return anh.astype(np.float32), mask


@pytest.mark.parametrize("goc", [-25, 0, 15, 25])
def test_goc_soi(goc):
    anh, mask = _soc_cheo(75, goc)
    g = B.goc_soi(anh, mask)
    assert g is not None and abs(g - goc) <= 2.0


def test_soi_vuong_goc_theo_goc():
    anh, mask = _soc_cheo(75, 20)
    kq = B.do_soi(anh, mask)
    assert abs(kq["kc_ngang_px"] - 75) <= 0.05 * 75
    assert abs(kq["goc_do"] - 20) <= 2.0
    assert abs(kq["soi_px"] - 75 * np.cos(np.radians(20))) <= 0.05 * 75


def test_khong_co_soc_thi_khong_do():
    rng = np.random.default_rng(1)
    anh = (128 + 20 * rng.standard_normal((400, 600))).astype(np.float32)
    mask = np.zeros_like(anh, dtype=bool)
    mask[:, 100:420] = True
    assert B.do_soi(anh, mask)["soi_px"] is None


def test_mask_rong_thi_khong_do():
    anh, _ = _anh_soc(75)
    assert B.do_soi(anh, np.zeros_like(anh, dtype=bool))["soi_px"] is None


# ---- luật gộp Q1 (cáp dọc: trục cáp = trục y; box [x0, y0, x1, y1])
def test_gop_khe_nho_hon_nguong():
    out = B.gop_vet_dai([[100, 0, 120, 100], [102, 140, 122, 240]], khe_px=50)
    assert out == [[100, 0, 122, 240]]


def test_khong_gop_khe_lon_hon_nguong():
    b = [[100, 0, 120, 100], [102, 160, 122, 260]]
    assert sorted(B.gop_vet_dai(b, khe_px=50)) == sorted(b)


def test_khong_gop_khi_lech_ngang():
    b = [[100, 0, 120, 100], [115, 120, 135, 220]]     # chồng ngang 5 / 20 = 25 % < 50 %
    assert sorted(B.gop_vet_dai(b, khe_px=50)) == sorted(b)


def test_chuoi_ba_box_thanh_mot():
    b = [[100, 0, 120, 100], [101, 130, 121, 230], [100, 260, 120, 360]]
    assert B.gop_vet_dai(b, khe_px=40) == [[100, 0, 121, 360]]


def test_khe_bang_0_khong_doi():
    b = [[100, 0, 120, 100], [100, 101, 120, 200]]
    assert sorted(B.gop_vet_dai(b, khe_px=0)) == sorted(b)


def test_box_chong_nhau_doc_van_gop():
    out = B.gop_vet_dai([[100, 0, 120, 100], [100, 80, 120, 200]], khe_px=10)
    assert out == [[100, 0, 120, 200]]


# ---- QĐ 164: sợi cho ảnh mới (đo → bảng video → loại cáp theo bề rộng dải) + khoá video theo tên tệp
LOAI = [{"loai": "C", "dai_min": 0, "dai_max": 170, "soi_px": 43.6},
        {"loai": "A", "dai_min": 170, "dai_max": 380, "soi_px": 69.3},
        {"loai": "B", "dai_min": 380, "dai_max": 10000, "soi_px": 56.0}]


def test_khoa_video_theo_ten_tep():
    assert B.khoa_video("good/val_normal_new_inspection_04_unspecified_f1.jpg") == "inspection_04"
    assert B.khoa_video("good/val_normal_old_old_video_1_k_655xxx_win_20240617_10_06_12_pro_x.jpg") == "old_old_video_1"


def test_soi_cho_anh_uu_tien_bang_video():
    anh, mask = _anh_soc(75)
    assert B.soi_cho_anh(anh, mask, "inspection_04", {"inspection_04": 69.3}, LOAI) == (69.3, "bang_video")


def test_soi_cho_anh_do_khi_video_moi():
    anh, mask = _anh_soc(60, nhieu=5)
    s, nguon = B.soi_cho_anh(anh, mask, "inspection_99", {}, LOAI)
    assert nguon == "do_anh" and abs(s - 60) <= 3


def test_soi_cho_anh_theo_loai_cap_khi_khong_do_duoc():
    rng = np.random.default_rng(1)
    anh = (128 + 20 * rng.standard_normal((400, 600))).astype(np.float32)
    mask = np.zeros_like(anh, dtype=bool)
    mask[:, 100:380] = True                                   # dải 280 px → loại A
    assert B.soi_cho_anh(anh, mask, "inspection_99", {}, LOAI) == (69.3, "loai_cap_A")
