"""ALN-FID-000 v0.8 §3.15 (QD 120 / 121) — canary C29–C39 + N11. Du lieu dung tay, ket qua tinh tay (QD 42: khong sua expected
de test xanh). Box xywh, pixel anh goc."""
import numpy as np
import pytest

from autoline import score as S


def P(pid, box, lab="x", f="f1", sc=None):
    return S.Pred(pid, f, lab, tuple(box), sc)


def G(gid, box, lab="x", f="f1"):
    return S.GoldBox(gid, f, lab, tuple(box))


# ---------------------------------------------------------------- C29 N2 ba loai precision
def test_c29_n2_ba_loai_precision():
    golds = [G("g1", (0, 0, 10, 10), "crushed"), G("g2", (100, 0, 10, 10), "long scratch")]
    preds = [P("p1", (0, 0, 10, 10), "crushed"),        # dung vung, dung lop
             P("p2", (100, 0, 10, 10), "crushed"),      # dung vung, sai lop
             P("p3", (300, 0, 10, 10), "deposit")]      # khong cham vet
    r = S.precision_ba_loai(preds, golds, frames={"f1"})
    assert r["box_precision"]["value"] == pytest.approx(2 / 3)
    assert r["box_recall"]["value"] == pytest.approx(1.0)
    assert r["class_precision"]["value"] == pytest.approx(1 / 2)
    assert r["class_recall_on_found"]["value"] == pytest.approx(1 / 2)
    assert r["end_to_end_precision"]["value"] == pytest.approx(1 / 3)
    assert r["end_to_end_recall"]["value"] == pytest.approx(1 / 2)
    assert (r["box_precision"]["num"], r["box_precision"]["den"]) == (2, 3)
    assert r["fid000_version"] == "v0.8"


def test_c29_n2_mau_so_0_khong_chia():
    r = S.precision_ba_loai([], [G("g1", (0, 0, 10, 10))], frames={"f1"})
    assert r["box_precision"]["value"] is None and r["box_precision"]["value_status"] == "UNDEFINED"
    assert r["class_precision"]["value"] is None and r["box_recall"]["value"] == 0.0


# ---------------------------------------------------------------- C30 N3 bon loai box may
def test_c30_n3_xoa_trung_keo_bat_dinh():
    golds = [G("g1", (0, 0, 100, 20)), G("g2", (200, 0, 100, 20))]
    preds = [P("p1", (0, 0, 100, 20)),        # TP g1
             P("p2", (40, 5, 20, 10)),        # tam (50, 10) trong g1 da khop -> fp_trung
             P("p3", (230, 5, 20, 10)),       # tam (240, 10) trong g2 chua khop, IoU 0,1 -> fp_keo
             P("p4", (500, 500, 10, 10)),     # ngoai moi vet -> fp_xoa
             P("p5", (710, 710, 10, 10))]     # tam trong bat_dinh -> khong vao loai FP nao
    r = S.fp_ba_loai(preds, golds, frames={"f1"}, bat_dinh={"f1": [(700, 700, 50, 50)]})
    assert (r["tp"], r["fp_xoa"], r["fp_trung"], r["fp_keo"], r["bat_dinh"]) == (1, 1, 1, 1, 1)
    assert r["duplicate_of"] == {"p2": "g1"}
    assert r["loai"]["p3"] == "fp_keo" and r["loai"]["p4"] == "fp_xoa" and r["loai"]["p5"] == "bat_dinh"
    assert r["n_pred"] == 5
    assert r["p_tam"]["value"] == pytest.approx(1 - 2 / 5)


# ---------------------------------------------------------------- C39 (v0.8) cung tam, 1 khop -> 1 TP + 1 fp_trung
def test_c39_hai_box_cung_tam_mot_khop():
    golds = [G("g1", (0, 0, 100, 20))]
    preds = [P("pa", (0, 0, 100, 20)), P("pb", (25, 5, 50, 10))]      # cung tam (50, 10); pb IoU 0,25
    r = S.fp_ba_loai(preds, golds, frames={"f1"})
    assert (r["tp"], r["fp_trung"], r["fp_keo"], r["fp_xoa"]) == (1, 1, 0, 0)
    assert r["loai"]["pb"] == "fp_trung"
    r2 = S.fp_ba_loai([P("pc", (705, 705, 10, 10))], golds, frames={"f1"}, bat_dinh={"f1": [(700, 700, 50, 50)]})
    assert (r2["fp_xoa"], r2["fp_trung"], r2["fp_keo"], r2["bat_dinh"]) == (0, 0, 0, 1)


# ---------------------------------------------------------------- C31 N4 box tren anh sach: tong + so anh
def test_c31_n4_box_anh_sach():
    golds = [G("g1", (0, 0, 10, 10), f="f1")]
    preds = [P("p1", (0, 0, 10, 10), f="f1"), P("p2", (0, 0, 5, 5), f="f2"), P("p3", (9, 9, 5, 5), f="f2"),
             P("p4", (20, 20, 5, 5), f="f2")]
    r = S.box_anh_sach(preds, golds, frames={"f1", "f2", "f3"})
    assert (r["box_tong"], r["so_anh_sach"]) == (3, 2)


# ---------------------------------------------------------------- C32 N5 chi so goi lop
def test_c32_n5_chi_so_goi_lop():
    y_true = ["a", "a", "a", "b", "b"]
    y_pred = ["a", "a", "b", "b", "uncertain"]
    conf = [0.9, 0.9, 0.9, 0.6, None]
    r = S.class_metrics(y_true, y_pred, classes=["a", "b"], conf=conf, runs=[["a", "a", "a"], ["a", "b", "a"]])
    assert r["coverage"] == pytest.approx(0.8)
    assert r["uncertain_rate"] == pytest.approx(0.2)
    assert r["selective_accuracy"] == pytest.approx(0.75)
    assert r["theo_lop"]["a"]["recall"] == pytest.approx(2 / 3) and r["theo_lop"]["a"]["precision"] == pytest.approx(1.0)
    assert r["theo_lop"]["b"]["recall"] == pytest.approx(0.5) and r["theo_lop"]["b"]["precision"] == pytest.approx(0.5)
    assert r["balanced_accuracy"] == pytest.approx(7 / 12)
    assert r["macro_f1"] == pytest.approx((0.8 + 0.5) / 2)
    assert r["nhat_quan_3_luot"] == pytest.approx(0.5)
    assert r["ece"] == pytest.approx(0.275)
    assert r["confusion"]["a"]["b"] == 1 and r["confusion"]["b"]["uncertain"] == 1


def test_c32_n5_khong_conf_khong_ece():
    r = S.class_metrics(["a"], ["a"], classes=["a"])
    assert r["ece"] is None and r["nhat_quan_3_luot"] is None


# ---------------------------------------------------------------- C33 N9 bo xac minh
def test_c33_n9_bo_xac_minh():
    hang = [(0.9, True, "g1"), (0.8, False, None), (0.7, True, "g2"), (0.3, False, None), (0.2, True, "g2"), (0.1, True, "g3")]
    r = S.verifier_metrics(hang, nguong=0.5)
    assert r["auroc"] == pytest.approx(3 / 8)
    assert r["false_acceptance_rate"] == pytest.approx(1 / 2)
    assert r["false_rejection_rate"] == pytest.approx(2 / 4)
    assert r["ti_le_box_sai_bo_duoc"] == pytest.approx(1 / 2)
    assert r["vet_mat"] == 1                                          # g3: moi box dung deu bi loai; g2 con 0,7


# ---------------------------------------------------------------- C34 N10 leave-one-video-out
def test_c34_n10_lovo():
    gia_tri = {"f1": 1.0, "f2": 0.0, "f3": 0.5}
    r = S.lovo({"f1": "v1", "f2": "v2", "f3": "v3"}, lambda fs: float(np.mean([gia_tri[f] for f in fs])))
    assert r["theo_video_bo"] == pytest.approx({"v1": 0.25, "v2": 0.75, "v3": 0.5})
    assert (r["min"], r["max"]) == pytest.approx((0.25, 0.75))
    assert r["n_video"] == 3 and r["bat_buoc"] is True                # < 20 luot quay -> bat buoc bao


def test_c34_n10_lovo_mot_video_tu_choi():
    with pytest.raises(S.ScoreError):
        S.lovo({"f1": "v1"}, lambda fs: 1.0)


# ---------------------------------------------------------------- C35 / C36 N12 mask
def test_c35_n12_mask_so_may():
    m = np.zeros((10, 10), bool)
    m[2:4, 2:6] = True                    # 8 px trong box
    m[8:10, 8:10] = True                  # 4 px ngoai box, manh roi
    r = S.mask_metrics(m, (2, 2, 4, 4))
    assert r["mask_fill"] == pytest.approx(8 / 16)
    assert r["mask_tran"] == pytest.approx(4 / 12)
    assert r["so_manh"] == 2


def test_c36_n12_mask_iou_boundary():
    a = np.zeros((10, 10), bool)
    a[0:4, 0:4] = True
    b = np.zeros((10, 10), bool)
    b[0:4, 2:6] = True
    assert S.mask_iou(a, a) == pytest.approx(1.0) and S.boundary_iou(a, a) == pytest.approx(1.0)
    assert S.mask_iou(a, b) == pytest.approx(8 / 24)
    c = np.zeros((10, 10), bool)
    c[7:10, 7:10] = True
    assert S.mask_iou(a, c) == 0.0 and S.boundary_iou(a, c) == 0.0
    assert S.mask_iou(np.zeros((3, 3), bool), np.zeros((3, 3), bool)) is None


# ---------------------------------------------------------------- C37 N6 muc tu dong
def test_c37_n6_lop_duoi_30_vet_giu_l1():
    r = S.muc_tu_dong(n_vet=26, ci_low=0.95, coverage=1.0, nguong_l2=0.6, nguong_cov=0.8)
    assert (r["muc"], r["status"], r["threshold_status"]) == ("L1", "INCONCLUSIVE", "PROVISIONAL")


def test_c37_n6_l2_l3():
    assert S.muc_tu_dong(n_vet=40, ci_low=0.7, coverage=0.9, nguong_l2=0.6, nguong_cov=0.8)["muc"] == "L2"
    assert S.muc_tu_dong(n_vet=40, ci_low=0.5, coverage=0.9, nguong_l2=0.6, nguong_cov=0.8)["muc"] == "L1"
    r = S.muc_tu_dong(n_vet=40, ci_low=0.7, coverage=0.9, nguong_l2=0.6, nguong_cov=0.8, n_lo_moi_dat=2, loi_lot=0.01, nguong_loi_lot=0.02)
    assert r["muc"] == "L3"
    assert S.muc_tu_dong(n_vet=40, ci_low=0.7, coverage=0.9, nguong_l2=0.6, nguong_cov=0.8, n_lo_moi_dat=1, loi_lot=0.01,
                         nguong_loi_lot=0.02)["muc"] == "L2"


# ---------------------------------------------------------------- C38 N1 LineVue khong ma vet
def test_c38_n1_linevue_khong_ma_vet_chi_r_box():
    r = S.so_chinh_nhap([P("p1", (0, 0, 10, 10)), P("p2", (50, 50, 10, 10))], [G("g1", (0, 0, 10, 10))], frames={"f1"}, co_ma_vet=False)
    assert r["so_chinh"] == "R / P @ IoU 0.5 (FID-000 §3.5, QD 94)"
    assert r["R_box_05"]["value"] == pytest.approx(1.0) and r["P_05"]["value"] == pytest.approx(0.5)
    assert r["recall_detect_pair"]["status"] == "INCONCLUSIVE"
    assert set(r["chan_doan"]) >= {"R_box_03", "R_tam"}


# ---------------------------------------------------------------- C40 (v0.9, QD 129) box loai bat_dinh ra khoi mau so P @ 0,5
def test_c40_n1_bat_dinh_khoi_mau_so_p():
    golds = [G("g1", (0, 0, 10, 10)), G("g2", (720, 720, 10, 10))]           # g2 nam trong vung bat_dinh
    preds = [P("p1", (0, 0, 10, 10)),          # TP g1
             P("p2", (705, 705, 10, 10)),      # khong khop, tam (710, 710) trong bat_dinh -> ra khoi mau so
             P("p3", (400, 400, 10, 10)),      # fp_xoa -> o lai mau so
             P("p4", (720, 720, 10, 10))]      # TP g2 (tam trong bat_dinh nhung DA khop -> van la TP, o lai mau so)
    bd = {"f1": [(700, 700, 50, 50)]}
    r = S.so_chinh_nhap(preds, golds, frames={"f1"}, co_ma_vet=False, bat_dinh=bd)
    assert (r["P_05"]["num"], r["P_05"]["den"]) == (2, 3) and r["P_05"]["value"] == pytest.approx(2 / 3)
    assert r["chan_doan"]["P_05_moi_box"]["value"] == pytest.approx(2 / 4)
    assert r["n_bat_dinh"] == 1 and r["R_box_05"]["value"] == pytest.approx(1.0)
    assert r["fid000_version"] == "v0.9"
    r0 = S.so_chinh_nhap(preds, golds, frames={"f1"}, co_ma_vet=False)           # khong khai bat_dinh -> mau so = moi box
    assert r0["P_05"]["value"] == pytest.approx(2 / 4) and r0["n_bat_dinh"] == 0


# ---------------------------------------------------------------- N11 chi phi
def test_n11_chi_phi():
    r = S.chi_phi(usd=0.6, gpu_giay=30, so_anh=30)
    assert (r["usd_anh"], r["gpu_giay_anh"]) == pytest.approx((0.02, 1.0))
