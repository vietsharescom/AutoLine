"""ALN-EXP-019 README §2.2–§2.5 + QĐ 94 — chấm GPT tìm vùng (autoline.tim_vung). Đáp án tính tay."""
import pytest

from autoline import tim_vung as tv

CFG = {"iou": 0.5, "tam_no_px": 5, "tam_no_ti_le": 0.25, "bat_dinh_dien_tich": 0.5,
       "d6": {"p_san": 0.5, "r_san": 0.2, "bo_luot_toi_da": 0.10}}


# ---------------------------------------------------------------- ghép tâm
def test_tam_trong_no_theo_canh_ngan():
    ref = (100, 100, 20, 200)                 # cạnh ngắn 20 → nới max(5, 5) = 5
    assert tv.tam_trong((90, 150, 10, 10), ref, 5, 0.25)        # tâm (95, 155): 95 ≥ 100 − 5
    assert not tv.tam_trong((80, 150, 10, 10), ref, 5, 0.25)    # tâm (85, 155) ngoài
    ref2 = (100, 100, 100, 400)               # cạnh ngắn 100 → nới 25
    assert tv.tam_trong((70, 90, 10, 10), ref2, 5, 0.25)        # tâm (75, 95): 75 ≥ 75, 95 ≥ 75


def test_ghep_tam_1_1_theo_khoang_cach():
    refs = [("r0", (0, 0, 20, 100)), ("r1", (0, 120, 20, 100))]
    preds = [("p0", (0, 40, 20, 20)), ("p1", (0, 45, 20, 20)), ("p2", (0, 160, 20, 20))]
    cap = tv.ghep_tam(preds, refs, 5, 0.25)
    assert sorted(cap) == [("p0", "r0"), ("p2", "r1")]        # p0 (tâm y 50) gần r0 (tâm 50) hơn p1 (55)


# ---------------------------------------------------------------- chấm một ảnh
def _anh():
    refs = [{"id": "r0", "box": (100, 100, 20, 200), "defect_id": "d0"},
            {"id": "r1", "box": (300, 100, 20, 200), "defect_id": "d1"}]
    bat_dinh = [{"box": (500, 100, 100, 100), "ly_do": "khong_phai_loi"}]
    return refs, bat_dinh


def test_cham_anh_iou_tp_fp_fn_ignore():
    refs, bd = _anh()
    preds = [("p0", (100, 100, 20, 200)),       # TP r0
             ("p1", (100, 110, 20, 40)),        # mảnh vụn trên r0: FP @ IoU (1–1), nhưng chạm vết d0
             ("p2", (510, 110, 50, 50)),        # 100 % trong bat_dinh → ignore
             ("p3", (700, 700, 10, 10))]        # FP
    k = tv.cham_anh(preds, refs, bd, CFG, che_do="a")
    assert (k["iou"]["tp"], k["iou"]["fp"], k["iou"]["fn"], k["iou"]["ignore"]) == (1, 2, 1, 1)
    assert k["vet_tim_thay"] == ["d0"] and k["so_vet"] == 2
    assert k["box_moi_vet"] == {"d0": 2}


def test_cham_anh_bao_trum_bat_dinh_la_fp_co_co():
    refs, bd = _anh()
    preds = [("p0", (480, 80, 160, 160))]       # IoU với vùng 0,39 < 0,5 và chỉ 39 % diện tích trong vùng → FP thường
    k = tv.cham_anh(preds, refs, bd, CFG, che_do="a")
    assert k["iou"]["fp"] == 1 and k["iou"]["ignore"] == 0
    preds = [("p0", (495, 95, 110, 130))]       # IoU 0,70 ≥ 0,5 nhưng 70 % diện tích trong vùng → ignore (≥ 50 %)
    assert tv.cham_anh(preds, refs, bd, CFG, che_do="a")["iou"]["ignore"] == 1
    preds = [("p0", (450, 100, 200, 100))]      # IoU 0,5 nhưng 50 % trong vùng → ignore (biên ≥)
    assert tv.cham_anh(preds, refs, bd, CFG, che_do="a")["iou"]["ignore"] == 1
    preds = [("p0", (400, 100, 300, 100))]      # IoU 0,33, 33 % trong vùng → FP; không cờ bao trùm (IoU < 0,5)
    k = tv.cham_anh(preds, refs, bd, CFG, che_do="a")
    assert k["iou"]["fp"] == 1 and k["bao_trum_bat_dinh"] == 0


def test_cham_anh_bao_trum_iou_cao_dien_tich_thap():
    refs = []
    bd = [{"box": (0, 0, 100, 100), "ly_do": "khong_phai_loi"}]
    preds = [("p0", (0, 0, 100, 199))]          # IoU 100 / 199 = 0,5025 ≥ 0,5 · trong vùng 50,25 % → ignore
    assert tv.cham_anh(preds, refs, bd, CFG, che_do="a")["iou"]["ignore"] == 1
    preds = [("p0", (0, 0, 210, 100))]          # IoU 0,476 · 47,6 % → FP, không cờ
    k = tv.cham_anh(preds, refs, bd, CFG, che_do="a")
    assert k["iou"]["fp"] == 1 and k["bao_trum_bat_dinh"] == 0


def test_cham_anh_do_nhay_b_chi_ngoai_7_lop():
    refs, bd = _anh()
    preds = [("p2", (510, 110, 50, 50))]
    assert tv.cham_anh(preds, refs, bd, CFG, che_do="b")["iou"]["fp"] == 1     # vùng khong_phai_loi không ignore ở (b)
    bd2 = [{"box": (500, 100, 100, 100), "ly_do": "ngoai_7_lop"}]
    assert tv.cham_anh(preds, refs, bd2, CFG, che_do="b")["iou"]["ignore"] == 1


def test_cham_anh_thuoc_tam():
    refs, bd = _anh()
    preds = [("p0", (95, 140, 30, 30))]          # IoU với r0 thấp, tâm (110, 155) trong r0 → TP thước tâm
    k = tv.cham_anh(preds, refs, bd, CFG, che_do="a")
    assert k["iou"]["tp"] == 0 and k["tam"]["tp"] == 1 and k["tam"]["fn"] == 1


def test_phu_gop_va_fp_theo_co():
    """README v1.1 (QĐ 96): GPT vẽ 1 box to trùm 2 vết → thước IoU phạt (0 TP), nhưng `phu` thấy cả 2 vết, `box_gop` = 1."""
    refs, bd = _anh()                                   # r0 x 100–120, r1 x 300–320, y 100–300
    preds = [("p0", (90, 90, 240, 220)),                # trùm cả r0, r1 → IoU thấp với từng vết
             ("p1", (700, 700, 5, 30))]                 # FP nhỏ (cạnh ngắn 5 < 10)
    k = tv.cham_anh(preds, refs, bd, dict(CFG, fp_nho_px=10), che_do="a")
    assert k["iou"]["tp"] == 0 and k["iou"]["fp"] == 2
    assert k["phu"] == ["d0", "d1"] and k["box_gop"] == 1 and k["vet_moi_box_gop"] == [2]
    assert (k["fp_nho"], k["fp_lon"]) == (1, 1)
    assert k["dien_tich_box_gpt"] == [240 * 220, 5 * 30]


def test_cham_anh_box_hong_khong_cham():
    refs, bd = _anh()
    k = tv.cham_anh([("p0", (10, 10, 0, 5))], refs, bd, CFG, che_do="a")
    assert k["box_hong"] == 1 and k["iou"]["fp"] == 0


# ---------------------------------------------------------------- tổng hợp + bootstrap + D6
def test_tong_hop_p_r_f1_fp_anh():
    kq = [{"iou": {"tp": 2, "fp": 1, "fn": 1, "ignore": 0}}, {"iou": {"tp": 0, "fp": 3, "fn": 0, "ignore": 1}}]
    t = tv.tong_hop(kq, "iou")
    assert t["p"] == pytest.approx(2 / 6) and t["r"] == pytest.approx(2 / 3)
    assert t["f1"] == pytest.approx(2 * (1 / 3) * (2 / 3) / (1 / 3 + 2 / 3)) and t["fp_anh"] == pytest.approx(2.0)


def test_bootstrap_theo_cum_tat_dinh():
    kq = [{"cum": "v1", "iou": {"tp": 1, "fp": 0, "fn": 0, "ignore": 0}},
          {"cum": "v2", "iou": {"tp": 0, "fp": 1, "fn": 1, "ignore": 0}}]
    a = tv.bootstrap(kq, "iou", n=500, seed=1)
    b = tv.bootstrap(kq, "iou", n=500, seed=1)
    assert a == b
    assert 0.0 <= a["p"][0] <= a["p"][1] <= 1.0
    assert a["bo_luot"] >= 0


@pytest.mark.parametrize("p, r, rt, ky_vong", [
    ((0.1, 0.4), (0.0, 0.15), (0.0, 0.1), "DUNG"),
    ((0.1, 0.4), (0.0, 0.15), (0.25, 0.6), "INCONCLUSIVE"),          # bất đồng ghép
    ((0.6, 0.9), (0.3, 0.5), (0.3, 0.5), "TIEP"),
    ((0.6, 0.9), (0.1, 0.5), (0.1, 0.5), "TIEP_CANH_BAO"),
    ((0.3, 0.8), (0.1, 0.5), (0.1, 0.5), "INCONCLUSIVE"),
])
def test_d6_bon_trang_thai(p, r, rt, ky_vong):
    assert tv.d6(p, r, rt, bo_luot=0.0, cfg=CFG["d6"])["trang_thai"] == ky_vong


def _e1():
    import importlib.util
    from pathlib import Path
    p = next((Path(__file__).resolve().parents[1] / "experiments").glob("ALN-EXP-019_*/e1.py"))
    sp = importlib.util.spec_from_file_location("e1", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def test_quy_ve_goc_x1_x2():
    e1 = _e1()
    crop = [800, 0, 1140, 1080]                       # dải rộng 340
    assert e1.quy_ve_goc([0, 0, 1000, 1000], crop, 340, 1080, 1) == pytest.approx((800, 0, 340, 1080))
    assert e1.quy_ve_goc([500, 250, 600, 500], crop, 680, 2160, 2) == pytest.approx((970, 270, 34, 270))
    assert e1.quy_ve_goc([600, 0, 500, 10], crop, 340, 1080, 1) is None       # đảo
    assert e1.quy_ve_goc([0, 0, 1001, 10], crop, 340, 1080, 1) is None        # ngoài thang
    assert e1.quy_ve_goc([1, 2, 3], crop, 340, 1080, 1) is None


def test_d6_bo_luot_qua_nhieu_la_inconclusive():
    assert tv.d6((0.6, 0.9), (0.3, 0.5), (0.3, 0.5), bo_luot=0.2, cfg=CFG["d6"])["trang_thai"] == "INCONCLUSIVE"
