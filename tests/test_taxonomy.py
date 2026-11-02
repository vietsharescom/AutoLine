"""Nghiem thu dot 1 bo lop linh dong — ALN-CONS-034 v1.1 §4.2 N1–N12 (QĐ 84, FID-007 v1.7). Viet truoc code (taxonomy.py)."""
import json
import shutil
from pathlib import Path

import pytest
import yaml

from autoline import classes as C, declare, leak_guard, taxonomy as T

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/cableinspect_ad"
SP = ROOT / "projects/autoline/split"
VONG1 = ROOT / "runs/ALN-044/cvat/vong1_khoa_20261102_b2.json"
HYDRO_BOX = {"broken strand": 580, "welded strand": 288, "bent strand": 163, "long scratch": 515, "crushed": 399, "spaced strand": 1309,
             "deposit": 610}                                                     # REF-013 §4 (V0)


@pytest.fixture(scope="module")
def tax():
    return C.load()


@pytest.fixture(scope="module")
def cat(tax):
    return T.load_catalog(tax=tax)


@pytest.fixture(scope="module")
def hs(cat):
    return T.load_ho_so(cat=cat)


def _ho_so(tmp_path, cat, **kw):
    d = {"ho_so_id": "thu", "ho_so_version": "0.1.0", "goi_id": "cable", "catalog_version": cat["catalog_version"], "thu_nghiem": True,
         "bat": [1, 2, 3, 4, 5, 6, 7], "anh_xa": {}, **kw}
    p = tmp_path / "thu.yaml"
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return T.load_ho_so(p, cat)


def _goi_tam(tmp_path, sua=None):
    """Chep danh muc + khoa ra thu muc tam, sua noi dung theo `sua(d)`."""
    p = tmp_path / "catalog.yaml"
    shutil.copy(T.CATALOG, p)
    shutil.copy(T._lock_path(T.CATALOG), T._lock_path(p))
    if sua:
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        sua(d)
        p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


# ---------------------------------------------------------------- N1 hydro7 = Hydro
def test_n1_hydro7_bang_hydro(tax, cat, hs):
    assert hs["bat"] == [c["class_id"] for c in sorted(tax["classes"], key=lambda c: c["class_id"])]
    for c in tax["classes"]:
        assert cat["lop"][c["class_id"]]["ten"] == c["name"] and cat["lop"][c["class_id"]]["muc"] == list(c["muc"])
        assert T.nhan_hien_thi(c["class_id"], hs) == c["name"]
    v = T.version_info(hs)
    assert v["categories_sha256"] == tax["categories_sha256"] and v["levels_sha256"] == tax["levels_sha256"]
    assert v["manifest_sha256"] == tax["manifest_sha256"] and not hs["thu_nghiem"]


# ---------------------------------------------------------------- N2 gold Hydro doc lai y het
@pytest.mark.skipif(not (RAW / "cable_1.json").exists(), reason="SKIPPED_NO_DATA")
def test_n2_gold_hydro_qua_hydro7(tax, hs):
    from collections import Counter

    from autoline import data as D
    ds = D.load_hydro(RAW, SP, verify="manifest")
    nhan = Counter()
    for g in ds.gts:
        p = T.chieu({"class_id": C.class_id(g.label, tax), "muc": g.muc, "bbox": list(g.box)}, hs)
        assert p.get("trang_thai") is None and p["nhan"] == g.label
        nhan[p["nhan"]] += 1
    assert dict(nhan) == HYDRO_BOX and len(ds.gts) == 3864
    assert len({g.source_group_id for g in ds.gts}) == 193


# ---------------------------------------------------------------- N3 nhan da ve doc lai khong mat
def test_n3_ma_d1b_sang_trang_thai():
    for m in C.UNCERTAINTY["nguoi_duyet"]:
        assert T.TU_D1B[m] == "uncertain"
    assert T.TU_D1B["ngoai_7_lop"] == "other_defect" and T.TU_D1B["khong_phai_loi"] == "not_defect"
    assert set(T.TU_D1B) == {m for v in C.UNCERTAINTY.values() for m in v}            # moi ma D1b deu co dich


@pytest.mark.skipif(not VONG1.exists(), reason="SKIPPED_NO_DATA (runs ngoai git)")
def test_n3_t11_vong1_doc_lai(hs):
    a = json.loads(VONG1.read_text(encoding="utf-8"))["anh"]
    lop, tt = [], []
    for r in a.values():
        for b in r["box"]:
            g = T.tu_ban_ghi_cu(b)
            p = T.chieu(g, hs)
            assert p["nhan"] == b["lop"] and p["muc"] == b["muc"] and p["bbox"] == b["bbox"]
            lop.append(p)
        for b in r["bat_dinh"]:
            tt.append(T.chieu(T.tu_ban_ghi_cu({"bat_dinh": True, "uncertainty_reason": b["ly_do"], "bbox": b["bbox"]}), hs)["trang_thai"])
    assert len(lop) == 82 and sorted(tt) == sorted(["other_defect"] + ["not_defect"] * 7)


def test_n3_t8_cvat_giu(tax, hs):
    assert T.cvat_labels(hs)[:7] == C.cvat_labels(tax)                                 # cau hinh T8 (DAT) khong doi


# ---------------------------------------------------------------- N4 class_id bat bien
def test_n4_doi_ten_lop_moi_bi_chan(tmp_path, tax):
    p = _goi_tam(tmp_path, lambda d: d.update(lop_them=[{"class_id": 101, "ten": "x_moi", "muc": ["light"], "nguon": "test",
                                                           "trang_thai": "active", "cha": None}]))
    T.ghi_khoa_catalog(p, tax)
    d = yaml.safe_load(p.read_text(encoding="utf-8"))
    d["lop_them"][0]["ten"] = "x_doi_nghia"
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    with pytest.raises(T.TaxonomyError, match="doi ten"):
        T.load_catalog(p, tax)
    d["lop_them"] = []
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    with pytest.raises(T.TaxonomyError, match="bi xoa"):
        T.load_catalog(p, tax)


@pytest.mark.parametrize("sua, loi", [
    (lambda d: d.update(lop_them=[{"class_id": 5, "ten": "y", "nguon": "t", "trang_thai": "active"}]), "tai dung"),
    (lambda d: d.update(lop_them=[{"class_id": 101, "ten": "other", "nguon": "t", "trang_thai": "active"}]), "danh rieng"),
    (lambda d: d.update(lop_them=[{"class_id": 101, "ten": "z", "trang_thai": "active"}]), "nguon"),
    (lambda d: d["vong_doi"][5].update(trang_thai="merged"), "thay_bang"),
    (lambda d: d["vong_doi"][5].update(trang_thai="xoa"), "trang_thai"),
])
def test_n4_vong_doi_sai(tmp_path, tax, sua, loi):
    with pytest.raises(T.TaxonomyError, match=loi):
        T.load_catalog(_goi_tam(tmp_path, sua), tax)


def test_n4_deprecated_hop_le_nhung_khong_bat(tmp_path, tax):
    c = T.load_catalog(_goi_tam(tmp_path, lambda d: d["vong_doi"][3].update(trang_thai="deprecated")), tax)
    assert c["lop"][3]["trang_thai"] == "deprecated"
    with pytest.raises(T.TaxonomyError, match="active"):
        _ho_so(tmp_path, c)


# ---------------------------------------------------------------- N5 them lop -> not_assessed
def test_n5_them_lop_anh_cu_chua_xet(tmp_path, tax):
    p = _goi_tam(tmp_path, lambda d: d.update(lop_them=[{"class_id": 101, "ten": "x_moi", "muc": ["light"], "nguon": "test",
                                                           "trang_thai": "active", "cha": None}]))
    c = T.ghi_khoa_catalog(p, tax)
    h = _ho_so(tmp_path, c, bat=[1, 2, 3, 4, 5, 6, 7, 101])
    anh = [{"class_id": 5, "muc": "light", "bbox": [1, 1, 5, 5]}]
    t = T.target(anh, [1, 2, 3, 4, 5, 6, 7], h)                                      # anh ve truoc khi co lop 101
    assert t["not_assessed"] == [101] and t["box"] == [{"nhan": "crushed", "bbox": [1, 1, 5, 5]}] and t["vung_am"] == []
    assert T.target(anh, [1, 2, 3, 4, 5, 6, 7, 101], h)["not_assessed"] == []


# ---------------------------------------------------------------- N6 bo lop -> out_of_scope, goc khong doi
def test_n6_bo_lop(tmp_path, cat):
    h = _ho_so(tmp_path, cat, bat=[2, 3, 4, 5, 6, 7])
    goc = {"class_id": 1, "muc": "partial", "bbox": [0, 0, 3, 3]}
    p = T.chieu(goc, h)
    assert p["trang_thai"] == "out_of_scope" and p["class_id"] == 1 and p["nhan"] is None
    assert goc == {"class_id": 1, "muc": "partial", "bbox": [0, 0, 3, 3]}
    assert T.target([goc], [1, 2, 3, 4, 5, 6, 7], h)["bo_qua"] == [[0, 0, 3, 3]]


# ---------------------------------------------------------------- N7 gop lop hien thi
def test_n7_gop_lop(tmp_path, cat):
    h = _ho_so(tmp_path, cat, anh_xa={4: "surface_damage", 5: "surface_damage"})
    assert T.lop_hien_thi(h).count("surface_damage") == 1 and len(T.lop_hien_thi(h)) == 6
    p = T.chieu({"class_id": 5, "muc": "light", "bbox": None}, h)
    assert p["nhan"] == "surface_damage" and p["class_id"] == 5                         # chieu nguoc ve ma goc
    with pytest.raises(T.TaxonomyError, match="trang thai"):
        _ho_so(tmp_path, cat, anh_xa={5: "not_defect"})


# ---------------------------------------------------------------- N8 not_defect khong phai lop
def test_n8_trang_thai_khong_vao_target(hs):
    anh = [{"trang_thai": "not_defect", "bbox": [1, 1, 2, 2]}, {"trang_thai": "uncertain", "bbox": [2, 2, 2, 2]},
           {"trang_thai": "out_of_scope", "bbox": [3, 3, 2, 2]}, {"trang_thai": "other_defect", "bbox": [4, 4, 2, 2]},
           {"class_id": 7, "muc": "light", "bbox": [5, 5, 2, 2]}]
    t = T.target(anh, hs["bat"], hs)
    assert t["box"] == [{"nhan": "deposit", "bbox": [5, 5, 2, 2]}]
    assert t["vung_am"] == [[1, 1, 2, 2]] and len(t["bo_qua"]) == 3
    assert all(b["nhan"] not in T.TRANG_THAI for b in t["box"])
    with pytest.raises(T.TaxonomyError):
        T.chieu({"trang_thai": "other"}, hs)                                           # "other" khong phai trang thai luu


# ---------------------------------------------------------------- N9 CVAT
def test_n9_cvat_co_other(hs):
    ls = T.cvat_labels(hs)
    assert [l["name"] for l in ls] == T.lop_hien_thi(hs) + ["other", "not_defect"]
    other = next(l for l in ls if l["name"] == "other")["attributes"][0]
    assert other["values"] == [C.CHUA_CHON, "uncertain", "out_of_scope", "other_defect"] and other["default_value"] == C.CHUA_CHON


def test_n9_cvat_bo_lop(tmp_path, cat):
    assert "broken strand" not in [l["name"] for l in T.cvat_labels(_ho_so(tmp_path, cat, bat=[2, 3, 4, 5, 6, 7]))]


# ---------------------------------------------------------------- N10 prompt theo ho so
def test_n10_prompt_m1_ho_so(tmp_path, cat, hs):
    pj = declare.load_project()
    m, sc = declare.tao_m1_ho_so(pj["tu_dien"], hs)
    assert sc["properties"]["label"]["enum"] == T.lop_hien_thi(hs) + ["uncertain", "out_of_scope", "not_defect"]
    assert not any(c.lower() in m["system"].lower() for c in declare.CAU_CAM) and m["user"].count("{image_id}") == 1
    oid = leak_guard.opaque_image_id("a" * 64)
    req = leak_guard.build_request_nhieu(m, [(oid, b"x"), (leak_guard.opaque_image_id("b" * 64), b"y")], pj["versions"]["m1"])
    leak_guard.check_request(req)
    h = _ho_so(tmp_path, cat, bat=[2, 3, 4, 5, 6, 7], anh_xa={4: "surface_damage", 5: "surface_damage"})
    m2, sc2 = declare.tao_m1_ho_so(pj["tu_dien"], h)
    assert "broken strand" not in sc2["properties"]["label"]["enum"] and "surface_damage" in sc2["properties"]["label"]["enum"]
    assert m2["sha256"] != m["sha256"]


def test_n10_prompt_goc_khong_doi():
    """M1 goc (EXP-017 da dung) giu nguyen — ho so moi khong ghi de tep prompt."""
    pj = declare.load_project()
    assert pj["schemas"]["m1"]["properties"]["label"]["enum"][-1] == "uncertain"


# ---------------------------------------------------------------- N11 tuong thich ho so
def test_n11_model_ho_so_lech_bi_tu_choi(tmp_path, cat, hs):
    T.kiem_tuong_thich(T.version_info(hs), hs)
    h2 = _ho_so(tmp_path, cat, bat=[2, 3, 4, 5, 6, 7])
    with pytest.raises(T.TaxonomyError, match="khong dung"):
        T.kiem_tuong_thich(T.version_info(hs), h2)
    with pytest.raises(T.TaxonomyError):
        T.kiem_tuong_thich({}, hs)


# ---------------------------------------------------------------- ho so sai
@pytest.mark.parametrize("kw, loi", [({"bat": []}, ">= 1"), ({"bat": [1, 1]}, ">= 1"), ({"bat": [99]}, "la"), ({"goi_id": "boiler"}, "sai goi"),
                                     ({"anh_xa": {1: "x"}, "bat": [2]}, "khong bat")])
def test_ho_so_sai(tmp_path, cat, kw, loi):
    with pytest.raises(T.TaxonomyError, match=loi):
        _ho_so(tmp_path, cat, **kw)
