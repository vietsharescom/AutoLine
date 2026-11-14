"""ALN-301 (RPT-046 v1.4 V2): REF-018 V3 — chuyển đủ 61 dòng V2 không mất số · trạng thái 7 bậc · cảnh báo thiếu trường."""
import copy

import pytest

from autoline import canonical_taxonomy as ct
from autoline import ref018_v3 as v3
from autoline import tieu_chuan


@pytest.fixture(scope="module")
def m():
    return v3.load_machine()


@pytest.fixture(scope="module")
def nodes():
    return ct.load_cay()["nodes"]


def test_chuyen_du_61_dong_khong_mat_so(m):
    v2 = tieu_chuan.doc_bang_chinh()
    assert len([f for f in m["features"] if f.get("v2")]) == len(v2) == 61
    by = {(f["v2"]["lop"], f["v2"]["ma"]): f for f in m["features"] if f.get("v2")}
    for r in v2:
        f = by[(r["Lớp"], r["Mã"])]
        for nguon, ten in (("hydro", "HYDRO"), ("linevue", "LINEVUE")):
            for k, cot in (("nguong", f"{ten} ngưỡng"), ("auc", f"{ten} AUC"), ("n", f"{ten} n")):
                goc = r[cot]
                if goc not in (None, ""):
                    assert str(f["theo_nguon"][nguon][k]).strip() == str(goc).strip(), (f["feature_id"], k)


def test_node_thuoc_cay_lop(m, nodes):
    assert all(f["node"] in nodes for f in m["features"])


def test_khong_dong_nao_vuot_measured_khi_chua_duyet(m):
    for f in m["features"]:
        assert v3.THANG.index(f["trang_thai"]) <= v3.THANG.index("MEASURED")
        assert f["trang_thai"] == v3.trang_thai_toi_da(f)


def test_quyen_khong_vuot_trang_thai(m):
    for f in m["features"]:
        assert v3.QUYEN.index(f["quyen_dung"]) <= v3.QUYEN.index(v3.QUYEN_TOI_DA[f["trang_thai"]])


@pytest.mark.parametrize("sua, cb", [
    (lambda f: f.update(trang_thai="THRESHOLD_VALIDATED"), "cần ghi `duyet`"),
    (lambda f: f.update(quyen_dung="quyet_dinh"), "vượt mức"),
    (lambda f: f["theo_nguon"]["hydro"].update(vung_do="vung_tu_che"), "không thuộc 4 loại"),
    (lambda f: f.update(node="KHONG_CO"), "không có trong cây"),
    (lambda f: f.update(ten=None), "thiếu ten"),
    (lambda f: [s.update(n=None) for s in f["theo_nguon"].values()], "hạ CANDIDATE"),
])
def test_canh_bao_bat_loi(m, nodes, sua, cb):
    f = copy.deepcopy(next(x for x in m["features"] if x["trang_thai"] == "MEASURED"))
    sua(f)
    assert any(cb in c for c in v3.canh_bao_dong(f, nodes))


def test_defect_spec_phu_cay(nodes):
    import yaml
    d = yaml.safe_load(open(v3.DEFECT, encoding="utf-8"))
    co = {r["node"] for r in d["lop"]}
    can = {n["id"] for n in nodes.values() if n.get("vai_tro") == "lop_loi"} | {"OTHER"}
    assert can <= co


def test_doc_v3_qua_tieu_chuan():
    assert len([f for f in tieu_chuan.doc_v3()["features"] if f.get("v2")]) == 61


def test_muc_do_hydro_7_lop_tin1418(m):
    """Tin #1418: mức chuyên gia Hydro quy ra số — 9 cặp mức (5 lớp 2 mức + welded / broken 3 mức), MEASURED, có KTC theo video."""
    mm = [f for f in m["features"] if f.get("vai_tro") == "muc_do"]
    assert len(mm) == 9 and {f["node"] for f in mm} == {"LONG_SCRATCH", "CRUSHED", "BENT_STRAND", "SPACED_STRAND", "DEPOSIT", "WELDED_STRAND", "BROKEN_STRAND"}
    for f in mm:
        h = f["theo_nguon"]["hydro"]
        assert f["trang_thai"] == "MEASURED" and h["n"] > 0 and h["ktc_video"] and f["cong_thuc_version"]


def test_defect_spec_co_dinh_nghia_am_qd289():
    """QĐ 289 (ý Copilot): mỗi lớp có 'không nhầm với' + định nghĩa âm; ảnh âm trỏ tệp có thật."""
    import os
    import yaml
    d = yaml.safe_load(open(v3.DEFECT, encoding="utf-8"))
    for r in d["lop"]:
        assert r.get("khong_nham_voi") and r.get("dinh_nghia_am"), r["node"]
        for a in r.get("anh_am") or []:
            # QĐ 293: trỏ ẢNH GỐC (data/raw) — không phụ thuộc thư mục dẫn xuất sẽ xoá
            if "anh_goc" in a:
                assert a["anh_goc"].startswith("data/raw/") and os.path.exists(v3.ROOT / a["anh_goc"]), a
                assert len(a["box_xywh"]) == 4
            else:
                assert os.path.exists(v3.ROOT / a["danh_sach_anh_goc"].split(" ")[0]), a
    so_anh_am = sum(len(r.get("anh_am") or []) for r in d["lop"])
    assert so_anh_am >= 13


def test_qd290_6_nguong_muc_tam(m):
    ok = [f for f in m["features"] if f.get("chap_nhan_tam")]
    assert len(ok) == 6 and all(f["quyen_dung"] == "chi_gan_co" and f["trang_thai"] == "MEASURED" for f in ok)


# ---- Phần D Decision Spec (P7 · Andy Tin #1480 / #1481 · QĐ 297) ----
def test_decision_phu_moi_feature_khong_canh_bao():
    assert v3.kiem_decision() == []
    d, rows = v3.load_decision()
    assert len(rows) == len(v3.load_machine()["features"])
    assert d["muc_dich"] and set(d["hanh_dong"]) == set(v3.HANH_DONG)


def test_decision_khong_dong_nao_duoc_loai_box_khi_chua_operational():
    _, rows = v3.load_decision()
    for r in rows:
        if v3.THANG.index(r["trang_thai"]) < v3.THANG.index("OPERATIONAL_VALIDATED"):
            assert not r["loai_box"] and "loai_box" not in r["duoc_lam_ngay"], r["feature_id"]


def test_decision_hanh_dong_khong_vuot_trang_thai_va_pham_vi():
    _, rows = v3.load_decision()
    for r in rows:
        for h in r["duoc_lam_ngay"]:
            assert v3.THANG.index(r["trang_thai"]) >= v3.THANG.index(v3.HANH_DONG[h][0])
        if r["duoc_lam_ngay"]:
            assert r["pham_vi"], r["feature_id"]       # không có nguồn đủ bằng chứng thì không được làm gì
        if r["viec"] == "khong_dung":
            assert r["duoc_lam_ngay"] == []


def test_decision_linevue_chua_auc_khong_thuoc_pham_vi():
    """goc_truc: LineVue có n 200 nhưng chưa có AUC / ngưỡng tin cậy → phạm vi chỉ Hydro."""
    _, rows = v3.load_decision()
    r = next(x for x in rows if x["feature_id"] == "LONG_SCRATCH.goc_truc")
    assert r["pham_vi"] == ["hydro"] and any("chưa có AUC" in c for c in r["dieu_kien_len_quyen"])


def test_decision_canh_bao_khi_tu_mo_loai_box(m):
    f = copy.deepcopy(next(x for x in m["features"] if x["trang_thai"] == "MEASURED"))
    r = v3.quyet_dinh_dong(f, {"viec": "tim_vet"})
    assert "loai_box" in r["chua_duoc"] and not r["loai_box"]
    f["trang_thai"] = "OPERATIONAL_VALIDATED"
    assert v3.quyet_dinh_dong(f, {"viec": "tim_vet"})["loai_box"]


def test_qd298_coh_ltb_cho_theo_cap_khong_phai_khong_dung():
    """QĐ 298 (Andy Tin #1492): coh / L_tb scratch tách được theo cáp / nguồn nhưng đổi chiều → chờ hồ sơ cáp, chưa được làm gì."""
    _, rows = v3.load_decision()
    by = {r["feature_id"]: r for r in rows}
    for k in ("LONG_SCRATCH.coh", "LONG_SCRATCH.L_tb"):
        assert by[k]["viec"] == "cho_theo_cap" and by[k]["duoc_lam_ngay"] == []
        assert any("hồ sơ cáp" in c for c in by[k]["dieu_kien_len_quyen"])
    assert not [r for r in rows if r["viec"] == "khong_dung"]


# ---- P1 / P2 hoàn tất V2 (Andy Tin #1494) ----
def test_tu_dien_phu_moi_dong_va_canh_bao_khac_ho():
    import yaml
    td = yaml.safe_load(open(v3.DIR / "feature_dictionary.yaml", encoding="utf-8"))
    m = v3.load_machine()
    ids = {f["feature_id"] for f in m["features"]}
    trong_td = [i for e in td["tu_dien"] for i in e["dong"]]
    assert sorted(trong_td) == sorted(ids)                       # mỗi dòng đúng 1 mã F
    by = {f["feature_id"]: f for f in m["features"]}
    coh = next(e for e in td["tu_dien"] if e["khai_niem"] == "coh")
    assert len(coh["bien_the"]) >= 2 and coh["canh_bao"]        # coh scratch z ↔ coh crushed lần
    for f in m["features"]:
        assert f["f_id"] and f["ho_cong_thuc"] in td["ho_cong_thuc"]
        assert f["cong_thuc_version"] or f.get("ly_do_chua_version"), f["feature_id"]
    assert by["LONG_SCRATCH.goc_truc"]["theo_nguon"]["hydro"]["bat_dinh"]["p50"] == 16.3


def test_annotation_co_dense_region_va_lien_ket():
    import yaml
    a = yaml.safe_load(open(v3.ANNOT, encoding="utf-8"))
    assert "DENSE_REGION" in a["chung"]["hinh_hoc"] and "parent_region_id" in a["chung"]["lien_ket"]
    assert "CHƯA CÓ" in a["chung"]["vung_li_ti"]["so_do_nguong"]
    assert all("DENSE_REGION" in r["hinh_hoc"] for r in a["lop"])


def test_defect_spec_scratch_bo_luat_khe_05_soi():
    import yaml
    d = yaml.safe_load(open(v3.DEFECT, encoding="utf-8"))
    sc = next(r for r in d["lop"] if r["node"] == "LONG_SCRATCH")
    assert "0,5 sợi" not in sc["dau_hieu_duong"] and "KHÔNG dùng" in sc["gia_thuyet_v4"]
