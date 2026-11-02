"""ALN-EXP-017 N1 (README §2, QĐ 78–79): phần tính không gọi API — viết TRƯỚC n1.py.
Chọn đơn vị tái lập · ảnh 2 khung (F12) · khoá không lộ · M1 đa số 3 lượt · macro top-1 (`uncertain` = sai) · bootstrap ghép cặp theo cụm ·
bảng quyết định F07 · chặn chi phí khi chưa có đơn giá / trần."""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("n1", ROOT / "experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/n1.py")
N = importlib.util.module_from_spec(_s)
_s.loader.exec_module(N)

CFG_CHON = {"seed": 7, "canh_min_px": 8, "mep_px": 2}


def _b(nhom, lop, khung, bbox, W=100, H=100):
    return {"nhom": nhom, "lop": lop, "khung": khung, "bbox": bbox, "W": W, "H": H, "cap": 1, "muc": "light", "rot": 0.0}


# ---- §2.1 chọn đơn vị ----
def test_chon_don_vi_moi_nhom_lop_1_box_tai_lap():
    bs = [_b("C1:a", "deposit", "k1", [10, 10, 20, 20]), _b("C1:a", "deposit", "k2", [30, 30, 20, 20]),
          _b("C1:a", "crushed", "k1", [60, 60, 10, 10]), _b("C1:b", "deposit", "k3", [40, 40, 10, 10])]
    a, b = N.chon_don_vi(bs, CFG_CHON), N.chon_don_vi(list(reversed(bs)), CFG_CHON)
    assert [(u["nhom"], u["lop"]) for u in a] == [("C1:a", "crushed"), ("C1:a", "deposit"), ("C1:b", "deposit")]
    assert a == b                                                         # không phụ thuộc thứ tự đầu vào


def test_chon_don_vi_uu_tien_khong_cham_lop_khac_khong_sat_mep():
    bs = [_b("C1:a", "deposit", "k1", [10, 10, 20, 20]),                 # chạm crushed cùng khung
          _b("C1:a", "deposit", "k2", [0, 40, 20, 20]),                  # sát mép trái
          _b("C1:a", "deposit", "k3", [40, 40, 20, 20]),                 # sạch → phải chọn
          _b("C1:z", "crushed", "k1", [15, 15, 10, 10])]
    u = [x for x in N.chon_don_vi(bs, CFG_CHON) if x["lop"] == "deposit"][0]
    assert u["khung"] == "k3" and u["da_nhan"] == [] and u["edge_cut"] is False


def test_chon_don_vi_het_cach_thi_ghi_co():
    bs = [_b("C1:a", "deposit", "k1", [0, 10, 20, 20]), _b("C1:z", "crushed", "k1", [5, 15, 10, 10])]
    u = [x for x in N.chon_don_vi(bs, CFG_CHON) if x["lop"] == "deposit"][0]
    assert u["da_nhan"] == ["crushed"] and u["edge_cut"] is True


def test_chon_don_vi_bo_box_nho():
    bs = [_b("C1:a", "deposit", "k1", [10, 10, 7, 30])]
    assert N.chon_don_vi(bs, CFG_CHON) == []


# ---- F12: 2 ảnh, khung ngoài box ----
CFG_ANH = {"thu_nho_canh_dai_px": 50, "khung_le_px": 4, "khung_day_px": 3, "khung_mau_bgr": [0, 255, 255],
           "crop_le_ti_le": 0.5, "crop_le_min_px": 32, "crop_canh_dai_px": 64, "jpeg_q": 90}


def test_hai_anh_khung_khong_che_box_va_kich_thuoc():
    im = np.full((200, 300, 3), 77, np.uint8)
    bbox = [100, 80, 40, 20]
    thu, crop, meta = N.hai_anh(im, bbox, CFG_ANH)
    assert max(thu.shape[:2]) == 50 and max(crop.shape[:2]) == 64
    goc = N.ve_khung(im, bbox, CFG_ANH)
    x, y, w, h = bbox
    assert (goc[y:y + h, x:x + w] == 77).all()                            # pixel trong box không bị khung che
    assert (goc[y - 4 - 1, x + 5] != 77).any()                            # khung ở ngoài box
    assert meta["crop_xyxy"] == [68, 48, 172, 132]                        # lề = max(0,5 × 40, 32) = 32, cắt trong ảnh
    assert meta["goc_wh"] == [300, 200]


# ---- khoá API: đọc được, không lộ ----
def test_doc_khoa_khong_tra_ve_chuoi_lo():
    v = N.doc_khoa("# c\nAPI Key = sk-proj-abc_123\nOTHER=1\n", "API Key")
    assert v == "sk-proj-abc_123"
    with pytest.raises(SystemExit) as e:
        N.doc_khoa("OTHER=sk-proj-zzz\n", "API Key")
    assert "sk-proj" not in str(e.value) and "OTHER" in str(e.value)    # chỉ in tên biến, không in giá trị


# ---- M1 3 lượt + đa số (QĐ 78) ----
@pytest.mark.parametrize("ls,kq", [(["deposit", "deposit", "crushed"], ("suggested", "deposit")),
                                   (["deposit", "crushed", "bent strand"], ("uncertain", None)),
                                   (["uncertain", "uncertain", "deposit"], ("uncertain", None)),
                                   (["deposit", "deposit", None], ("suggested", "deposit"))])   # None = lượt error
def test_m1_da_so(ls, kq):
    r = N.m1_da_so(ls)
    assert (r["status"], r["suggested_class"]) == kq
    if ls == ["deposit", "crushed", "bent strand"]:
        assert (r["uncertainty_type"], r["uncertainty_reason"]) == ("may", "phieu_lech")


def test_m1_da_so_qua_nhieu_loi():
    assert N.m1_da_so([None, None, "deposit"])["status"] == "error"


# ---- §2.3 macro top-1, uncertain = sai ----
def test_macro_tinh_tay():
    kq = [("A", "A"), ("A", None), ("B", "B"), ("B", "B"), ("B", "A"), ("C", None)]   # (lớp chuyên gia, lớp gợi ý / None)
    # A: 1/2 · B: 2/3 · C: 0/1 → macro = (0,5 + 0,6667 + 0) / 3
    assert N.macro(kq) == pytest.approx((0.5 + 2 / 3 + 0) / 3)
    assert N.do_phu([g for _, g in kq]) == pytest.approx(4 / 6)


def test_bootstrap_ghep_cap_cung_cum_va_tai_lap():
    don = []
    for i in range(30):
        lop = "ABC"[i % 3]
        don.append({"cum": f"c{i // 2}", "lop": lop, "m1": lop if i % 4 else None, "m2": lop})
    a = N.delta_ktc(don, n=500, seed=3)
    b = N.delta_ktc(list(reversed(don)), n=500, seed=3)
    assert a["delta"] == pytest.approx(N.macro([(d["lop"], d["m2"]) for d in don]) - N.macro([(d["lop"], d["m1"]) for d in don]))
    assert (a["low"], a["high"]) == (b["low"], b["high"])
    assert a["low"] <= a["delta"] <= a["high"] and a["n_cum"] == 15


def test_bootstrap_hai_nhanh_giong_nhau_delta_0():
    don = [{"cum": f"c{i}", "lop": "AB"[i % 2], "m1": "A", "m2": "A"} for i in range(20)]
    r = N.delta_ktc(don, n=200, seed=1)
    assert r["delta"] == 0 and r["low"] == 0 and r["high"] == 0


# ---- bảng quyết định F07 (QĐ 78: δ 0,10 · c_min 0,60) ----
@pytest.mark.parametrize("low,high,d,phu,kq", [
    (0.02, 0.30, 0.15, 0.70, "PASS"),
    (0.02, 0.30, 0.15, 0.50, "M2_HON_PHU_THAP"),
    (0.01, 0.12, 0.06, 0.90, "M2_HON_DUOI_MUC"),
    (-0.05, 0.20, 0.08, 0.90, "INCONCLUSIVE"),
    (-0.20, 0.00, -0.10, 0.90, "FAIL"),
    (-0.20, -0.01, -0.10, 0.90, "FAIL"),
])
def test_ket_luan_F07(low, high, d, phu, kq):
    assert N.ket_luan({"low": low, "high": high, "delta": d}, phu, 0.10, 0.60) == kq


# ---- §2.4 chặn chi phí ----
def test_chinh_thuc_bi_chan_khi_chua_co_don_gia_hoac_tran():
    with pytest.raises(SystemExit):
        N.kiem_chi_phi({"usd_moi_trieu_token_vao": None, "usd_moi_trieu_token_ra": None, "tran_usd": None}, 0, 0, chinh_thuc=True)
    N.kiem_chi_phi({"usd_moi_trieu_token_vao": None, "usd_moi_trieu_token_ra": None, "tran_usd": None}, 0, 0, chinh_thuc=False)
    gia = {"usd_moi_trieu_token_vao": 1.0, "usd_moi_trieu_token_ra": 4.0, "tran_usd": 1.0}
    assert N.kiem_chi_phi(gia, 500_000, 100_000, chinh_thuc=True) == pytest.approx(0.9)
    with pytest.raises(SystemExit):
        N.kiem_chi_phi(gia, 500_000, 200_000, chinh_thuc=True)            # 1,3 USD > trần 1 → dừng


# ---- phần chấm (QĐ 80): gom lượt → kết quả đơn vị ----
def _u(i, lop, fold=0, cum="c0"):
    return {"id": f"u{i}", "lop": lop, "fold": fold, "cum": cum, "nhom": f"C1:{i:03d}_00", "cap": 1, "da_nhan": [], "edge_cut": False}


def _r(uid, nh, l, parsed, err=None):
    r = {"key": f"{uid}|{nh}|{l}", "don_vi": uid, "nhanh": nh, "luot": l, "parsed": parsed, "tok_vao": 10, "tok_ra": 2}
    if err:
        r["error"] = err
    return r


def test_tong_hop_m1_da_so_va_thieu_luot_la_error():
    us = [_u(1, "deposit"), _u(2, "crushed")]
    rs = [_r("u1", "M1", l, {"label": x, "evidence": ""}) for l, x in enumerate(["deposit", "deposit", "crushed"])]
    rs += [_r("u2", "M1", 0, {"label": "crushed", "evidence": ""})]                       # thiếu 2 lượt
    kq = {k["id"]: k for k in N.tong_hop(rs, us, None, luot=3, nhanh=("M1",))}
    assert kq["u1"]["m1"] == "deposit" and kq["u1"]["m1_status"] == "suggested"
    assert kq["u2"]["m1"] is None and kq["u2"]["m1_status"] == "error"


def test_tong_hop_m2_qua_g5():
    from autoline import declare
    td = declare.load_tu_dien()
    a = {k: "no" for k in ("T1_gap", "T2_lower_layer", "T3_cut_end", "T4_off_path", "T5_material_on_top", "T6_fused", "T7_flattened",
                           "T8_groove_along", "T11a_other_mark", "T11b_not_cable_damage")}
    a.update(T9_extent="unclear", T10_span="unclear", T11b_not_cable_damage="yes")
    o = {"attributes": a, "evidence": "", "free_text": ""}
    kq = N.tong_hop([_r("u1", "M2", l, o) for l in range(3)], [_u(1, "deposit")], td, luot=3, nhanh=("M2",))[0]
    assert kq["m2"] is None and kq["m2_status"] == "not_defect" and kq["m2_reason"] == "khong_phai_loi"


def test_m0_theo_phan_train_fold():
    us = [_u(1, "A", 0), _u(2, "A", 1), _u(3, "A", 1), _u(4, "B", 0), _u(5, "B", 0), _u(6, "B", 2)]
    m0 = N.m0_theo_fold(us)
    assert m0 == {0: "A", 1: "B", 2: "A"}                                   # train fold 0 = A A B → A · fold 1 = A B B B → B · fold 2 = A A A B B → A


def test_ma_tran_nham_co_cot_uncertain():
    m = N.ma_tran([("A", "A"), ("A", None), ("B", "A")])
    assert m == {"A": {"A": 1, "uncertain": 1}, "B": {"A": 1}}


def test_chi_phi_tong():
    rs = [_r("u1", "M1", 0, {}), _r("u1", "M2", 0, {}), _r("u2", "M1", 0, {}, err="x")]
    cp = N.chi_phi(rs, {"usd_moi_trieu_token_vao": 2.0, "usd_moi_trieu_token_ra": 10.0}, so_anh=2, so_vet=2)
    assert cp["tok_vao"] == 30 and cp["tok_ra"] == 6 and cp["luot_goi"] == 3
    assert cp["usd"] == pytest.approx(30 / 1e6 * 2 + 6 / 1e6 * 10) and cp["usd_moi_anh"] == pytest.approx(cp["usd"] / 2)


# ---- ghi dồn: không gọi lại lượt đã có ----
def test_khoa_luot_va_bo_qua_da_co(tmp_path):
    p = tmp_path / "goi_ten.jsonl"
    p.write_text('{"key": "u1|M1|0", "parsed": {"label": "deposit"}}\n{"key": "u1|M2|0", "error": "x"}\n', encoding="utf-8")
    assert N.da_co(p) == {"u1|M1|0"}                                       # lượt lỗi được gọi lại
