"""ALN-FID-007 v1.1 — bộ lớp 7 lớp Hydro (§3.1, §3.3, §3.4; tiêu chí §4 T1–T7, T12a; canary §5).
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


def test_validator_bat_dinh(tax):
    assert C.validate_annotation({"bat_dinh": True, "uncertainty_reason": "khong_chac_lop"}, tax) == "bat_dinh"
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation({"bat_dinh": True}, tax)                     # canary 16: không lý do → chặn
    with pytest.raises(C.TaxonomyError):
        C.validate_annotation({"bat_dinh": True, "uncertainty_reason": "x", "muc": "light"}, tax)   # không có mức giả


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
