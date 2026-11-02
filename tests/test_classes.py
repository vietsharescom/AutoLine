"""ALN-FID-007 v1.4 — bộ lớp 7 lớp Hydro (§3.1, §3.2 D1b, §3.3, §3.4; tiêu chí §4 T1–T7, T12a; canary §5 + v1.3 (a)–(i)).
Test hợp đồng luôn chạy (không cần data/raw); kiểm nguồn bỏ qua khi không có dữ liệu (AIMS §11c M6). T8 round-trip CVAT: chạy tay (ALN-043)."""
import copy
import hashlib
from pathlib import Path

import pytest
import yaml

from autoline import classes as C

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "cableinspect_ad"

# Bảng S1 nguyên văn (ALN-REF-007 §3.1, FID-007 §3.1) — thước so, không lấy từ code
S1 = {"broken strand": ["partial", "complete", "extracted"], "welded strand": ["superficial", "partial", "deep"],
      "bent strand": ["light", "important"], "long scratch": ["light", "important"], "crushed": ["light", "important"],
      "spaced strand": ["light", "important"], "deposit": ["light", "important"]}
IDS = {"broken strand": 1, "welded strand": 2, "bent strand": 3, "long scratch": 4, "crushed": 5, "spaced strand": 6, "deposit": 7}


def _ghi(tmp_path, man, proj_extra=None, sha=None):
    m = tmp_path / "m.yaml"
    m.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False), encoding="utf-8")
    pj = {"project_id": "autoline", "taxonomy": {"taxonomy_id": man.get("taxonomy_id"), "taxonomy_version": man.get("taxonomy_version"),
                                                 "manifest_path": str(m), "manifest_sha256": sha or hashlib.sha256(m.read_bytes()).hexdigest()}}
    pj["taxonomy"].update(proj_extra or {})
    p = tmp_path / "p.yaml"
    p.write_text(yaml.safe_dump(pj, allow_unicode=True), encoding="utf-8")
    return m, p


def _man():
    return yaml.safe_load(C.MANIFEST.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def tax():
    return C.load()


# ---- T1, T2, T3, T7: hợp đồng ----
def test_T1_T2_T7_dung_7_lop_16_cap(tax):
    assert {c["name"]: c["muc"] for c in tax["classes"]} == S1
    assert {c["name"]: c["class_id"] for c in tax["classes"]} == IDS
    assert all(c["class_id"] == c["hydro_class_id"] for c in tax["classes"])
    assert sum(len(v) for v in S1.values()) == 16
    assert C.class_id("spaced strand", tax) == 6
    with pytest.raises(C.TaxonomyError):
        C.class_id("Spaced strand", tax)                                   # ánh xạ theo tên đúng, không đoán


def test_T12_thong_tin_phien_ban(tax):
    v = C.version_info(tax)
    assert v["taxonomy_id"] == "ALN-HYDRO-7" and v["taxonomy_version"] and v["annotation_policy_version"]
    assert v["manifest_sha256"] == hashlib.sha256(C.MANIFEST.read_bytes()).hexdigest()


@pytest.mark.skipif(not (RAW / "cable_1.json").exists(), reason="không có data/raw (laptop) — chỉ chạy test hợp đồng")
def test_T1_kiem_nguon(tax):
    r = C.check_source(tax, [RAW / f"cable_{n}.json" for n in (1, 2, 3)])
    assert r["so_tep"] == 3 and r["cap_lop_muc"] == 16 and r["box_thieu_muc"] == 0


# ---- canary manifest (§5: 1, 2, 3, 4, 6, 7, T3) ----
@pytest.mark.parametrize("sua", ["them_lop_8", "Deposit", "thieu_extracted", "broken_superficial", "trung_id", "trung_ten", "other"])
def test_canary_manifest(tmp_path, sua):
    man = _man()
    cl = man["classes"]
    if sua == "them_lop_8":
        cl.append({"class_id": 8, "hydro_class_id": 8, "name": "overheating", "muc": ["light"]})
    elif sua == "Deposit":
        cl[6]["name"] = "Deposit"
    elif sua == "thieu_extracted":
        cl[0]["muc"] = ["partial", "complete"]
    elif sua == "broken_superficial":
        cl[0]["muc"] = cl[0]["muc"] + ["superficial"]
    elif sua == "trung_id":
        cl[1]["class_id"] = cl[1]["hydro_class_id"] = 1
    elif sua == "trung_ten":
        cl[1]["name"] = "broken strand"
    elif sua == "other":
        cl[6]["name"] = "other"
    m, p = _ghi(tmp_path, man)
    with pytest.raises(C.TaxonomyError):
        C.load(m, p)


def test_canary_17_project_chep_lop_hoac_sha_lech(tmp_path):
    m, p = _ghi(tmp_path, _man(), proj_extra={"classes": ["broken strand"]})
    with pytest.raises(C.TaxonomyError, match="chỉ trỏ"):
        C.load(m, p)
    m, p = _ghi(tmp_path, _man(), sha="0" * 64)
    with pytest.raises(C.TaxonomyError, match="sha"):
        C.load(m, p)


def test_ban_sao_dung_thi_qua(tmp_path):
    m, p = _ghi(tmp_path, _man())
    assert len(C.load(m, p)["classes"]) == 7


# ---- T5, T6, canary 5, 8, 9, 16: validator 3 loại annotation (§3.3) ----
def test_validator_box_chac(tax):
    assert C.validate_annotation({"lop": "broken strand", "muc": "extracted"}, tax) == "box_chac"
    for a in ({"lop": "broken strand"}, {"lop": "broken strand", "muc": C.CHUA_CHON}, {"lop": "broken strand", "muc": ""}):
        with pytest.raises(C.ChuaHoanTat):
            C.validate_annotation(a, tax)                                  # canary 8: thiếu mức → chặn "vẽ xong"
    for a in ({"lop": "broken strand", "muc": "superficial"}, {"lop": "welded strand", "muc": "light"}, {"lop": "deposit", "muc": "deep"}):
        with pytest.raises(C.TaxonomyError):
            C.validate_annotation(a, tax)                                  # canary 5, 9 / T6: mức sai lớp
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation({"lop": "mold", "muc": "light"}, tax)        # T3: ngoài 7 lớp


NGUOI = {"nguoi": "andy", "annotation_policy_version": "1"}             # uncertainty_source của người (D1b)
MAY = {"engine": "g5", "tu_dien_version": "0.2.1", "prompt_version": "p1", "model": "gpt"}


def _bd(utype, reason, source=NGUOI, **kw):
    return {"bat_dinh": True, "uncertainty_type": utype, "uncertainty_reason": reason, "uncertainty_source": source, **kw}


def test_validator_bat_dinh(tax):
    # v1.4 D1b: vùng bất định phải mang đủ 3 trường (canary c) — bản v1.1 chỉ có uncertainty_reason
    assert C.validate_annotation(_bd("nguoi_duyet", "khong_chac_lop"), tax) == "bat_dinh"
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation({"bat_dinh": True}, tax)                     # canary 16: không lý do → chặn
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation(_bd("nguoi_duyet", "khong_chac_lop", muc="light"), tax)   # không có mức giả


# ---- D1b (FID-007 v1.4): 4 loại bất định, mã đóng, nguồn tạo; canary §5 (a)–(i) ----
D1B = {"nguoi_duyet": {"khong_chac_lop", "khong_chac_co_loi", "khong_do_duoc", "dung_ranh_gioi", "dinh_tinh_khong_ro"},
       "may": {"khong_dau_hieu", "thieu_thong_tin", "thuoc_tinh_xung_dot", "tu_dien_phu_quyet", "phieu_lech", "phu_dinh"},
       "chua_co_luat": {"luat_cap_chua_co"},
       "ngoai_pham_vi": {"ngoai_7_lop", "khong_phai_loi"}}                 # bảng D1b — thước so, chép tay từ FID


def test_D1b_bang_ma_dong():
    assert {k: set(v) for k, v in C.UNCERTAINTY.items()} == D1B


@pytest.mark.parametrize("utype,reason", [(t, r) for t, rs in sorted(D1B.items()) for r in sorted(rs)])
def test_D1b_moi_ma_hop_le_dung_loai(tax, utype, reason):
    src = NGUOI if utype == "nguoi_duyet" else MAY
    assert C.validate_annotation(_bd(utype, reason, src), tax) == "bat_dinh"   # canary f: 5 mã cũ vẫn hợp lệ với nguoi_duyet


@pytest.mark.parametrize("a", [
    _bd("nguoi_duyet", "anh_mo"),                                          # (a) mã lạ
    _bd("may", "khong_chac_lop", MAY),                                     # (a) mã người dưới loại máy
    _bd("nguoi_duyet", "phieu_lech"),                                      # (b) mã máy dưới loại người
    _bd("ngoai_pham_vi", "luat_cap_chua_co", MAY),                         # (b) sai loại
    _bd("loai_la", "khong_chac_lop"),                                      # loại lạ
    {"bat_dinh": True, "uncertainty_reason": "khong_chac_lop", "uncertainty_source": NGUOI},       # (c) thiếu type
    {"bat_dinh": True, "uncertainty_type": "nguoi_duyet", "uncertainty_reason": "khong_chac_lop"},  # (c) thiếu source
    _bd("nguoi_duyet", "khong_chac_lop", {}),                              # (c) source rỗng
    _bd("ngoai_pham_vi", "ngoai_7_lop", MAY, lop="deposit"),               # (d) ngoài phạm vi mang lớp
    _bd("ngoai_pham_vi", "khong_phai_loi", NGUOI, muc="light"),            # (d) ngoài phạm vi mang mức
])
def test_D1b_canary_a_b_c_d(tax, a):
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation(a, tax)


@pytest.mark.parametrize("utype,reason", [("nguoi_duyet", "khong_do_duoc"), ("may", "phieu_lech"),
                                          ("chua_co_luat", "luat_cap_chua_co"), ("ngoai_pham_vi", "ngoai_7_lop")])
def test_D1b_canary_e_khong_vao_train(tax, utype, reason):
    with pytest.raises(C.TaxonomyError):
        C.to_target(_bd(utype, reason, MAY, bbox=[1, 2, 3, 4]), tax)


def test_D1b_canary_h_giu_rieng_2_ma_ngoai_pham_vi(tax):
    anh = [{"lop": "deposit", "muc": "light", "bbox": [0, 0, 5, 5]},
           _bd("ngoai_pham_vi", "ngoai_7_lop", MAY, bbox=[10, 10, 20, 20]),
           _bd("ngoai_pham_vi", "khong_phai_loi", NGUOI, bbox=[30, 30, 40, 40]),
           _bd("nguoi_duyet", "khong_chac_lop", bbox=[50, 50, 60, 60])]
    for a in anh[1:]:                                                      # export: bản ghi chuẩn giữ nguyên mã
        r = C.canonical_record(a, tax)
        assert (r["uncertainty_type"], r["uncertainty_reason"]) == (a["uncertainty_type"], a["uncertainty_reason"])
    t = C.target_anh(anh, tax)
    assert t["targets"] == [{"class_id": 7, "bbox": [0, 0, 5, 5]}]
    assert [(v["uncertainty_type"], v["uncertainty_reason"], v["bbox"]) for v in t["vung_loai_tru"]] == [
        ("ngoai_pham_vi", "ngoai_7_lop", [10, 10, 20, 20]), ("ngoai_pham_vi", "khong_phai_loi", [30, 30, 40, 40]),
        ("nguoi_duyet", "khong_chac_lop", [50, 50, 60, 60])]
    assert set(t) == {"targets", "vung_loai_tru"}                          # không trường "ảnh sạch" / "nền": FID-002 quyết


def _rec_g5(**kw):
    r = {"status": "uncertain", "suggested_class": None, "uncertainty_type": "chua_co_luat",
         "uncertainty_reason": "luat_cap_chua_co", "uncertainty_source": dict(MAY), "votes": {"T1": "yes"}}
    r.update(kw)
    return r


def test_D1b_canary_i_nguoi_chot_khong_ghi_de_de_xuat_may(tax):
    g5 = _rec_g5()
    dx = C.de_xuat_may(g5)
    assert dx == {"uncertainty_type": "chua_co_luat", "uncertainty_reason": "luat_cap_chua_co",
                  "uncertainty_source": MAY, "suggested_class": None}
    goc = copy.deepcopy(dx)
    for qd in ({"lop": "spaced strand", "muc": "important"}, _bd("nguoi_duyet", "khong_chac_lop")):
        rec = C.chot_nguoi(dx, qd, tax)
        assert rec["de_xuat_may"] == goc and rec["quyet_dinh_nguoi"] == qd
        rec["quyet_dinh_nguoi"]["x"] = 1
        rec["de_xuat_may"]["uncertainty_source"]["model"] = "sua"
        assert dx == goc and qd.get("x") is None                                                   # bản ghi không dùng chung đối tượng với đề xuất
        assert C.validate_ban_ghi_duyet(rec, tax) in ("box_chac", "bat_dinh")
    g5["uncertainty_source"]["model"] = "doi"                               # sửa bản g5 sau đó không lan sang đề xuất đã chép
    assert dx == goc


@pytest.mark.parametrize("qd", [_bd("may", "phieu_lech", MAY), _bd("chua_co_luat", "luat_cap_chua_co", MAY)])
def test_D1b_luat_1_nguoi_khong_chep_ma_may(tax, qd):
    with pytest.raises(C.TaxonomyError):
        C.chot_nguoi(C.de_xuat_may(_rec_g5()), qd, tax)


def test_D1b_nguoi_duoc_ghi_ngoai_pham_vi(tax):
    rec = C.chot_nguoi(C.de_xuat_may(_rec_g5()), _bd("ngoai_pham_vi", "khong_phai_loi"), tax)   # A2: người tạo được
    assert C.validate_ban_ghi_duyet(rec, tax) == "bat_dinh"


@pytest.mark.parametrize("dx", [
    {"uncertainty_type": "nguoi_duyet", "uncertainty_reason": "khong_chac_lop", "uncertainty_source": MAY, "suggested_class": None},
    {"uncertainty_type": "may", "uncertainty_reason": "phieu_lech", "uncertainty_source": None, "suggested_class": None},
    {"uncertainty_type": None, "uncertainty_reason": None, "uncertainty_source": None, "suggested_class": "mold"},
    {"uncertainty_type": None, "uncertainty_reason": None, "uncertainty_source": None, "suggested_class": None},
    {"uncertainty_type": "may", "uncertainty_reason": "phieu_lech", "uncertainty_source": MAY},
])
def test_D1b_de_xuat_may_sai_bi_chan(tax, dx):
    with pytest.raises(C.TaxonomyError):
        C.chot_nguoi(dx, {"lop": "deposit", "muc": "light"}, tax)


def test_D1b_de_xuat_may_goi_ten_lop(tax):
    dx = C.de_xuat_may(_rec_g5(status="suggested", suggested_class="bent strand", uncertainty_type=None,
                               uncertainty_reason=None, uncertainty_source=None))
    rec = C.chot_nguoi(dx, {"lop": "spaced strand", "muc": "light"}, tax)
    assert rec["de_xuat_may"]["suggested_class"] == "bent strand" and C.validate_ban_ghi_duyet(rec, tax) == "box_chac"


def test_D1b_ma_g5_nam_trong_bang_dong():
    """Mã engine g5 (FID-014) sinh ra phải thuộc bảng D1b, đúng loại — chống trôi giữa 2 module."""
    import re
    src = (ROOT / "src" / "autoline" / "g5.py").read_text(encoding="utf-8")
    cap = set()
    for t, duoi in re.findall(r'_KQ\("\w+", "(\w+)", (.+)\)', src):          # đuôi có thể là "a" hoặc "a" if x else "b"
        cap |= {(t, r) for r in re.findall(r'"(\w+)"', duoi)}
    assert len(cap) == 9 and all(r in C.UNCERTAINTY.get(t, ()) for t, r in cap), cap
    assert all(t != "nguoi_duyet" for t, _ in cap)


# ---- T4: cấu hình CVAT sinh bằng code ----
def test_T4_cvat(tax):
    labels = C.cvat_labels(tax)
    assert [l["name"] for l in labels] == list(IDS)
    for l in labels:
        assert l["type"] == "rectangle" and len(l["attributes"]) == 1
        a = l["attributes"][0]
        assert a["name"] == "muc" and a["input_type"] == "select" and a["mutable"] is True
        assert a["default_value"] == C.CHUA_CHON and a["values"] == [C.CHUA_CHON] + S1[l["name"]]   # không mặc định mức thật


# ---- T12a + canary 13: export phải mang phiên bản + hash ----
def test_T12a_export(tax):
    meta = C.version_info(tax)
    C.check_export(dict(meta), tax)
    for k in meta:
        bad = dict(meta)
        bad.pop(k)
        with pytest.raises(C.TaxonomyError):
            C.check_export(bad, tax)
    with pytest.raises(C.TaxonomyError):
        C.check_export({**meta, "manifest_sha256": "0" * 64}, tax)


# ---- §3.4 bốn tầng mức + canary 10, 11, 12, 14, 15 ----
def test_bon_tang_muc(tax):
    rec = C.canonical_record({"lop": "crushed", "muc": "important", "bbox": [1, 2, 3, 4]}, tax)
    assert rec["muc"] == "important" and rec["class_id"] == 5               # canary 11 / 12: bản ghi chuẩn giữ mức
    t = C.to_target(rec, tax)
    assert t == {"class_id": 5, "bbox": [1, 2, 3, 4]} and "muc" not in t   # canary 10: target bỏ mức
    with pytest.raises(C.ChuaHoanTat):
        C.canonical_record({"lop": "crushed", "bbox": [1, 2, 3, 4]}, tax)  # canary 14: không tự gán mức mặc định
    with pytest.raises(C.TaxonomyError):
        C.to_target({"bat_dinh": True, "uncertainty_reason": "anh_mo", "bbox": [1, 2, 3, 4]}, tax)   # canary 15


def test_khong_sua_dau_vao(tax):
    a = {"lop": "deposit", "muc": "light", "bbox": [0, 0, 1, 1]}
    b = copy.deepcopy(a)
    C.to_target(C.canonical_record(a, tax), tax)
    assert a == b


def _tinh_lai_sha(man):
    """Giả lập người sửa manifest + tính lại sha cho khớp — các luật còn lại vẫn phải chặn."""
    man["categories_sha256"] = C.canonical_sha(C.categories_of(man["classes"]))
    man["levels_sha256"] = C.levels_sha(man["classes"])
    return man


@pytest.mark.parametrize("sua", ["them_lop_8", "other", "doi_ten_giu_muc"])
def test_canary_rieng_tung_luat(tmp_path, sua):
    man = _man()
    cl = man["classes"]
    if sua == "them_lop_8":                                               # chỉ luật "đúng 7 lớp" chặn
        cl.append({"class_id": 8, "hydro_class_id": 8, "name": "frayed", "muc": ["light"]})
        _tinh_lai_sha(man)
    elif sua == "other":                                                  # chỉ luật "lớp cấm" (QĐ 18) chặn
        cl[6]["name"] = "other"
        _tinh_lai_sha(man)
    else:                                                                 # chỉ luật sha categories chặn (mức giữ nguyên tên khoá)
        man["levels_sha256"] = C.levels_sha([{**c, "name": "Deposit" if c["name"] == "deposit" else c["name"]} for c in cl])
        cl[6]["name"] = "Deposit"
    m, p = _ghi(tmp_path, man)
    with pytest.raises(C.TaxonomyError):
        C.load(m, p)
