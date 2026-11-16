"""ALN-EXP-139 v0.3 §3b — canary K1–K8 (đỏ trước, chạy ở Bước 0 trước mọi số thật) + kiểm thuật toán skeleton."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autoline import bam_pixel as B  # noqa: E402

NE = B.NOT_EVALUABLE


def _duong(h=60, w=200, y=30, day=1, x0=20, x1=180):
    m = np.zeros((h, w), bool)
    m[y:y + day, x0:x1] = True
    return m


def test_skeleton_zhang_suen_thanh_mong_1px():
    m = _duong(day=7)
    sk = B.skeleton(m)
    assert sk.any()
    cols = sk[:, 40:160].sum(axis=0)
    assert (cols == 1).all()                          # moi cot 1 pixel = 1 px day, khong dut


def test_K1_hai_duong_1px_lech_1px_tau_2():
    ref, may = _duong(y=30), _duong(y=31)
    r = B.skeleton_metrics(may, ref, soi_px=20)       # tau = max(2, 2) = 2
    assert r["tau_px"] == 2 and r["skeleton_recall"] == 1.0 and r["skeleton_precision"] == 1.0


def test_K2_may_rong():
    ref = _duong(day=5)
    q = B.chat_luong("ABRASION", np.zeros_like(ref), ref, soi_px=50)
    assert q["q2"] == NE and q["ly_do"] == "NO_VALID_MASK"
    r = B.skeleton_metrics(np.zeros_like(ref), ref, soi_px=50)
    assert r["skeleton_recall"] == 0.0 and r["skeleton_precision"] == NE


def test_K3_hai_fragment_bat_mot():
    f1, f2 = _duong(x0=10, x1=80), _duong(x0=120, x1=190)
    may = _duong(x0=10, x1=80)
    r = B.fragment_recall(may, [f1, f2], soi_px=50)
    assert r["fragment_recall"] == 0.5 and r["n_fragment"] == 2


def test_K4_mask_may_noi_hai_instance():
    i1, i2 = _duong(x0=10, x1=80), _duong(x0=120, x1=190)
    may = _duong(x0=10, x1=190, day=3, y=29)
    assert B.false_connection_rate(may, [i1, i2]) == 1.0
    assert B.false_connection_rate(i1 | i2, [i1, i2]) == 0.0


def test_K5_nhieu_nho_bi_loc_va_bao_reference_khong_doi():
    ref = _duong(day=3)
    may = ref.copy()
    may[5, 5] = True                                  # nhieu 1 px, (0,1 x 50)^2 = 25 px2 > 1
    ref_truoc = ref.copy()
    r = B.skeleton_metrics(may, ref, soi_px=50)
    assert r["dien_tich_may_bi_loc_px"] == 1 and (ref == ref_truoc).all()


def test_K6_vet_3px_tren_soi_50px_ultra_thin():
    ref = _duong(day=3)
    w = B.be_rong_vet(ref, soi_px=50)
    assert w["ultra_thin_px"] is True and w["width_strand_ratio"] == pytest.approx(w["width_px"] / 50)
    assert w["nhom_be_rong"] == "<0,1 soi"


def test_K7_bent_q2_not_evaluable():
    ref = _duong(day=5)
    assert B.chat_luong("BENT_STRAND", ref, ref, soi_px=50)["q2"] == NE
    assert B.chat_luong("SPACED_STRAND", ref, ref, soi_px=50)["q2"] == NE


def test_K8_do_nhay_tau_du_4_muc():
    ref, may = _duong(y=30), _duong(y=33)
    r = B.do_nhay_tau(may, ref, soi_px=50)
    assert set(r) == {"2px", "0.05soi", "0.1soi", "0.2soi"}
    assert r["2px"]["recall"] == 0.0 and r["0.1soi"]["recall"] == 1.0   # lech 3 px: ngoai 2 px, trong 5 px


def test_reference_rong_bi_loai():
    with pytest.raises(ValueError):
        B.iou(_duong(), np.zeros((60, 200), bool))


def test_iou_va_boundary_trung_khit():
    m = _duong(day=9)
    assert B.iou(m, m) == 1.0 and B.boundary_f_tau(m, m, 2.0) == 1.0


def test_tia_nhanh_bo_nhanh_ngan_giu_truc():
    sk = np.zeros((40, 120), bool)
    sk[20, 10:110] = True                             # truc dai
    sk[17:20, 60] = True                              # nhanh 3 px
    t = B.tia_nhanh(sk, nguong_px=5)
    assert not t[17:20, 60].any() and t[20, 10:110].all()



# ---- Andy Tin #1986: IoU dung sai mép ±20 % bề rộng vết
def _o(h=80, w=80):
    return np.zeros((h, w), bool)


def test_dung_sai_trung_khit_bang_1():
    r = _o(); r[20:40, 20:60] = True
    assert B.iou_dung_sai(r, r)["iou_dung_sai"] == 1.0


def test_dung_sai_le_nho_khong_phat():
    r = _o(); r[20:40, 20:60] = True                      # rộng 20 px → d ≈ 4 px
    m = _o(); m[22:42, 21:61] = True                      # lệch 2 px / 1 px
    x = B.iou_dung_sai(m, r)
    assert x["iou_dung_sai"] == 1.0 and B.iou(m, r) < 0.85


def test_dung_sai_lech_xa_bi_phat():
    r = _o(); r[20:40, 20:60] = True
    m = _o(); m[20:40, 40:78] = True                      # nửa phải + tràn xa 18 px
    x = B.iou_dung_sai(m, r)
    assert 0 < x["iou_dung_sai"] < 1 and x["px_thua_ro"] > 0 and x["px_thieu_ro"] > 0


def test_dung_sai_may_rong():
    r = _o(); r[20:40, 20:60] = True
    assert B.iou_dung_sai(_o(), r)["iou_dung_sai"] == B.NOT_EVALUABLE


def test_dung_sai_toi_thieu_1px_vet_manh():
    r = _o(); r[40:43, 10:70] = True                      # vạch 3 px → 0,2 × 3 < 1 → d = 1
    assert B.iou_dung_sai(r, r)["dung_sai_px"] == 1.0


def test_dung_sai_cham_nho_bi_diem_thap():
    r = _o(); r[20:40, 20:60] = True
    m = _o(); m[29:31, 39:41] = True                      # chấm 4 px giữa vết
    assert B.iou_dung_sai(m, r)["iou_dung_sai"] < 0.05



# ---- Andy Tin #1993 / #1999: thước box 3 câu
def test_box_3_cau_dat():
    r = _o(); r[20:40, 20:60] = True
    m = _o(); m[19:42, 18:61] = True                      # phủ hết, to hơn chút
    x = B.box_3_cau(m, r)
    assert x["cham_vet"] and x["box_phu"] == 1.0 and x["box_to"] < 2 and x["dat_box"]


def test_box_3_cau_phu_thieu():
    r = _o(); r[20:40, 20:60] = True
    m = _o(); m[20:40, 20:40] = True                      # chỉ nửa vết
    x = B.box_3_cau(m, r)
    assert x["box_phu"] == 0.5 and not x["dat_box"]


def test_box_3_cau_phinh():
    r = _o(); r[30:34, 30:40] = True
    m = _o(); m[10:70, 10:70] = True                      # phủ hết nhưng phình 90 lần
    x = B.box_3_cau(m, r)
    assert x["box_phu"] == 1.0 and x["box_to"] > 2 and not x["dat_box"]


def test_box_3_cau_khong_cham_va_rong():
    r = _o(); r[20:30, 20:30] = True
    m = _o(); m[50:60, 50:60] = True
    assert not B.box_3_cau(m, r)["cham_vet"]
    assert B.box_3_cau(_o(), r)["dat_box"] is False
