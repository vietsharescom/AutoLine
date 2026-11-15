"""ALN-FID-026 v0.3 §4 — kiểm T1–T7 cổng VLM (QĐ 331). 0 USD, không mạng."""
import pytest

from autoline import vlm_gateway as G

CONG_L2 = {"mac_dinh": "L1", "lop": {"LONG_SCRATCH": {"lv": {"muc": "L2", "bang_chung": "test"}}}}
CONG_L1 = {"mac_dinh": "L1", "lop": {}}


def cfg(**kw):
    c = {"adapter": "gia", "model_id": "test", "prompt_version": "t", "cau_hinh": "A", "retry": 2, "top_k": 3,
         "uoc_usd_moi_anh": 0.0, "ngan_sach_usd_anh": 0.0, "ngan_sach_usd_lo": 0.0}
    c.update(kw)
    return c


def test_enum_tu_cay_lop():
    e = G.lop_enum()
    assert e[-2:] == ["OTHER", "UNCERTAIN"]
    assert {"LONG_SCRATCH", "ABRASION", "DEPOSIT", "CRUSHED", "BENT_STRAND", "BROKEN_STRAND", "SPACED_STRAND", "WELDED_STRAND"} == set(e[:-2])


def test_T1_ten_ngoai_danh_sach_bi_tu_choi_roi_uncertain():
    sai = lambda a, boxes, lan: {"ket_qua": [{"candidate_id": b["candidate_id"], "lop": "gouge", "do_tin": 0.9, "ly_do": "x"} for b in boxes]}
    ad = G.AdapterGia(ham=sai)
    c = G.Cong(cfg=cfg(retry=2), adapter=ad)
    kq = c.goi_ten("a1", [{"candidate_id": "c1", "diem": 1}])
    assert ad.so_lan == 3                        # 1 + 2 lần gọi lại
    assert kq["c1"]["lop"] == "UNCERTAIN" and kq["c1"]["schema_fail"]
    assert c.log[-1]["schema_fail"] is True
    assert G.kiem_dau_ra({"ket_qua": [{"candidate_id": "c1", "lop": "LONG_SCRATCH", "do_tin": 0.5, "ly_do": "", "box": [1]}]}, ["c1"])


def test_T1b_goi_lai_thanh_cong():
    ham = lambda a, boxes, lan: {"ket_qua": [{"candidate_id": b["candidate_id"], "lop": "gouge" if lan == 0 else "DEPOSIT",
                                              "do_tin": 0.7, "ly_do": ""} for b in boxes]}
    kq = G.Cong(cfg=cfg(), adapter=G.AdapterGia(ham=ham)).goi_ten("a", [{"candidate_id": "c1"}])
    assert kq["c1"] == {"lop": "DEPOSIT", "do_tin": 0.7, "ly_do": "", "mo_ta": "", "schema_fail": False}


@pytest.mark.parametrize("dac, gpt, tt, goi_y, phieu", [
    ([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("LONG_SCRATCH", "goi_ten")], "PREFILL", "LONG_SCRATCH", 2),      # X · X (lớp qua cổng)
    ([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("ABRASION", "goi_ten")], "CONFLICT_REVIEW", None, 0),           # X · Y
    ([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("UNCERTAIN", "goi_ten")], "REVIEW", "LONG_SCRATCH", 1),         # X · UNCERTAIN
    ([("LONG_SCRATCH", "MEASURED")], [("LONG_SCRATCH", "goi_ten")], "PREFILL", "LONG_SCRATCH", 1),  # không VALIDATED · X
    ([], [("UNCERTAIN", "goi_ten")], "UNCERTAIN_REVIEW", None, 0),                                      # không VALIDATED · UNCERTAIN
])
def test_T2_bang_luat(dac, gpt, tt, goi_y, phieu):
    r = G.quyet_dinh(dac, gpt, "A", mien="lv", cong=CONG_L2)
    assert (r["trang_thai"], r["goi_y"], r["so_phieu"]) == (tt, goi_y, phieu)


def test_T2_no_opinion_va_descriptive_khong_tao_xung_dot():
    r = G.quyet_dinh([("ABRASION", "MEASURED")], [("DEPOSIT", "goi_ten")], "A", mien="lv", cong=CONG_L1)
    assert r["y_kien_dac_tinh"] == "NO_OPINION" and r["trang_thai"] == "REVIEW" and r["goi_y"] == "DEPOSIT"


def test_T2_nhieu_dac_tinh_validated_khac_lop():
    r = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED"), ("DEPOSIT", "THRESHOLD_VALIDATED")], [("DEPOSIT", "goi_ten")], cong=CONG_L2)
    assert r["trang_thai"] == "CONFLICT_REVIEW"


def test_T3_cau_hinh_B_mot_phieu():
    a = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("LONG_SCRATCH", "goi_ten")], "A", mien="lv", cong=CONG_L2)
    b = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("LONG_SCRATCH", "goi_ten")], "B", mien="lv", cong=CONG_L2)
    assert a["so_phieu"] == 2 and b["so_phieu"] == 1


def test_T4_discovery_va_goi_ten_cung_nguon():
    r = G.quyet_dinh([], [("LONG_SCRATCH", "discovery"), ("LONG_SCRATCH", "goi_ten")], "A", mien="lv", cong=CONG_L2)
    assert r["so_phieu"] == 1


def test_T5_lop_chua_qua_cong_khong_prefill():
    r = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("LONG_SCRATCH", "goi_ten")], "A", mien="lv", cong=CONG_L1)
    assert r["trang_thai"] == "REVIEW" and r["goi_y"] == "LONG_SCRATCH"
    assert G.muc_lop("DEPOSIT") == "L1"          # cong_lop.yaml hiện hành: mọi lớp L1


def test_T5b_dino_cung_nguon_dac_tinh():
    r = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [("ABRASION", "goi_ten")], dino="LONG_SCRATCH", cong=CONG_L2)
    assert r["trang_thai"] == "CONFLICT_REVIEW"
    r = G.quyet_dinh([("LONG_SCRATCH", "THRESHOLD_VALIDATED")], [], dino="ABRASION", cong=CONG_L2)
    assert r["trang_thai"] == "CONFLICT_REVIEW"


def test_T6_vuot_ngan_sach_dung():
    ad = G.AdapterGia(usd=0.02)
    c = G.Cong(cfg=cfg(uoc_usd_moi_anh=0.02, ngan_sach_usd_anh=0.05, ngan_sach_usd_lo=0.03), adapter=ad)
    c.goi_ten("a1", [{"candidate_id": "c1"}])
    with pytest.raises(G.VuotNganSach):
        c.goi_ten("a2", [{"candidate_id": "c2"}])
    assert ad.so_lan == 1                        # không gọi tiếp khi vượt
    with pytest.raises(G.VuotNganSach):          # cấu hình hiện hành 0 USD → không được gọi model trả tiền
        G.Cong(cfg=cfg(uoc_usd_moi_anh=0.01)).goi_ten("a", [{"candidate_id": "c"}])


def test_T6b_top_k_va_log():
    c = G.Cong(cfg=cfg(top_k=2), adapter=G.AdapterGia())
    kq = c.goi_ten("a", [{"candidate_id": f"c{i}", "diem": i} for i in range(4)])
    assert set(kq) == {"c3", "c2"}
    assert [x["candidate_id"] for x in c.log[-1]["khong_gui"]] == ["c1", "c0"]


def test_T7_doi_adapter_cung_schema():
    tra = {"c1": "DEPOSIT"}
    k1 = G.Cong(cfg=cfg(), adapter=G.AdapterGia(tra=tra)).goi_ten("a", [{"candidate_id": "c1"}])
    k2 = G.Cong(cfg=cfg(), adapter=G.AdapterGia(ham=lambda a, b, l: {"ket_qua": [{"candidate_id": "c1", "lop": "DEPOSIT", "do_tin": 0.5, "ly_do": "gia"}]})).goi_ten("a", [{"candidate_id": "c1"}])
    assert k1 == k2
    with pytest.raises(NotImplementedError):
        G.tao_adapter({"adapter": "qwen"})
    with pytest.raises(SystemExit):              # openai thiếu cấu hình → dừng, không gọi mạng
        G.tao_adapter({"adapter": "openai", "model_id": "CHUA_CHON"})


def test_doc_khoa_khong_lo_gia_tri():
    assert G.doc_khoa("# x\nAPI Key = 'abc'\n", "API Key") == "abc"
    with pytest.raises(SystemExit) as e:
        G.doc_khoa("A = 1\nB = secret\n", "API Key")
    assert "secret" not in str(e.value)


def test_schema_strict_moi_truong_required():
    it = G.schema_goi_ten()["properties"]["ket_qua"]["items"]
    assert set(it["required"]) == set(it["properties"])


def test_cau_hinh_hien_hanh_0_usd():
    c = G.Cong()
    assert c.cfg["ngan_sach_usd_lo"] == 0 and c.cfg["adapter"] == "gia"
