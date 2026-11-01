"""ALN-EXP-016 v0.3 §3 (QĐ 68): 5 diem khoa M1 + hinh hoc box M2 + M3 / M4 theo nhom vet + Wilson + tai lap JSON.
Anh tong hop dung tay (soc song biet chu ky) — khong doc du lieu khach. Viet TRUOC do.py (test do truoc)."""
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
DO = ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py"
_spec = importlib.util.spec_from_file_location("exp016_do", DO)
X = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(X)

H, W, Y0, Y1 = 300, 1200, 50, 250          # loi cap hang 50..249 -> rong 200 px
RONG = Y1 - Y0
CFG = {"dai_giua": 0.5, "chia_min": 6, "chia_max": 12, "dinh_noi_toi_thieu": 5.0, "dinh_hai_ti_le": 0.8,
       "boi_uoc_dung_sai": 0.10, "cap_ngan_ti_le": 0.90, "phinh_ti_le": 0.15, "mo_ti_le": 0.5,
       "khong_do_toi_da": 0.30, "khung_toi_thieu": 40, "cv_toi_da": 0.05}


def soc(w, goc_deg, bien=50.0, h=H, wd=W):
    """Soc cosin: chu ky w px theo phuong VUONG GOC soi; soi nghieng goc_deg so voi truc x (y huong xuong)."""
    t = math.radians(goc_deg)
    y, x = np.mgrid[0:h, 0:wd].astype(float)
    p = -x * math.sin(t) + y * math.cos(t)
    return bien * np.cos(2 * math.pi * p / w)


def loi():
    m = np.zeros((H, W), np.uint8)
    m[Y0:Y1] = 1
    return m


def anh(*thanh, nhieu=0.0, seed=0):
    g = 128.0 + sum(thanh) if thanh else np.full((H, W), 128.0)
    if nhieu:
        g = g + np.random.default_rng(seed).normal(0, nhieu, (H, W))
    return np.clip(g, 0, 255).astype(np.uint8)


def do_khung(g):
    return X.do_soi(g, loi(), RONG, CFG)


# ---- Diem khoa (1): chon dinh chi trong [chu_ky_min, chu_ky_max] ----
def test_khoa1_khoang_chu_ky_tu_rong_cap():
    assert X.khoang_chu_ky(RONG, CFG) == pytest.approx((RONG / 12, RONG / 6))


def test_khoa1_do_dung_chu_ky_trong_khoang():
    r = do_khung(anh(soc(25, 10)))
    assert r["ly_do"] == ""
    assert r["w_px"] == pytest.approx(25, rel=0.03)
    assert r["goc_deg"] == pytest.approx(10, abs=2)


def test_khoa1_dinh_manh_hon_ngoai_khoang_bi_bo_qua():
    r = do_khung(anh(soc(25, 10, 30), soc(80, 10, 80)))   # 80 px > rong/6 = 33,3
    assert r["ly_do"] == ""
    assert r["w_px"] == pytest.approx(25, rel=0.03)


# ---- Diem khoa (2): 5 ma khung khong do duoc ----
def test_khoa2_khong_dinh_khi_chi_nhieu():
    assert do_khung(anh(nhieu=20, seed=1))["ly_do"] == "khong_dinh"


def test_khoa2_khong_dinh_khi_soc_ngoai_khoang():
    assert do_khung(anh(soc(80, 10), nhieu=5, seed=2))["ly_do"] == "khong_dinh"


def test_khoa2_hai_dinh_khi_hai_ho_soc_ngang_nhau():
    r = do_khung(anh(soc(20, 10, 40), soc(30, -25, 40)))   # 30 / 20 = 1,5: khong boi / uoc
    assert r["ly_do"] == "hai_dinh"
    assert r["w_px"] is None


def test_khoa2_hoa_am_khong_tinh_hai_dinh():
    cfg = dict(CFG, chia_min=4, chia_max=14)                 # khoang ~14,3..50: chua ca 40 va 20
    r = X.do_soi(anh(soc(40, 10, 50), soc(20, 10, 45)), loi(), RONG, cfg)
    assert r["ly_do"] == ""
    assert r["w_px"] == pytest.approx(40, rel=0.03)


@pytest.mark.parametrize("ctx, ma", [
    ({"cot_co_cap": 0.85 * W, "rong_tv": 200, "rong_video": 200, "lap": 100, "lap_video": 100}, "cap_ngan"),
    ({"cot_co_cap": W, "rong_tv": 240, "rong_video": 200, "lap": 100, "lap_video": 100}, "phinh"),
    ({"cot_co_cap": W, "rong_tv": 200, "rong_video": 200, "lap": 40, "lap_video": 100}, "mo"),
    ({"cot_co_cap": W, "rong_tv": 200, "rong_video": 200, "lap": 60, "lap_video": 100}, ""),
    ({"cot_co_cap": 0.85 * W, "rong_tv": 240, "rong_video": 200, "lap": 40, "lap_video": 100}, "cap_ngan"),  # thu tu co dinh
])
def test_khoa2_ma_ly_do_truoc_pho(ctx, ma):
    assert X.ly_do_khung(W=W, cfg=CFG, **ctx) == ma


def test_khoa2_du_5_ma():
    assert X.MA_KHONG_DO == ("cap_ngan", "phinh", "mo", "khong_dinh", "hai_dinh")


# ---- Diem khoa (3): khong ep so; > 30 % khung hong / cap -> M1 KHONG DAT ----
def _kq(n_do, n_hong, w=30.0, lech=0.0, rong=300.0):
    rs = [{"w_px": w * (1 + (lech if i % 2 else -lech)), "rong_tv": rong, "ly_do": ""} for i in range(n_do)]
    for r in rs:
        r["ti_le"] = r["w_px"] / r["rong_tv"]
    return rs + [{"w_px": None, "ti_le": None, "rong_tv": rong, "ly_do": "mo"} for _ in range(n_hong)]


def test_khoa3_khung_hong_khong_lay_so():
    m = X.m1_cap(_kq(50, 10), CFG)
    assert m["n_do"] == 50 and m["n_khong_do"] == 10
    assert m["w_tv"] == pytest.approx(30.0)
    assert m["ti_le_tv"] == pytest.approx(0.1)
    assert m["dat"] is True


def test_v04_m1_theo_ti_le_soi_cap_khong_theo_px():
    # cung soi, khung phong to 1,2 lan: px lech 10 % quanh trung binh nhung ti le soi / cap khong doi -> CV ti le = 0
    rs = [{"w_px": 30.0 * k, "rong_tv": 300.0 * k, "ly_do": ""} for k in [1.0, 1.2] * 25]
    for r in rs:
        r["ti_le"] = r["w_px"] / r["rong_tv"]
    m = X.m1_cap(rs, CFG)
    assert m["cv"] == pytest.approx(0.0, abs=1e-12) and m["cv_px"] > 0.05
    assert m["dat"] is True


def test_khoa3_qua_30_phan_tram_hong_la_khong_dat():
    m = X.m1_cap(_kq(60, 31), CFG)                           # 31 / 91 = 34 %
    assert m["dat"] is False and "khong_do_qua_nguong" in m["ly_do"]


def test_khoa3_it_hon_40_khung_do_duoc_la_khong_dat():
    m = X.m1_cap(_kq(39, 0), CFG)
    assert m["dat"] is False and "it_khung" in m["ly_do"]


def test_khoa3_cv_vuot_5_phan_tram_la_khong_dat():
    m = X.m1_cap(_kq(50, 0, lech=0.08), CFG)
    assert m["cv"] == pytest.approx(0.08, rel=0.05)
    assert m["dat"] is False and "cv" in m["ly_do"]


def test_khoa3_khong_co_khung_do_duoc():
    m = X.m1_cap(_kq(0, 5), CFG)
    assert m["w_tv"] is None and m["dat"] is False


# ---- Diem khoa (4): khung M1 + 3 khung kiem tay / cap theo seed, ghi config truoc chay ----
def test_khoa4_chon_khung_m1_tat_dinh_theo_seed():
    ds = {1: [f"C01_A01_frame_{i:06d}" for i in range(0, 600, 3)], 2: [f"C02_A01_frame_{i:06d}" for i in range(0, 300, 3)]}
    a, b = X.chon_khung_m1(ds, 50, 20261101), X.chon_khung_m1(dict(reversed(list(ds.items()))), 50, 20261101)
    assert a == b
    assert len(a[1]) == 50 and len(a[2]) == 50 and len(set(a[1])) == 50
    assert X.chon_khung_m1(ds, 50, 1) != a


def test_khoa4_config_lech_danh_sach_seed_thi_dung():
    ds = {1: [f"C01_A01_frame_{i:06d}" for i in range(0, 600, 3)]}
    ok = X.chon_khung_m1(ds, 10, 20261101)
    X.kiem_danh_sach(ok, ds, 10, 20261101)
    sai = {1: list(reversed(ok[1]))}
    with pytest.raises(X.KhoaError):
        X.kiem_danh_sach(sai, ds, 10, 20261101)


def test_khoa4_q2_lay_3_khung_do_duoc_dau_tien_theo_thu_tu():
    thu_tu = ["a", "b", "c", "d", "e"]
    kq = {"a": "", "b": "mo", "c": "", "d": "", "e": ""}
    assert X.chon_q2(thu_tu, kq, 3) == ["a", "c", "d"]
    assert X.chon_q2(thu_tu[:2], kq, 3) == ["a"]


def test_v04_q2_vuong_vet_lay_khung_ke():
    thu_tu = ["a", "b", "c", "d", "e"]
    kq = {"a": "", "b": "mo", "c": "", "d": "", "e": ""}
    assert X.chon_q2(thu_tu, kq, 3, khong_doc={"c"}) == ["a", "d", "e"]


def test_v04_q2_mau_doc_mu_khong_co_so_may():
    tho = {i: {"ly_do": "", "w_px": 36.0, "goc_deg": 12.0} for i in "abcdefgh"}
    tho["b"]["ly_do"] = "mo"
    mau = X.lap_mau_q2({1: list("abcdefgh")}, tho, so_khung=3, du_phong=2)
    assert [r["image_id"] for r in mau] == list("acdef")
    assert all("w_may" not in r and "w_px" not in r for r in mau)
    assert all(r["y_ranh"] is None and r["goc_deg"] == 12.0 for r in mau)
    assert [r["thu_tu"] for r in mau] == [0, 1, 2, 3, 4]


def test_v04_q2_tong_bo_khung_khong_doc_duoc():
    cfg = {"q2_lech_toi_da": 0.10, "so_khung_moi_cap": 3}
    ok = [400, 436, 472]                                    # 36 px doc, goc 0
    mau = [{"image_id": "a", "cap": 1, "thu_tu": 0, "goc_deg": 0.0, "y_ranh": ok},
           {"image_id": "b", "cap": 1, "thu_tu": 1, "goc_deg": 0.0, "y_ranh": "khong_doc_duoc"},
           {"image_id": "c", "cap": 1, "thu_tu": 2, "goc_deg": 0.0, "y_ranh": ok},
           {"image_id": "d", "cap": 1, "thu_tu": 3, "goc_deg": 0.0, "y_ranh": ok},
           {"image_id": "e", "cap": 1, "thu_tu": 4, "goc_deg": 0.0, "y_ranh": [400, 450, 500]}]
    r = X.q2_tong(mau, {k: 36.0 for k in "abcde"}, cfg)
    assert r["theo_cap"][1]["khung"] == ["a", "c", "d"] and r["theo_cap"][1]["bo_qua_khong_doc"] == 1
    assert r["q2"] is True
    mau[2]["y_ranh"] = mau[3]["y_ranh"] = "khong_doc_duoc"
    r = X.q2_tong(mau, {k: 36.0 for k in "abcde"}, cfg)
    assert r["q2"] is False                                 # doc duoc a, e; e lech 28 %
    mau[3]["y_ranh"] = ok
    r = X.q2_tong(mau, {k: 36.0 for k in "abcde"}, cfg)
    assert r["theo_cap"][1]["khung"] == ["a", "d", "e"] and r["q2"] is False   # khung ke (e) lech -> Q2 truot, khong bo khung lech
    mau[3]["y_ranh"] = mau[4]["y_ranh"] = "khong_doc_duoc"
    r = X.q2_tong(mau, {k: 36.0 for k in "abcde"}, cfg)
    assert r["q2"] is False and r["theo_cap"][1]["ly_do"] == "thieu_khung_doc_duoc"
    mau[0]["y_ranh"] = None
    with pytest.raises(ValueError):
        X.q2_tong(mau, {k: 36.0 for k in "abcde"}, cfg)  # chua doc het -> khong tinh


def test_v04_m1_khung_sach_la_exploratory_khong_vao_q1():
    rs = _kq(50, 0) + _kq(50, 0, w=40.0)
    for i, r in enumerate(rs):
        r["image_id"] = f"k{i}"
    sach = {f"k{i}" for i in range(50)}
    m = X.m1_sach(rs, sach, CFG)
    assert m["trang_thai"] == "EXPLORATORY" and m["n_do"] == 50
    assert m["ti_le_tv"] == pytest.approx(0.1)


def test_khoa4_q2_doc_thuoc():
    # v0.4: doc hang cac ranh tren duong doc qua dai giua -> w_tay = khoang cach TB x cos(goc soi); lech <= 10 %
    r = X.q2_mot_khung(w_may=36.0, y_ranh=[492, 450, 528, 567, 603], goc_deg=15.0, cfg={"q2_lech_toi_da": 0.10})
    assert r["w_tay"] == pytest.approx((603 - 450) / 4 * math.cos(math.radians(15)))
    assert r["dat"] is True
    assert X.q2_mot_khung(36.0, [400, 450, 500], 0.0, {"q2_lech_toi_da": 0.10})["dat"] is False
    with pytest.raises(ValueError):
        X.q2_mot_khung(36.0, [400], 0.0, {"q2_lech_toi_da": 0.10})


# ---- Diem khoa (5): M1 truot -> M2, M4 khong dung; chi M3 ----
def test_khoa5_ket_luan():
    assert X.ket_luan(q1=True, q2=True, q3=True, q4=True, q5=True) == "DAT"
    assert X.ket_luan(q1=False, q2=True, q3=True, q4=True, q5=True) == "KHONG_DAT"
    assert X.ket_luan(q1=True, q2=False, q3=True, q4=True, q5=True) == "KHONG_DAT"
    assert X.ket_luan(q1=True, q2=True, q3=True, q4=True, q5=False) == "INCONCLUSIVE"
    assert X.ket_luan(q1=True, q2=None, q3=True, q4=True, q5=True) == "CHO_Q2"
    assert X.dung_duoc(m1_dat=False) == {"M2": False, "M3": True, "M4": False}
    assert X.dung_duoc(m1_dat=True) == {"M2": True, "M3": True, "M4": True}


# ---- M2: dai doc cap / cao ngang cap ----
@pytest.mark.parametrize("box, rot, goc_cap, ky_vong", [
    ((10, 10, 100, 20), 0.0, 0.0, (100, 20)),
    ((10, 10, 100, 20), 0.0, 90.0, (20, 100)),
    ((10, 10, 100, 20), 30.0, 30.0, (100, 20)),
    ((10, 10, 100, 100), 45.0, 0.0, (100 * math.sqrt(2), 100 * math.sqrt(2))),
])
def test_m2_canh_box_theo_truc_cap(box, rot, goc_cap, ky_vong):
    assert X.canh_box(*box, rot, goc_cap) == pytest.approx(ky_vong, rel=1e-6)


def test_m2_goc_truc_cap_tu_mask():
    m = np.zeros((400, 800), np.uint8)
    for x in range(800):
        y = int(round(100 + x * math.tan(math.radians(5))))
        m[y:y + 100, x] = 1
    assert X.goc_truc_cap(m) == pytest.approx(5, abs=0.3)


def _box(g, lop, muc, dai, cao, khung="f1", cap=1, rong=100.0):
    return {"nhom": g, "lop": lop, "muc": muc, "dai_px": dai, "cao_px": cao, "khung": khung, "cap": cap, "rong_px": rong}


def test_m2_trung_vi_theo_nhom_khong_theo_box():
    boxes = [_box("C1:a", "deposit", "light", d, 10, f"f{i}") for i, d in enumerate((10, 20, 300))] + \
            [_box("C1:b", "deposit", "light", 40, 10)]
    nh = X.bang_nhom(boxes, {1: 0.1})                     # soi = 0,1 x rong 100 = 10 px
    assert len(nh) == 2
    a = next(r for r in nh if r["nhom"] == "C1:a")
    assert a["dai"] == pytest.approx(2.0) and a["n_box"] == 3


def test_v04_m2_soi_px_theo_rong_cap_cua_khung_box():
    boxes = [_box("C1:a", "deposit", "light", 24, 12, "f1", rong=120.0), _box("C1:a", "deposit", "light", 20, 10, "f2", rong=100.0)]
    a = X.bang_nhom(boxes, {1: 0.1})[0]
    assert a["dai"] == pytest.approx(2.0) and a["cao"] == pytest.approx(1.0)


def test_m2_cap_khong_dat_m1_bi_bo():
    assert X.bang_nhom([_box("C2:a", "deposit", "light", 20, 10, cap=2)], {1: 0.1, 2: None}) == []


def test_m2_o_duoi_10_nhom_la_chua_du_bang_chung():
    nh = [{"nhom": f"C1:{i}", "lop": "deposit", "muc": "light", "dai": 1.0, "cao": 1.0, "n_box": 1} for i in range(9)]
    o = X.o_lop_muc(nh, toi_thieu=10)
    assert o[("deposit", "light")]["trang_thai"] == "INSUFFICIENT_EVIDENCE"
    o = X.o_lop_muc(nh + [dict(nh[0], nhom="C1:x")], toi_thieu=10)
    assert o[("deposit", "light")]["trang_thai"] == "PRE_REGISTERED"
    assert o[("deposit", "light")]["n_nhom"] == 10


# ---- M3: cap lop theo nhom vet ----
def test_m3_ma_tran_cap_dem_nhom():
    nh = [{"nhom": "g1", "lop": "spaced strand"}, {"nhom": "g1", "lop": "broken strand"},
          {"nhom": "g2", "lop": "spaced strand"}, {"nhom": "g3", "lop": "broken strand"}, {"nhom": "g3", "lop": "spaced strand"}]
    mt = X.ma_tran_cap(nh)
    assert mt[("broken strand", "spaced strand")] == 2
    assert mt[("spaced strand", "spaced strand")] == 3
    assert len(X.CAP_21) == 21


# ---- M4: phia nguong S1 ----
def test_m4_phia_nguong():
    assert X.phia_s1("bent strand", dai=0.5, cao=0.8) == "nho_hon"        # max(0,5; 0,8) < 1
    assert X.phia_s1("deposit", dai=1.5, cao=0.4) == "lon_hon"
    assert X.phia_s1("long scratch", dai=5.0, cao=0.5) == "lon_hon"       # min(5; 0,5) > 1/3
    assert X.phia_s1("long scratch", dai=5.0, cao=0.2) == "nho_hon"
    assert X.phia_s1("spaced strand", dai=1, cao=1) is None              # nguong dinh tinh -> NOT_TESTED
    assert X.khop_muc("light", "nho_hon") and X.khop_muc("important", "lon_hon")
    assert not X.khop_muc("light", "lon_hon")


def test_wilson_95():
    lo, hi = X.wilson(5, 10)
    assert (lo, hi) == pytest.approx((0.2366, 0.7634), abs=1e-4)
    assert X.wilson(0, 0) == (None, None)


# ---- QĐ 67: dau khoa (sha do.py + config) ghi vao ket qua ----
def test_dau_khoa_sha_do_va_config(tmp_path):
    c = tmp_path / "config.yaml"
    c.write_bytes(b"seed: 1\n")
    k = X.dau_khoa(c)
    assert k["config_sha256"] == __import__("hashlib").sha256(b"seed: 1\n").hexdigest()
    assert k["do_py_sha256"] == __import__("hashlib").sha256(DO.read_bytes()).hexdigest()
    c.write_bytes(b"seed: 2\n")
    assert X.dau_khoa(c)["config_sha256"] != k["config_sha256"]


# ---- Q5: JSON tai lap tung byte ----
def test_q5_json_tat_dinh(tmp_path):
    d = {"b": 1.0000000001, "a": [0.1 + 0.2, {"z": 2, "y": None}], ("x"): float("nan")}
    p1, p2 = tmp_path / "1.json", tmp_path / "2.json"
    X.ghi_json(p1, d)
    X.ghi_json(p2, dict(reversed(list(d.items()))))
    assert p1.read_bytes() == p2.read_bytes()
    assert json.loads(p1.read_text(encoding="utf-8"))["x"] is None
