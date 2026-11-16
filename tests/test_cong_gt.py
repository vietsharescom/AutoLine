"""ALN-FID-000 v1.0 §3.16 (QĐ 354 / 359) — canary C41–C63 (đỏ trước). C59 / C60 (skeleton, nối nhầm) ở tests/test_bam_pixel.py K1 / K4."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autoline import cong_gt as C  # noqa: E402

YES, NO, INC, NE = C.YES, C.NO, C.INCONCLUSIVE, C.NOT_EVALUABLE
BC = {"bang_chung": "lineage ok"}


def _cham(**bo):
    d = {"fid000_version": "v1.0", "cau_hinh_sha256": "a" * 64, "git_commit": "abc1234", "trong_so_sha256": "b" * 64,
         "ma_tap": "TG-LV-v2", "phien_ban_tap": "v2"}
    for k in bo.get("thieu", ()):
        d.pop(k)
    return d


def _tg(**sua):
    t = {"ma_tap": "TG-LV-v2", "co": {k: {"gia_tri": True, **BC} for k in C.CO_BAT_BUOC + C.B4},
         "de_xuat": [{"cau_hinh_sha256": "c" * 64, "checkpoint": "rf_v0", "train_data_hash": "t0"}]}
    for k, v in sua.items():
        if k in C.CO_BAT_BUOC + C.B4:
            t["co"][k] = v
        else:
            t[k] = v
    return t


EF = {"ma_tap": "EF-LV-v2", "doc_lap": True}


# C41
@pytest.mark.parametrize("thieu", ["fid000_version", "cau_hinh_sha256", "git_commit", "trong_so_sha256", "ma_tap", "phien_ban_tap"])
def test_C41_thieu_dau_vao_tu_choi(thieu):
    with pytest.raises(C.TuChoiCham):
        C.kiem_dau_vao(_cham(thieu=[thieu]))


# C42 — ma trận thiếu từng cờ / điều kiện B4 / khai TRUE thiếu bằng chứng
@pytest.mark.parametrize("ten", list(C.CO_BAT_BUOC + C.B4))
def test_C42_thieu_tung_co(ten):
    ok, ly_do = C.kiem_to_hop_m5(_tg(**{ten: {"gia_tri": False, **BC}}))
    assert not ok and any(ten in x for x in ly_do)
    ok2, _ = C.kiem_to_hop_m5(_tg(**{ten: {"gia_tri": True}}))          # TRUE nhưng không bằng chứng = FALSE
    assert not ok2


def test_C42_annotation_blind_khong_bat_buoc():
    t = _tg()
    t["co"]["annotation_blind"] = {"gia_tri": False}
    assert C.kiem_to_hop_m5(t)[0]


# C43 / C61 / C55 — trạng thái từng cổng + tổng
def test_C43_khong_ef_giu_cong_1():
    r = C.trang_thai_cong(_tg(), None, YES, None)
    assert r["cong_1"] == YES and r["cong_2"] == NE and r["tong"] == NE


def test_C61_no_va_ne():
    r = C.trang_thai_cong(_tg(), None, NO, None)
    assert r["tong"] == NO and r["cong_2"] == NE


@pytest.mark.parametrize("c1,c2,tong", [(YES, YES, YES), (NO, YES, NO), (YES, NO, NO), (INC, YES, INC), (YES, INC, INC),
                                        (NE, YES, NE), (YES, NE, NE), (NE, NE, NE), (NE, INC, NE), (INC, NE, NE)])
def test_bang_316a(c1, c2, tong):
    assert C.tong_hop(c1, c2) == tong


def test_C55_nguong_tam_khong_chinh_thuc():
    r = C.trang_thai_cong(_tg(), EF, YES, YES, nguong="PROVISIONAL")
    assert r["tong"] == YES and r["nghiem_thu_chinh_thuc"] is False
    assert C.trang_thai_cong(_tg(), EF, YES, YES, nguong="APPROVED")["nghiem_thu_chinh_thuc"] is True


# C44 / C52 — nguồn đáp án
def test_C44_dap_an_tu_ban_dang_cham():
    with pytest.raises(C.TuChoiCham):
        C.kiem_dap_an(_tg(de_xuat=[{"cau_hinh_sha256": "a" * 64}]), _cham())


def test_C52_cung_checkpoint_canh_bao():
    he = {**_cham(), "checkpoint": "rf_v0", "train_data_hash": "t0"}
    assert C.kiem_dap_an(_tg(), he)["cung_ho_he_cham"] is True
    he2 = {**_cham(), "checkpoint": "rf_v9", "train_data_hash": "t9"}
    assert C.kiem_dap_an(_tg(), he2)["cung_ho_he_cham"] is False


# C45 / C53 — recall theo nguồn box
def _boxes(n_may, n_nguoi, khop_nguoi=1.0):
    b = [{"nguon": "may_de_xuat", "khop": True} for _ in range(n_may)]
    b += [{"nguon": "nguoi_them", "khop": i < khop_nguoi * n_nguoi} for i in range(n_nguoi)]
    return b


def test_C45_so_box_nguoi_them():
    assert C.recall_theo_nguon(_boxes(20, 0))["R_nguoi_them"] == C.NOT_AVAILABLE
    assert C.recall_theo_nguon(_boxes(20, 5))["trang_thai_audit"] == C.INSUFFICIENT_AUDIT_SAMPLE
    r = C.recall_theo_nguon(_boxes(20, 10, 0.5))
    assert r["R_nguoi_them"] == 0.5 and r["trang_thai_audit"] == "CO_DIEU_TRA" and r["nguong"] == "TAM"


def test_C53_thieu_nguon_khong_tu_gan():
    b = _boxes(5, 10) + [{"khop": True}]
    r = C.recall_theo_nguon(b)
    assert r["n_khong_phan_loai"] == 1 and r["n_may_de_xuat"] == 5


# C46 — mask
def test_C46_mask_coverage():
    v = [{"mask_hop_le": True, "co_rp": True}] * 6 + [{"mask_hop_le": False, "co_rp": True}] * 4
    r = C.mask_coverage(v)
    assert r["mask_coverage"] == 0.6 and r["n_chat_luong"] == 6
    r0 = C.mask_coverage([{"mask_hop_le": False, "co_rp": True}] * 3)
    assert r0["mask_coverage"] == 0.0 and r0["chat_luong"] == NE
    assert C.mask_coverage([{"mask_hop_le": True, "co_rp": False}] * 3)["chat_luong"] == NE


# C47 — trạng thái không phải âm
@pytest.mark.parametrize("st", ["UNREVIEWED", "UNCERTAIN", "NO_VALID_MASK", "not_assessed"])
def test_C47_khong_am(st):
    assert not C.la_am(st)


def test_C47_chi_confirmed_clean():
    assert C.la_am("CONFIRMED_CLEAN")


# C48 / C57 — nhãn báo cáo
@pytest.mark.parametrize("ma", ["VA-LV-e3", "TR-LV", "CA-LV-old", "LG-HY", "RP-HY-v1", "EF-LV-p09"])
def test_C48_khong_goi_nghiem_thu(ma):
    with pytest.raises(C.TuChoiCham):
        C.nhan_bao_cao(ma, nghiem_thu=True)
    assert C.nhan_bao_cao("VA-LV-e3")["nhan"].startswith("số Validation")


def test_C57_gop_nguon_chi_tham_khao():
    assert C.ket_luan_gop_nguon(["LV", "HY"]) == "tham_khao"
    assert C.ket_luan_gop_nguon(["LV"]) == "cong"


# C49 / C54 / C56 / C62 — trạng thái theo lớp (M11)
def test_C49_C56_muc_bang_chung():
    assert C.trang_thai_lop("LONG_SCRATCH", ["LONG_SCRATCH"], {"LONG_SCRATCH": 12}) == (INC, "PRELIMINARY")
    assert C.trang_thai_lop("LONG_SCRATCH", ["LONG_SCRATCH"], {"LONG_SCRATCH": 5}) == (INC, "EXPLORATORY")
    assert C.trang_thai_lop("LONG_SCRATCH", ["LONG_SCRATCH"], {"LONG_SCRATCH": 30}) == ("CHAM", "DU_NGUONG")


def test_C49_gop_lop_bi_chan():
    with pytest.raises(C.TuChoiCham):
        C.trang_thai_lop("CRUSHED+DEPOSIT", ["CRUSHED", "DEPOSIT"], {"CRUSHED+DEPOSIT": 31})


def test_C54_khong_cam_ket_khac_vang_mau():
    assert C.trang_thai_lop("BENT_STRAND", ["LONG_SCRATCH"], {})[0] == C.KHONG_CAM_KET
    assert C.trang_thai_lop("BENT_STRAND", ["BENT_STRAND"], {"BENT_STRAND": 0})[0] == C.NOT_AVAILABLE


def test_C62_ne_thang_inconclusive():
    assert C.trang_thai_lop("LONG_SCRATCH", ["LONG_SCRATCH"], {"LONG_SCRATCH": 12}, tg_dat_m5=False)[0] == NE
    assert C.trang_thai_lop("LONG_SCRATCH", ["LONG_SCRATCH"], {"LONG_SCRATCH": 40}, co_dinh_nghia=False)[0] == NE


# C50 / C58 / C63 — độc lập
def test_C50_doan_cap_unknown():
    for v in ({"gia_tri": False, **BC}, {"gia_tri": "UNKNOWN", **BC}):
        r = C.trang_thai_cong(_tg(physical_segment_independent=v), EF, YES, YES)
        assert r["cong_1"] == NE


def test_C58_so_dep_m5_hong():
    r = C.trang_thai_cong(_tg(development_unseen={"gia_tri": False, **BC}), EF, YES, YES)
    assert r["cong_1"] == NE and r["ket_qua"] == "tham_khao"


def test_C51_ef_pilot_khong_hop_le():
    r = C.trang_thai_cong(_tg(), {"ma_tap": "EF-LV-p09", "doc_lap": False}, YES, YES)
    assert r["cong_2"] == NE and r["cong_1"] == YES


def test_C63_video_moi_chua_xac_nhan_doan_cap():
    assert C.co_dung(_tg(physical_segment_independent={"gia_tri": True, "ly_do": "video mới"}), "physical_segment_independent") is False


def test_tg_khong_dat_dong_bo_registry():
    import yaml
    reg = yaml.safe_load((Path(__file__).resolve().parents[1] / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    assert set(reg["tg_khong_dat_to_hop"]) == set(C.TG_KHONG_DAT)


def test_tg_lv_v1_luon_tham_khao():
    r = C.trang_thai_cong(_tg(ma_tap="TG-LV-v1"), EF, YES, YES)
    assert r["cong_1"] == NE and r["ket_qua"] == "tham_khao"
