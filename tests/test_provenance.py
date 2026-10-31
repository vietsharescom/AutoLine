"""ALN-FID-005 v1.3 §5 canary 005.P1–P12 — provenance 2 tang: SCHEMA_VALID · LINEAGE_VERIFIED (dot 3a-2)."""
import copy
import json

import pytest

from autoline import leak_guard, provenance as P

LIC = {"ds": ["ALN-DS-002"], "dong_srs015": "Ảnh + nhãn Hydro CableInspect-AD"}


def goc(**kw):
    return {"kind": "split", "created_at": "2026-10-31T00:00:00+00:00", "git_sha": "abc", "video_scope": ["Cable_1"], "taxonomy_version": "t1",
            "annotation_policy_version": "a1", "licence": copy.deepcopy(LIC), "manifest_sha256": "m", "seed": 7, "file_sha256": "f", "n_items": 3, "n_blocks": 1, **kw}


def mo_hinh(**kw):
    return {"kind": "model", "created_at": "2026-10-31T00:00:00+00:00", "git_sha": "abc", "video_scope": ["v"], "taxonomy_version": "t1",
            "annotation_policy_version": "a1", "licence": copy.deepcopy(LIC), "model_id": "m1", "weights_sha256": "w", "detector_version": "d", "train_images": 5,
            "train_videos": 1, "train_blocks": 1, "experiment_config_hash": "c", "anchor_set_version": "a", "checkpoint": "last", "checkpoint_history": ["last"],
            "n_negative": 0, "selection_source_counts": {"x": 1}, "eval_reads": 0, **kw}


def artefact(tmp_path, **kw):
    """Model + config + cha that tren dia; provenance tro bang duong dan tuong doi."""
    d = tmp_path / "art"
    d.mkdir()
    (d / "last.ckpt").write_bytes(b"trong so")
    (d / "config.yaml").write_bytes(b"lr: 1")
    (tmp_path / "cha.ckpt").write_bytes(b"cha")
    p = mo_hinh(weights_sha256=leak_guard.sha256_bytes(b"trong so"), experiment_config_hash=leak_guard.sha256_bytes(b"lr: 1"),
                paths={"weights_sha256": "art/last.ckpt", "experiment_config_hash": "art/config.yaml"},
                parents=[{"path": "cha.ckpt", "sha256": leak_guard.sha256_bytes(b"cha")}], **kw)
    return P.write(d / "provenance.json", p), p


# ---------------------------------------------------------------- P1–P5 tang SCHEMA_VALID
@pytest.mark.parametrize("truong", P.COMMON)
@pytest.mark.parametrize("gia_tri", [None, "", []])
def test_t005_P1_thieu_truong_common(truong, gia_tri):
    p = goc()
    p[truong] = gia_tri
    with pytest.raises(P.ProvenanceError):
        P.validate(p)


@pytest.mark.parametrize("truong", P.COMMON)
def test_t005_P1_khong_co_khoa(truong):
    p = goc()
    del p[truong]
    with pytest.raises(P.ProvenanceError):
        P.validate(p)


def test_t005_P1_common_du_truong_moi():
    assert set(P.COMMON) == {"kind", "created_at", "git_sha", "video_scope", "taxonomy_version", "annotation_policy_version", "licence"}


def test_t005_P1_hop_le_va_khong_am_0_la_gia_tri():
    assert P.validate(goc())["kind"] == "split"
    assert P.validate(mo_hinh(n_negative=0))["n_negative"] == 0


@pytest.mark.parametrize("sai", [None, "CC BY 4.0", {"ds": [], "dong_srs015": "x"}, {"ds": ["ALN-DS-002"]}, {"ds": ["DS-002"], "dong_srs015": "x"}, {"ds": "ALN-DS-002", "dong_srs015": "x"}])
def test_t005_P2_licence_tu_khai(sai):
    with pytest.raises(P.ProvenanceError, match="licence"):
        P.validate(goc(licence=sai))


@pytest.mark.parametrize("truong", ["taxonomy_version", "annotation_policy_version"])
def test_t005_P3_thieu_version(truong):
    p = goc()
    del p[truong]
    with pytest.raises(P.ProvenanceError, match=truong):
        P.validate(p)


def test_t005_P3_bo_truong_cu():
    assert "ontology_version" not in P.COMMON
    assert not any("ontology16_status" in v for v in P.REQUIRED.values())


def test_t005_P4_kind_la():
    with pytest.raises(P.ProvenanceError, match="kind"):
        P.validate(goc(kind="cache"))


def test_t005_P5_load_sai_loai(tmp_path):
    p = P.write(tmp_path / "provenance.json", goc())
    assert P.load(p, "split")["kind"] == "split"
    with pytest.raises(P.ProvenanceError, match="kind"):
        P.load(p, "model")


def test_t005_write_khong_ghi_khi_sai_schema(tmp_path):
    with pytest.raises(P.ProvenanceError):
        P.write(tmp_path / "provenance.json", goc(seed=None))
    assert not (tmp_path / "provenance.json").exists()


# ---------------------------------------------------------------- tang LINEAGE_VERIFIED
def test_t005_lineage_dung_du(tmp_path):
    p, _ = artefact(tmp_path)
    kq = P.verify_lineage(p, base=tmp_path)
    assert kq["status"] == P.LINEAGE_VERIFIED and kq["problems"] == []
    assert kq["deep_lineage"] == "NOT_CHECKED"          # LINEAGE_VERIFIED khong phai "khong the ro gold"
    assert P.require_lineage(p, base=tmp_path)["status"] == P.LINEAGE_VERIFIED


def test_t005_P6_hash_dung_dinh_dang_sai_tep(tmp_path):
    p, doc = artefact(tmp_path)
    doc["weights_sha256"] = "0" * 64
    P.write(p, doc)
    kq = P.verify_lineage(p, base=tmp_path)
    assert kq["status"] == P.SCHEMA_VALID and any("weights_sha256" in x for x in kq["problems"])
    with pytest.raises(P.ProvenanceError):
        P.require_lineage(p, base=tmp_path)


@pytest.mark.parametrize("sua,moi", [("art/last.ckpt", b"khac"), ("art/config.yaml", b"lr: 2")])
def test_t005_P6_tep_that_doi(tmp_path, sua, moi):
    p, _ = artefact(tmp_path)
    (tmp_path / sua).write_bytes(moi)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.SCHEMA_VALID


def test_t005_P6_truong_hash_khong_tro_tep(tmp_path):
    """Khai hash ma khong chi tep de kiem: khong duoc coi la da kiem."""
    p, doc = artefact(tmp_path)
    del doc["paths"]["experiment_config_hash"]
    P.write(p, doc)
    kq = P.verify_lineage(p, base=tmp_path)
    assert kq["status"] == P.SCHEMA_VALID and any("experiment_config_hash" in x for x in kq["problems"])


def test_t005_P6_khong_khai_truong_cha(tmp_path):
    p, doc = artefact(tmp_path)
    del doc["parents"]
    P.write(p, doc)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.SCHEMA_VALID


def test_t005_P6_goc_khong_cha_khai_ro(tmp_path):
    p, doc = artefact(tmp_path)
    doc["parents"] = []
    P.write(p, doc)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.LINEAGE_VERIFIED


@pytest.mark.parametrize("duong", ["../ngoai.bin", "C:/x/y.bin", "/x/y.bin"])
def test_t005_P6_duong_dan_thoat_vung(tmp_path, duong):
    p, doc = artefact(tmp_path)
    doc["paths"]["weights_sha256"] = duong
    P.write(p, doc)
    kq = P.verify_lineage(p, base=tmp_path)
    assert kq["status"] == P.SCHEMA_VALID and any("ngoai" in x for x in kq["problems"])


def test_t005_P7_khong_co_provenance(tmp_path):
    (tmp_path / "last.ckpt").write_bytes(b"x")
    with pytest.raises(P.ProvenanceError, match="provenance"):
        P.verify_lineage(tmp_path / "provenance.json", base=tmp_path)
    with pytest.raises(P.ProvenanceError, match="provenance"):
        P.artifact_provenance(tmp_path / "last.ckpt")


def test_t005_P7_co_provenance_canh_artefact(tmp_path):
    p, _ = artefact(tmp_path)
    assert P.artifact_provenance(p.parent / "last.ckpt") == p


def test_t005_P7_json_hong_la_tu_choi(tmp_path):
    (tmp_path / "provenance.json").write_text("{", encoding="utf-8")
    with pytest.raises(P.ProvenanceError):
        P.verify_lineage(tmp_path / "provenance.json", base=tmp_path)


def test_t005_P8_cha_khong_ton_tai(tmp_path):
    p, _ = artefact(tmp_path)
    (tmp_path / "cha.ckpt").unlink()
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.SCHEMA_VALID
    with pytest.raises(P.ProvenanceError, match="cha"):
        P.require_lineage(p, base=tmp_path)


def test_t005_P9_hash_cha_khai_sai(tmp_path):
    p, doc = artefact(tmp_path)
    doc["parents"][0]["sha256"] = "0" * 64
    P.write(p, doc)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.SCHEMA_VALID


def test_t005_P10_cha_doi_sau_khi_tao_con(tmp_path):
    p, _ = artefact(tmp_path)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.LINEAGE_VERIFIED
    (tmp_path / "cha.ckpt").write_bytes(b"cha da doi")
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.SCHEMA_VALID


def test_t005_P11_cau_hinh_bi_thay_sau_khi_kiem(tmp_path):
    p, doc = artefact(tmp_path)
    assert P.verify_lineage(p, base=tmp_path)["status"] == P.LINEAGE_VERIFIED
    (tmp_path / "art" / "config.yaml").write_bytes(b"lr: 9")
    with pytest.raises(P.ProvenanceError, match="sha"):
        P.read_verified(tmp_path / "art" / "config.yaml", doc["experiment_config_hash"])


def test_t005_P11_dung_byte_da_bam(tmp_path):
    f = tmp_path / "c.yaml"
    f.write_bytes(b"lr: 1")
    assert P.read_verified(f, leak_guard.sha256_bytes(b"lr: 1")) == b"lr: 1"


def test_t005_P11_thieu_tep(tmp_path):
    with pytest.raises(P.ProvenanceError):
        P.read_verified(tmp_path / "khong", "0")


def test_t005_P12_ma_ds_khong_co_trong_kho():
    with pytest.raises(P.ProvenanceError, match="ALN-DS-099"):
        P.check_licence({"ds": ["ALN-DS-099"], "dong_srs015": LIC["dong_srs015"]})


def test_t005_P12_dong_khong_co_trong_bang_srs():
    with pytest.raises(P.ProvenanceError, match="SRS-DATA-015"):
        P.check_licence({"ds": ["ALN-DS-002"], "dong_srs015": "Licence tu nghi"})


def test_t005_P12_khop_that():
    assert P.check_licence(LIC) == LIC


def test_t005_P12_vao_lineage(tmp_path):
    p, doc = artefact(tmp_path)
    doc["licence"]["ds"] = ["ALN-DS-099"]
    P.write(p, doc)
    kq = P.verify_lineage(p, base=tmp_path)
    assert kq["status"] == P.SCHEMA_VALID and any("ALN-DS-099" in x for x in kq["problems"])


def test_t005_tep_viet_json_doc_lai_duoc(tmp_path):
    p = P.write(tmp_path / "a" / "provenance.json", goc())
    assert json.loads(p.read_text(encoding="utf-8"))["seed"] == 7
