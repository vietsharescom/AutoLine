"""ALN-EXP-047 v0.6 §3 — test phần đo + kiểm kê (viết TRƯỚC code, QĐ 182). Số thứ tự theo README §3.

Có ở đây (bước kiem_ke / do): (1) đốm tối dài biết trước → dai_soi, tuong_phan đúng · (2) xoay vết + trục sợi → dai_soi gần như không đổi
· (3) nền chỉ trong mask · (5) dev không chứa ảnh cấm · (6) hàm thuần không đọc tệp · (8) co / giãn box ± 50 % → số đo đổi ≤ 10 %
· (9) vết chiếm 1 / 2 / 5 / 10 % box → tuong_phan ổn định · (10) MAD ≈ 0 → khong_do_duoc · (11) nền nhiễm → không đảo dấu
· (12) biên cáp → nền cùng phía, không lấy ngoài cáp · (17) phơi sáng × 0,7 / 1,3 → tuong_phan gần như không đổi.
Viết cùng bước sau (chon / nhanh_d): (4) (7) (13) (14) (15) (16) (18) (19).
"""
import importlib.util
import math
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sp = importlib.util.spec_from_file_location("ng047", next((ROOT / "experiments").glob("ALN-EXP-047_*/ng.py")))
NG = importlib.util.module_from_spec(sp)
sp.loader.exec_module(NG)

SOI = 50.0
SIGMA = 5.0


def _nen(seed=0, h=400, w=400, muc=100.0):
    rng = np.random.default_rng(seed)
    return muc + rng.normal(0, SIGMA, (h, w))


def _vach(anh, cx, cy, dai, rong, goc_do, gia_tri):
    """Vẽ vạch thẳng (tâm cx, cy) dọc trục sợi nghiêng goc_do so với trục dọc ảnh (quy ước be_rong_soi.goc_soi)."""
    t = math.radians(goc_do)
    ux, uy = math.sin(t), math.cos(t)
    vx, vy = math.cos(t), -math.sin(t)
    yy, xx = np.mgrid[0:anh.shape[0], 0:anh.shape[1]]
    du = (xx - cx) * ux + (yy - cy) * uy
    dv = (xx - cx) * vx + (yy - cy) * vy
    anh[(np.abs(du) <= dai / 2) & (np.abs(dv) <= rong / 2)] = gia_tri
    return anh


def _do(anh, mask, box, goc=0.0, chieu="toi"):
    return NG.do_o(anh, mask, box, SOI, goc, chieu)


def test_1_dot_toi_biet_truoc():
    anh = _vach(_nen(), 200, 200, 60, 4, 0, 60.0)
    r = _do(anh, np.ones_like(anh, bool), [180, 160, 40, 80])
    assert "khong_do_duoc" not in r, r
    assert abs(r["dai_soi"] - 60 / SOI) <= 0.05 * 60 / SOI + 1 / SOI
    ky_vong = (60.0 - 100.0) / (0.6745 * SIGMA)             # MAD thô của nhiễu Gauss = 0,6745 σ
    assert r["tuong_phan"] < 0 and abs(r["tuong_phan"] - ky_vong) <= 0.10 * abs(ky_vong)


def test_2_xoay_cung_truc_soi():
    a0 = _do(_vach(_nen(1), 200, 200, 60, 4, 0, 60.0), np.ones((400, 400), bool), [170, 160, 60, 80], goc=0.0)
    a30 = _do(_vach(_nen(1), 200, 200, 60, 4, 30, 60.0), np.ones((400, 400), bool), [160, 160, 80, 80], goc=30.0)
    assert abs(a30["dai_soi"] - a0["dai_soi"]) <= 0.10 * a0["dai_soi"]


def test_3_nen_chi_trong_mask():
    m = np.zeros((400, 400), bool)
    m[:, 150:300] = True
    a = _vach(_nen(2), 200, 200, 60, 4, 0, 60.0)
    b = a.copy()
    b[~m] = 255.0                                          # ngoài dải cáp đổi hẳn — không được ảnh hưởng
    ra, rb = _do(a, m, [180, 160, 40, 80]), _do(b, m, [180, 160, 40, 80])
    assert ra["tuong_phan"] == pytest.approx(rb["tuong_phan"]) and ra["dai_soi"] == pytest.approx(rb["dai_soi"])


def test_5_dev_loai_anh_cam():
    o = [{"ma": "P01", "bo": "pilot"}, {"ma": "P17", "bo": "pilot"}, {"ma": "Q03", "bo": "q4"}, {"ma": "L5", "bo": "l01"},
         {"ma": "L6", "bo": "l01"}]
    du = {"P01": "train_eligible", "L5": "train_eligible", "L6": "R20: gold"}
    dev, ngoai = NG.loc_dev(o, cam_ma={"P17", "P19"}, du_train=du)
    assert [x["ma"] for x in dev] == ["P01", "L5"]
    assert {x["ma"]: x["ly_do"] for x in ngoai} == {"P17": "cam_ma", "Q03": "bo_q4_chi_kiem", "L6": "leak_guard: R20: gold"}


def test_6_ham_thuan_khong_doc_tep(monkeypatch):
    def cam(*a, **k):
        raise AssertionError("hàm thuần không được mở tệp")
    monkeypatch.setattr("builtins.open", cam)
    monkeypatch.setattr(Path, "read_text", cam)
    monkeypatch.setattr(Path, "read_bytes", cam)
    anh = _vach(_nen(3), 200, 200, 60, 4, 0, 60.0)
    _do(anh, np.ones_like(anh, bool), [180, 160, 40, 80])
    NG.loc_dev([{"ma": "P01", "bo": "pilot"}], cam_ma=set(), du_train={"P01": "train_eligible"})
    NG.nhom_cua(["mold"], "")


@pytest.mark.parametrize("he_so", [0.5, 1.5])
def test_8_co_gian_box(he_so):
    anh = _vach(_nen(4), 200, 200, 60, 4, 0, 60.0)
    m = np.ones_like(anh, bool)
    goc = _do(anh, m, [180, 160, 40, 80])
    w, h = 40 * he_so if he_so > 1 else 40, 80 * he_so if he_so > 1 else 70     # thu: vẫn chứa trọn vết 60 px
    moi = _do(anh, m, [200 - w / 2, 200 - h / 2, w, h])
    for k in ("tuong_phan", "dai_soi"):
        assert abs(moi[k] - goc[k]) <= 0.10 * abs(goc[k]), (k, goc[k], moi[k])


@pytest.mark.parametrize("ti_le", [0.01, 0.02, 0.05, 0.10])
def test_9_vet_nho_trong_box_rong(ti_le):
    anh = _vach(_nen(5), 200, 200, 20, 6, 0, 60.0)          # vết 20 × 6 = 120 px²
    canh = math.sqrt(120 / ti_le)
    r = _do(anh, np.ones_like(anh, bool), [200 - canh / 2, 200 - canh / 2, canh, canh])
    ky_vong = (60.0 - 100.0) / (0.6745 * SIGMA)
    assert "khong_do_duoc" not in r, r
    assert abs(r["tuong_phan"] - ky_vong) <= 0.15 * abs(ky_vong)


def test_10_mad_0():
    anh = np.full((400, 400), 100.0)
    anh[170:230, 198:202] = 60.0
    r = _do(anh, np.ones_like(anh, bool), [180, 160, 40, 80])
    assert r.get("khong_do_duoc") == "mad_0"


def test_11_nen_nhiem():
    a = _vach(_nen(6), 200, 200, 60, 4, 0, 60.0)
    goc = _do(a, np.ones_like(a, bool), [180, 160, 40, 80])
    b = _vach(a.copy(), 222, 200, 30, 6, 0, 40.0)          # vết tối khác nằm trong vành nền
    moi = _do(b, np.ones_like(b, bool), [180, 160, 40, 80])
    assert moi["tuong_phan"] < 0 and abs(moi["tuong_phan"] - goc["tuong_phan"]) <= 0.15 * abs(goc["tuong_phan"])


def test_12_bien_cap():
    m = np.zeros((400, 400), bool)
    m[:, 150:300] = True
    a = _vach(_nen(7), 156, 200, 60, 4, 0, 60.0)            # sát mép trái dải cáp
    b = a.copy()
    b[~m] = 0.0
    ra, rb = _do(a, m, [151, 160, 12, 80]), _do(b, m, [151, 160, 12, 80])
    assert "khong_do_duoc" not in ra, ra
    assert ra["tuong_phan"] == pytest.approx(rb["tuong_phan"])
    assert ra["khoang_cach_bien"] < 1.0


@pytest.mark.parametrize("k", [0.7, 1.3])
def test_17_phoi_sang(k):
    a = _vach(_nen(8), 200, 200, 60, 4, 0, 60.0)
    goc = _do(a, np.ones_like(a, bool), [180, 160, 40, 80])
    moi = _do(a * k, np.ones_like(a, bool), [180, 160, 40, 80])
    assert abs(moi["tuong_phan"] - goc["tuong_phan"]) <= 0.05 * abs(goc["tuong_phan"])


def _uv(n_video=6, moi=10, nhom="a", tang="t1"):
    return [{"id": f"{nhom}{tang}{v}_{i}", "nhom": nhom, "tang": tang, "video": f"v{v}"} for v in range(n_video) for i in range(moi)]


def test_15_chon_mau_khong_doc_nhan():
    uv = _uv(nhom="a", tang="t1") + _uv(nhom="a", tang="t2") + _uv(nhom="b", tang="t3")
    q = {("a", "t1"): 12, ("a", "t2"): 13, ("b", "t3"): 33}
    s1 = NG.chon_phan_tang(uv, q, tran_video=0.3, seed=0)
    assert sum(x["nhom"] == "a" and x["tang"] == "t1" for x in s1) == 12
    assert sum(x["nhom"] == "a" and x["tang"] == "t2" for x in s1) == 13
    assert sum(x["nhom"] == "b" for x in s1) == 33               # 6 video × 10 đủ
    from collections import Counter
    for g, tong in (("a", 25), ("b", 33)):
        c = Counter(x["video"] for x in s1 if x["nhom"] == g)
        assert max(c.values()) <= math.floor(0.3 * tong)       # không video nào chiếm phần lớn
    # thêm trường nhãn vào ứng viên KHÔNG đổi kết quả chọn (hàm không đọc nhãn)
    uv2 = [dict(x, tang1="co_vet" if i % 2 else "khong_vet", lop_andy="deposit") for i, x in enumerate(uv)]
    s2 = NG.chon_phan_tang(uv2, q, tran_video=0.3, seed=0)
    assert [x["id"] for x in s1] == [x["id"] for x in s2]
    assert [x["id"] for x in NG.chon_phan_tang(list(reversed(uv)), q, tran_video=0.3, seed=0)] == [x["id"] for x in s1]


def test_15b_thieu_ung_vien_bao_that():
    uv = _uv(n_video=2, moi=3, nhom="b", tang="t3")
    s = NG.chon_phan_tang(uv, {("b", "t3"): 33}, tran_video=0.3, seed=0)
    assert len(s) <= 6 and len(s) == min(6, 2 * math.floor(0.3 * 33))


def test_dot_ung_vien():
    anh = _vach(_nen(9), 200, 200, 30, 6, 0, 50.0)
    vung = np.ones_like(anh, bool)
    bx = NG.dot_ung_vien(anh, vung, SOI, "toi", tranh=[], so_max=5, seed=0)
    assert any(b[0] <= 200 <= b[0] + b[2] and b[1] <= 200 <= b[1] + b[3] for b in bx)
    bx2 = NG.dot_ung_vien(anh, vung, SOI, "toi", tranh=[[180, 170, 40, 60]], so_max=5, seed=0)
    assert not any(b[0] <= 200 <= b[0] + b[2] and b[1] <= 200 <= b[1] + b[3] for b in bx2)


@pytest.mark.parametrize("he_so", [0.5, 0.75, 1.25, 1.5])
def test_box_quanh_tam(he_so):
    b = NG.box_quanh_tam([100, 200, 40, 80], [110, 230], he_so)
    assert b[2] == pytest.approx(40 * he_so) and b[3] == pytest.approx(80 * he_so)
    assert b[0] + b[2] / 2 == pytest.approx(110) and b[1] + b[3] / 2 == pytest.approx(230)     # vẫn chứa tâm đốm (đặt giữa)


# ---------------------------------------------------------------- v0.7 (QĐ 189) — phép đo độc lập box
def _d7(anh, mask, box, goc=0.0, chieu="toi"):
    return NG.do_o_v07(anh, mask, box, SOI, goc, chieu)


@pytest.mark.parametrize("he_so", [0.5, 0.75, 1.25, 1.5])
def test_20_co_gian_giu_neo_y_het(he_so):
    anh = _vach(_nen(10), 200, 200, 60, 4, 0, 60.0)
    m = np.ones_like(anh, bool)
    goc = _d7(anh, m, [180, 160, 40, 80])
    moi = _d7(anh, m, NG.box_quanh_tam([180, 160, 40, 80], [200, 200], he_so))
    for k in ("tuong_phan", "dai_soi", "dien_tich_soi2"):
        assert moi[k] == pytest.approx(goc[k])


@pytest.mark.parametrize("dx,dy", [(12.5, 0), (-12.5, 0), (0, 12.5), (0, -12.5)])
def test_21_doi_neo(dx, dy):
    anh = _vach(_nen(11), 200, 200, 60, 4, 0, 60.0)
    m = np.ones_like(anh, bool)
    goc = _d7(anh, m, [180, 160, 40, 80])
    moi = _d7(anh, m, [180 + dx, 160 + dy, 40, 80])
    for k in ("tuong_phan", "dai_soi", "dien_tich_soi2"):
        assert abs(moi[k] - goc[k]) <= 0.10 * abs(goc[k]), (k, goc[k], moi[k])


def test_22_mo_rong_ra_ngoai_box():
    anh = _vach(_nen(12), 200, 200, 4 * SOI, 4, 0, 60.0)     # vết dài 4 sợi
    r = _d7(anh, np.ones_like(anh, bool), [185, 175, 30, 50])   # box chỉ phủ 1 sợi
    assert abs(r["dai_soi"] - 4.0) <= 0.10 * 4.0, r


def test_23_khong_vuot_mask():
    m = np.zeros((400, 400), bool)
    m[:, 150:300] = True
    anh = _vach(_nen(13), 200, 200, 4, 2 * SOI, 0, 60.0)       # vạch ngang dài 100 px, nửa ngoài mask phía trái? (150–250)
    anh = _vach(anh, 140, 200, 4, 40, 0, 60.0)                 # phần tối nằm NGOÀI mask (120–160) dính liền
    r = _d7(anh, m, [180, 190, 40, 20])
    xs = r["_dot_x"]
    assert min(xs) >= 150


def test_24_hai_dot_chon_gan_neo_co_co():
    anh = _nen(14)
    anh = _vach(anh, 205, 200, 6, 4, 0, 60.0)                  # đốm nhỏ sát neo
    anh = _vach(anh, 230, 225, 30, 8, 0, 60.0)                 # đốm lớn hơn, xa neo (trong cửa sổ tìm 2 × 2 sợi)
    r = _d7(anh, np.ones_like(anh, bool), [180, 180, 40, 40])  # neo (200, 200)
    assert r["n_dot_cua_so"] >= 2
    assert r["dot_lon_nhat_khac"] is True
    assert r["kc_neo_soi"] < 0.3


def test_25_cham_bien():
    """Luật đã duyệt: < 50 % cửa sổ đo trong dải cáp → cờ. Ở mép thẳng, cửa sổ đặt tại tâm đốm luôn ≥ ~50 % trong dải
    → ca thử ở GÓC (mép dải cáp + mép ảnh)."""
    m = np.zeros((400, 400), bool)
    m[:, 150:300] = True
    anh = _vach(_nen(15), 152, 14, 20, 4, 0, 60.0)
    r = _d7(anh, m, [148, 0, 10, 30])
    assert "khong_do_duoc" not in r, r
    assert r["cham_bien"] is True


def test_nhom_cua():
    assert NG.nhom_cua(["mold"], "") == ["a"]
    assert NG.nhom_cua([], "N01") == ["a"]
    assert NG.nhom_cua(["abrasion_nhe"], "") == ["b"]
    assert NG.nhom_cua(["nho_duoi_nguong", "mold"], "") == ["a", "c"]
    assert NG.nhom_cua(["gt_rong"], "") == []
