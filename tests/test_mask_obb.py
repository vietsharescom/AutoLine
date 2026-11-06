"""ALN-FID-008 v0.2 (QĐ 141) — T1–T6 · T9: hàm thuần mask_obb (mask / ảnh tổng hợp, không SAM / GPU). Viết TRƯỚC code."""
import math

import numpy as np
import pytest

from autoline import mask_obb as M

H, W = 1080, 1920


# ---------- tiện ích dựng mask tổng hợp ----------
def vach(h, w, p0, p1, rong=3):
    """mask đoạn thẳng p0 → p1 (x, y), bề rộng `rong` px."""
    yy, xx = np.mgrid[0:h, 0:w]
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    t = ((xx - x0) * dx + (yy - y0) * dy) / L
    d = np.abs((xx - x0) * dy - (yy - y0) * dx) / L
    return (t >= 0) & (t <= L) & (d <= rong / 2)


def goc_lech(a, b):
    d = abs(a - b) % 180
    return min(d, 180 - d)


# ---------- T1: crop vuông ↔ ảnh gốc ----------
@pytest.mark.parametrize("box", [(900, 400, 930, 700), (0, 0, 20, 300), (1890, 1000, 1919, 1079), (5, 500, 1915, 520)])
@pytest.mark.parametrize("s_min", [64, 256, 2000])
def test_T1_crop_khu_hoi(box, s_min):
    cr = M.crop_vuong((H, W), box, s_min=s_min, k_le=1.2)
    S = cr["S"]
    x0, y0 = cr["goc"]
    assert S >= s_min and S >= 1.2 * max(box[2] - box[0], box[3] - box[1]) - 1
    assert x0 <= box[0] and y0 <= box[1] and x0 + S >= box[2] and y0 + S >= box[3]      # box nằm trọn trong crop
    rng = np.random.default_rng(0)
    m = rng.random((S, S)) > 0.5
    m &= M.vung_trong_anh(cr, (H, W))                                                 # phần pad ngoài ảnh không có pixel
    full = M.dan_mask(m, cr, (H, W))
    assert full.shape == (H, W) and full.sum() == m.sum()
    assert np.array_equal(M.cat_vuong(full, cr), m)


def test_T1_cat_anh_pad_khong_meo():
    img = np.arange(30 * 40 * 3, dtype=np.uint8).reshape(30, 40, 3)
    cr = M.crop_vuong((30, 40), (2, 2, 10, 10), s_min=64, k_le=1.2)
    c = M.cat_vuong(img, cr)
    assert c.shape == (64, 64, 3)
    x0, y0 = cr["goc"]
    assert np.array_equal(c[-y0:-y0 + 30, -x0:-x0 + 40], img)                         # ảnh dán nguyên, không co giãn


# ---------- điểm dương dọc trục (P2) ----------
def test_diem_truc_box_dung_va_obb():
    assert M.diem_truc((100, 0, 110, 400)) == [[105.0, 100.0], [105.0, 200.0], [105.0, 300.0]]
    obb = [[0, 0], [400, 0], [400, 10], [0, 10]]
    assert M.diem_truc(None, obb=obb) == [[100.0, 5.0], [200.0, 5.0], [300.0, 5.0]]


# ---------- T2: obb_robust trên 7 mask tổng hợp ----------
BOX = (900, 300, 960, 800)            # box dọc 60 × 500


def test_T2_thang():
    m = vach(H, W, (930, 320), (930, 780), 3)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated"
    assert goc_lech(r["truc_deg"], 90) <= 2 and abs(r["dai_px"] - 461) / 461 <= 0.05


def test_T2_cong():
    m = vach(H, W, (930, 320), (940, 550), 3) | vach(H, W, (940, 550), (930, 780), 3)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated" and goc_lech(r["truc_deg"], 90) <= 2


def test_T2_dut_doan_tren_truc():
    m = vach(H, W, (930, 320), (930, 500), 3) | vach(H, W, (930, 540), (930, 780), 3)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated" and abs(r["dai_px"] - 461) / 461 <= 0.05 and r["n_manh"] == 2


def test_T2_hai_vet_song_song_sat_nhau():
    m = vach(H, W, (925, 320), (925, 780), 3) | vach(H, W, (935, 320), (935, 780), 3)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated" and goc_lech(r["truc_deg"], 90) <= 2 and r["rong_px"] >= 10


def test_T2_cham_xa_truc():
    m = vach(H, W, (930, 320), (930, 780), 3)
    m[600:604, 952:956] = True
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated" and r["rong_px"] <= 6       # chấm bị bỏ, bề rộng không phình


def test_T2_be_rong_khong_deu():
    m = vach(H, W, (930, 320), (930, 550), 2) | vach(H, W, (930, 550), (930, 780), 8)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_generated" and goc_lech(r["truc_deg"], 90) <= 2


def test_T2_rong():
    r = M.obb_robust(np.zeros((H, W), bool), BOX)
    assert r["trang_thai"] == "fallback_original_box" and r["obb"] is None


# ---------- T3: chấm xa trục không kéo dài OBB > 5 % ----------
def test_T3_cham_dau_truc_khong_keo_dai():
    m = vach(H, W, (930, 400), (930, 700), 3)
    r0 = M.obb_robust(m, BOX)
    m2 = m.copy()
    m2[790:793, 955:958] = True                                             # chấm xa (đầu box, lệch trục)
    r1 = M.obb_robust(m2, BOX)
    assert r1["dai_px"] <= 1.05 * r0["dai_px"]


def test_T3_cham_2_den_5_pt_khong_loc_duoc_theo_luat_fid():
    # GIỚI HẠN luật §3.3 (ghi lại, không sửa — QĐ 141): bề rộng robust bước 2 tính percentile trên MỌI pixel → chấm > 2 % mask
    # làm bề rộng phình → "xa trục > 3 × bề rộng" không còn đúng → chấm được giữ (OBB phình ngang). Báo ở EXP-030 nếu gặp.
    m = vach(H, W, (930, 400), (930, 700), 3)
    m[550:556, 950:956] = True                                              # 36 px = 3,8 % mask, cách trục ~22 px
    r = M.obb_robust(m, BOX)
    assert r["n_manh"] == 2 and r["rong_px"] > 20


# ---------- T4: gộp cùng trục ----------
def _b(i, xyxy, diem=0.5):
    return {"id": i, "xyxy": xyxy, "diem": diem, "nguon": [f"n{i}"]}


def test_T4_ba_box_ngan_cung_truc_thanh_mot():
    bx = [_b(1, (100, 100, 110, 200), 0.3), _b(2, (100, 205, 110, 300), 0.9), _b(3, (101, 308, 111, 400), 0.4)]
    out = M.gop_cung_truc(bx, g=1.0)
    assert len(out) == 1
    o = out[0]
    assert o["xyxy"] == (100, 100, 111, 400) and o["diem"] == 0.9 and o["tu"] == [1, 2, 3] and o["nguon"] == ["n1", "n2", "n3"]


def test_T4_song_song_xa_khong_gop():
    bx = [_b(1, (100, 100, 110, 300)), _b(2, (120, 100, 130, 300))]       # lệch ngang 20 > 0,5 × 10
    assert len(M.gop_cung_truc(bx, g=1.0)) == 2


def test_T4_lech_20_do_khong_gop():
    obb = M.obb_tu_truc(105, 350, 70, 100, 10)                            # trục 70° — lệch 20° so với box dọc (90°)
    bx = [_b(1, (100, 100, 110, 300)), {"id": 2, "obb": obb, "diem": 0.5, "nguon": ["n2"]}]
    assert len(M.gop_cung_truc(bx, g=1.0)) == 2


def test_T4_hon_qua_g_khong_gop():
    bx = [_b(1, (100, 100, 110, 200)), _b(2, (100, 215, 110, 300))]       # hở 15 > 1 × 10
    assert len(M.gop_cung_truc(bx, g=1.0)) == 2
    assert len(M.gop_cung_truc(bx, g=1.5)) == 1


def test_T4_bat_bien_thu_tu():
    bx = [_b(1, (100, 100, 110, 200)), _b(2, (100, 205, 110, 300)), _b(3, (300, 100, 310, 200)), _b(4, (101, 308, 111, 400))]
    a = M.gop_cung_truc(bx, g=1.0)
    b = M.gop_cung_truc(list(reversed(bx)), g=1.0)
    assert a == b and len(a) == 2


# ---------- T5 / T9: co bề ngang ----------
def _anh_vach(x_vach, rong=3, nhieu=1.0, seed=0):
    rng = np.random.default_rng(seed)
    img = 120 + rng.normal(0, nhieu, (400, 200))
    img[:, x_vach:x_vach + rong] -= 40
    return np.clip(img, 0, 255).astype(np.uint8)


def test_T5_co_vao_vach():
    img = _anh_vach(100)
    r = M.co_be_ngang(img, (87, 50, 113, 350), m=2)                        # box rộng 26
    x0, _, x1, _ = r["xyxy"]
    assert r["co"] and 3 <= x1 - x0 <= 7 and x0 <= 100 and x1 >= 103


def test_T5_nen_phang_khong_co():
    img = np.full((400, 200), 120, np.uint8)
    r = M.co_be_ngang(img, (87, 50, 113, 350), m=2)
    assert not r["co"] and r["xyxy"] == (87, 50, 113, 350)


def test_T5_box_khong_thuon_khong_co():
    r = M.co_be_ngang(_anh_vach(100), (87, 50, 113, 100), m=2)              # 26 × 50 < 3 lần
    assert not r["co"]


def test_T9_khe_toi_sat_mep_khong_co():
    img = _anh_vach(88, rong=2)                                            # khe tối ở mép trái box
    r = M.co_be_ngang(img, (87, 50, 113, 350), m=2)
    assert not r["co"]


# ---------- T9: ca biên trạng thái ----------
def test_T9_vet_manh_40pt_khong_fallback():
    box = (900, 300, 1000, 800)                                            # 100 × 500; vết 2 × 200 = 0,8 % diện tích
    m = vach(H, W, (950, 400), (950, 600), 2)
    assert m.sum() < 0.02 * 100 * 500
    assert M.obb_robust(m, box)["trang_thai"] == "obb_generated"


def test_T9_box_gan_vuong_mask_xien_18_khong_uncertain():
    box = (900, 300, 1100, 520)                                            # 200 × 220 — atan ≈ 42°
    c, L = (1000, 410), 180
    t = math.radians(90 - 18)
    p0 = (c[0] - L / 2 * math.cos(t), c[1] - L / 2 * math.sin(t))
    p1 = (c[0] + L / 2 * math.cos(t), c[1] + L / 2 * math.sin(t))
    assert M.obb_robust(vach(H, W, p0, p1, 3), box)["trang_thai"] == "obb_generated"


def test_T9_box_thuon_mask_lech_20_uncertain():
    box = (900, 300, 970, 800)                                             # 70 × 500 — atan ≈ 8°
    c, L = (935, 550), 180
    t = math.radians(90 - 20)
    p0 = (c[0] - L / 2 * math.cos(t), c[1] - L / 2 * math.sin(t))
    p1 = (c[0] + L / 2 * math.cos(t), c[1] + L / 2 * math.sin(t))
    r = M.obb_robust(vach(H, W, p0, p1, 3), box)
    assert r["trang_thai"] == "obb_uncertain" and "góc" in r["ly_do"]


def test_uncertain_qua_ngan():
    m = vach(H, W, (930, 500), (930, 600), 7)       # dài 101 < 0,3 × 500; rộng 7 → diện tích ≥ 2 % box (không rơi vào fallback trước)
    r = M.obb_robust(m, BOX)
    assert r["trang_thai"] == "obb_uncertain"


def test_uncertain_nhieu_manh():
    m = np.zeros((H, W), bool)
    for y in (320, 420, 520, 620, 720):
        m |= vach(H, W, (930, y), (930, y + 60), 3)
    assert M.obb_robust(m, BOX)["trang_thai"] == "obb_uncertain"


# ---------- T6: xu_ly — số box, toạ độ, không NaN ----------
class GiaSam:
    """Thay SAM 3: trả mask vạch dọc giữa box trong ảnh nó nhận (crop hoặc cả ảnh); ghi cỡ ảnh nhận."""
    def __init__(self):
        self.nhan = []

    def segment(self, img, xyxy, points=None):
        h, w = img.shape[:2]
        self.nhan.append((h, w))
        x0, y0, x1, y1 = xyxy
        cx = (x0 + x1) / 2
        return vach(h, w, (cx, y0 + 5), (cx, y1 - 5), 3), 0.9, {"tensor_hw": [1008, 1008], "mask_lowres_hw": [288, 288]}


@pytest.mark.parametrize("che_do", ["full", "crop", "crop_zoom"])
@pytest.mark.parametrize("prompt", ["P1", "P2"])
def test_T6_xu_ly(che_do, prompt):
    img = np.zeros((H, W, 3), np.uint8)
    bx = [_b(1, (900, 300, 960, 800)), _b(2, (10, 10, 40, 300)), _b(3, (1880, 900, 1919, 1079))]
    out, masks = M.xu_ly(img, bx, che_do, prompt, {"s_min": 256, "k_le": 1.2}, GiaSam())
    assert len(out) == 3 and len(masks) == 3
    for o, b in zip(out, bx):
        assert o["box_goc"] == b["xyxy"] and o["che_do"] == che_do and o["prompt"] == prompt
        assert o["trang_thai"] in M.TRANG_THAI
        for k in ("truc_deg", "dai_px", "rong_px", "t_ms"):
            assert o[k] is None or math.isfinite(o[k])
        if o["obb_moi"]:
            assert all(-1 <= x <= W and -1 <= y <= H for x, y in o["obb_moi"])
        if che_do == "crop_zoom":
            assert o["crop_xyxy"] is not None and o["he_so"] == pytest.approx(1008 / o["S"])
        if che_do == "crop":                                               # v0.3: khung max(S, 1008), không phóng
            assert o["crop_xyxy"] is not None and o["he_so"] == pytest.approx(min(1.0, 1008 / o["S"]))
        assert masks[o["id"]].shape == (H, W)


@pytest.mark.parametrize("che_do", ["full", "crop", "crop_zoom"])
def test_box_vuot_mep_anh_duoc_kep(che_do):
    # box người vẽ có thể lố mép ảnh vài px (thật: pilot y0 = -2,9) → kẹp trong ảnh, không dừng
    img = np.zeros((H, W, 3), np.uint8)
    out, _ = M.xu_ly(img, [_b(1, (858.6, -2.9, 899.2, 91.9)), _b(2, (1890, 1000, 1925, 1085))], che_do, "P1",
                     {"s_min": 128, "k_le": 1.2}, GiaSam())
    assert len(out) == 2 and out[0]["box_goc"] == (858.6, -2.9, 899.2, 91.9)


def test_v03_crop_khung_khong_phong_va_zoom():
    img = np.zeros((H, W, 3), np.uint8)
    b = [_b(1, (900, 300, 960, 500))]                                     # S = 256 < 1008
    g = GiaSam()
    out, m = M.xu_ly(img, b, "crop", "P1", {"s_min": 256, "k_le": 1.2}, g)
    assert g.nhan == [(1008, 1008)] and out[0]["S"] == 256                 # B: crop 256 đặt trong khung 1008
    g2 = GiaSam()
    out2, m2 = M.xu_ly(img, b, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, g2)
    assert g2.nhan == [(256, 256)]                                         # C: crop 256 đưa thẳng → processor phóng
    assert m[1].sum() == m2[1].sum() > 0                                   # cùng vạch giả → cùng mask ảnh gốc (ánh xạ đúng)
    g3 = GiaSam()
    M.xu_ly(img, [_b(1, (900, 100, 960, 1000))], "crop", "P1", {"s_min": 256, "k_le": 1.2}, g3)
    assert g3.nhan == [(1080, 1080)]                                       # S = 1080 > 1008 → khung = S (thu nhỏ như C)


# ---------- T10 (v0.4, QĐ 144): nhánh E loang cục bộ ----------
def _anh_loang(tuong_phan=-12, nhieu=2.0, seed=0, khe=0):
    """nền 120 + nhiễu σ `nhieu`; box (100, 500)–(400, 526) ngang 300 × 26; vạch 3 px dòng 512–514, x 115–385 (270 px = 90 % box).
    `khe` ≠ 0: khe sát mép trên box (dòng 500–501, cả bề dài) tương phản `khe`."""
    rng = np.random.default_rng(seed)
    g = 120 + rng.normal(0, nhieu, (H, W))
    g[512:515, 115:386] += tuong_phan
    if khe:
        g[500:502, 100:400] += khe
    return np.clip(g, 0, 255).astype(np.uint8)


BOX_E = (100, 500, 400, 526)


@pytest.mark.parametrize("tp", [-12, 12])                              # vạch tối và vạch sáng
def test_T10_vach_mo_ra_mask_manh(tp):
    m, meta = M.loang(_anh_loang(tp), BOX_E)
    assert m.shape == (H, W) and meta["n_gieo"] == 3
    r = M.obb_robust(m, BOX_E)
    assert r["trang_thai"] == "obb_generated"
    assert 2 <= round(r["rong_px"]) <= 5 and r["dai_px"] >= 0.9 * 270     # PCA lệch trục rất nhỏ → 5,02 với mask 5 dòng
    assert goc_lech(r["truc_deg"], 0) <= 2
    ys, _ = np.nonzero(m)
    assert ys.min() >= 509 and ys.max() <= 517                          # chỉ quanh vạch


def test_T10_nen_phang_fallback():
    m, meta = M.loang(_anh_loang(0), BOX_E)
    assert M.obb_robust(m, BOX_E)["trang_thai"] == "fallback_original_box"


def test_T10_khe_mep_khong_loang_vao_khe():
    m, meta = M.loang(_anh_loang(-12, khe=-25), BOX_E)
    ys, _ = np.nonzero(m)
    assert meta["n_gieo"] == 3 and ys.min() >= 509                       # khe dòng 500–501 không nằm trong mask
    assert M.obb_robust(m, BOX_E)["trang_thai"] == "obb_generated"


def test_T10_mask_trong_box_mo_rong():
    m, _ = M.loang(_anh_loang(-40), BOX_E)                               # tương phản mạnh: không loang ra ngoài box + 2 px
    ys, xs = np.nonzero(m)
    assert xs.min() >= 98 and xs.max() <= 401 and ys.min() >= 498 and ys.max() <= 527


def test_xu_ly_che_do_loang_khong_can_sam():
    img = np.repeat(_anh_loang(-12)[..., None], 3, 2)
    out, masks = M.xu_ly(img, [_b(1, BOX_E), _b(2, (1000, 100, 1300, 126))], "loang", "P1", {}, None)
    assert out[0]["trang_thai"] == "obb_generated" and out[0]["che_do"] == "loang" and out[0]["loang"]["n_gieo"] == 3
    assert out[1]["trang_thai"] == "fallback_original_box" and "lệch nền" in out[1]["ly_do"]
    assert masks[1].shape == (H, W)

def test_T10_gioi_han_tuong_phan_manh_mask_rong_hon():
    # giới hạn ghi nhận (không đổi ngưỡng — QĐ 144 PROVISIONAL): Gauss σ 1 làm vạch 3 px tương phản ≥ 25 mức xám
    # vượt 1,5 σₙ thêm 2 px mỗi bên → mask 7 px; tương phản 6–12 → 5 px
    assert round(M.obb_robust(M.loang(_anh_loang(-40), BOX_E)[0], BOX_E)["rong_px"]) == 7
    assert round(M.obb_robust(M.loang(_anh_loang(-6), BOX_E)[0], BOX_E)["rong_px"]) == 5

def test_loang_meta_d_max():
    _, meta = M.loang(_anh_loang(-12), BOX_E)
    assert meta["d_max"] >= M.NGUONG["lg_gieo"] * meta["sigma_n"]          # 3 điểm gieo → d_max vượt ngưỡng gieo
    _, meta0 = M.loang(_anh_loang(0), BOX_E)
    assert meta0["n_gieo"] == 0 and meta0["d_max"] < M.NGUONG["lg_gieo"] * meta0["sigma_n"]