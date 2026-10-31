"""ALN-FID-005 v1.3 §5 canary 005.MF1–MF14 — manifest anh khach (dot 3a-2). Du lieu dung tay, ket qua tinh tay."""
import io
import json
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image

from autoline import leak_guard, manifest as M

ROOT = Path(__file__).resolve().parents[1]
REG = {"gold": {"new_inspection_09"}, "quarantined": {"old_old_defect_folder"}}
TEN_A = "val_anomaly_new_inspection_04_unspecified_f00004393_000744.jpg"
TEN_B = "val_normal_new_inspection_09_unspecified_f00010222_000163.jpg"


def anh(mau=(10, 20, 30), co=(16, 8)):
    b = io.BytesIO()
    Image.new("RGB", co, mau).save(b, "PNG")
    return b.getvalue()


def thu_muc(tmp_path, ten=(TEN_A,), bytes_=None):
    src = tmp_path / "src"
    (src / "anomaly").mkdir(parents=True)
    for i, t in enumerate(ten):
        (src / "anomaly" / t).write_bytes(bytes_ or anh((10 + i, 20, 30)))
    return src


def dung(src, **kw):
    kw = {"dataset_id": "ALN-DS-003", "usage": ["reference"], "role": "reference", "registry": REG, **kw}
    return M.build(src, **kw)


def rec(ten, run="inspection_1", label="anomaly", frame=0, **kw):
    return {"image_id": ten, "run": run, "label": label, "frame": frame, "source": "new_inspection", **kw}


# ---------------------------------------------------------------- MF1 ten tep
def test_t005_MF1_parse_dung_mau():
    r = M.parse_name(Path(TEN_A).stem)
    assert (r["label"], r["source"], r["run"], r["frame"], r["idx"]) == ("anomaly", "new_inspection", "inspection_04", 4393, 744)


def test_t005_MF1_ten_la_ghi_ro_khong_gan_nhom_im_lang(tmp_path):
    src = thu_muc(tmp_path, ("ten_la.jpg",))
    doc = dung(src)
    r = doc["records"][0]
    assert r["source"] == "unparsed" and r["linevue_cluster_id"] is None and r["independence_status"] == "unparsed"
    assert doc["summary"]["unparsed"] == 1 and doc["summary"]["unparsed_images"] == ["ten_la"]


# ---------------------------------------------------------------- MF2, MF3 tep doi / thua / thieu
def test_t005_MF2_sua_mot_byte_bi_tu_choi(tmp_path):
    src = thu_muc(tmp_path)
    doc = dung(src)
    f = src / "anomaly" / TEN_A
    b = bytearray(f.read_bytes())
    b[-1] ^= 1
    f.write_bytes(bytes(b))
    assert M.compare_disk(doc, src)["changed"] == [f"anomaly/{TEN_A}"]
    with pytest.raises(M.ManifestError, match="changed"):
        M.require_disk(doc, src)


def test_t005_MF3_thua_thieu_dung_so(tmp_path):
    src = thu_muc(tmp_path, (TEN_A, TEN_B, "x.jpg"))
    doc = dung(src)
    (src / "anomaly" / TEN_A).unlink()
    (src / "anomaly" / "moi1.jpg").write_bytes(anh())
    (src / "anomaly" / "moi2.jpg").write_bytes(anh())
    d = M.compare_disk(doc, src)
    assert d["missing"] == [f"anomaly/{TEN_A}"] and d["extra"] == ["anomaly/moi1.jpg", "anomaly/moi2.jpg"] and d["changed"] == []
    assert (d["n_missing"], d["n_extra"], d["n_changed"]) == (1, 2, 0)


def test_t005_MF3_khop_thi_khong_loi(tmp_path):
    src = thu_muc(tmp_path)
    doc = dung(src)
    assert M.require_disk(doc, src)["n_changed"] == 0


# ---------------------------------------------------------------- MF4, MF5, MF9 usage / vai tro
def test_t005_MF4_gold_kem_train_candidate(tmp_path):
    with pytest.raises(M.ManifestError, match="train_candidate"):
        dung(thu_muc(tmp_path), usage=["gold", "train_candidate"])


def test_t005_MF4_train_candidate_tren_video_gold(tmp_path):
    with pytest.raises(M.ManifestError, match="new_inspection_09"):
        dung(thu_muc(tmp_path, (TEN_B,)), usage=["train_candidate"])


@pytest.mark.parametrize("usage", [["usage.train"], ["development"], [], "reference", ["reference", "x"]])
def test_t005_MF5_usage_ngoai_danh_sach(tmp_path, usage):
    with pytest.raises(M.ManifestError, match="usage"):
        dung(thu_muc(tmp_path), usage=usage)


def test_t005_MF5_du_5_gia_tri_chuan():
    assert M.USAGE == ("define_class", "gold", "train_candidate", "eval_only", "reference")


def test_t005_MF9_vai_tro_development_tren_video_gold(tmp_path):
    with pytest.raises(M.ManifestError, match="new_inspection_09"):
        dung(thu_muc(tmp_path, (TEN_B,)), role="development")


def test_t005_MF9_vai_tro_la(tmp_path):
    with pytest.raises(M.ManifestError, match="role"):
        dung(thu_muc(tmp_path), role="train")


def test_t005_MF9_video_lay_tu_ten_tep_khong_tu_khai(tmp_path):
    """Video gold doi chieu so that cua leak_guard: dung registry mac dinh."""
    src = thu_muc(tmp_path, (TEN_B,))
    with pytest.raises(M.ManifestError, match="new_inspection_09"):
        M.build(src, dataset_id="ALN-DS-003", usage=["reference"], role="development")


def test_t005_MF9_khong_phai_gold_thi_qua(tmp_path):
    doc = dung(thu_muc(tmp_path), role="development", usage=["train_candidate"])
    assert doc["records"][0]["source_video"] == "new_inspection_04" and doc["usage"] == ["train_candidate"] and doc["role"] == "development"


# ---------------------------------------------------------------- MF6 giao thuc gom cum, khong dong physical_unit_id
@pytest.mark.parametrize("khung,so_cum", [(30, 1), (31, 2)])
def test_t005_MF6_khoang_cach(khung, so_cum):
    rows = [rec("a", frame=100, physical_unit_id="pu-a"), rec("b", frame=100 + khung, physical_unit_id="pu-b")]
    M.assign_linevue_clusters(rows)
    assert len({r["linevue_cluster_id"] for r in rows}) == so_cum
    assert [r["physical_unit_id"] for r in rows] == ["pu-a", "pu-b"]
    assert {r["independence_status"] for r in rows} == {"estimated"}


def test_t005_MF6_khong_tu_dat_physical_unit():
    rows = [rec("a")]
    M.assign_linevue_clusters(rows)
    assert "physical_unit_id" not in rows[0]


def test_t005_MF6_khac_nhan_anh_tach_cum():
    rows = [rec("a", label="anomaly"), rec("b", label="good")]
    M.assign_linevue_clusters(rows)
    assert rows[0]["linevue_cluster_id"] != rows[1]["linevue_cluster_id"]


def test_t005_MF6_khong_luot_khung_moi_anh_mot_cum():
    rows = [rec("a", run="", frame=None, source="old_defect_folder"), rec("b", run="", frame=None, source="old_defect_folder")]
    M.assign_linevue_clusters(rows)
    assert rows[0]["linevue_cluster_id"] != rows[1]["linevue_cluster_id"]
    assert {r["independence_status"] for r in rows} == {"unknown"}


def test_t005_MF6_build_physical_unit_de_trong(tmp_path):
    assert dung(thu_muc(tmp_path))["records"][0]["physical_unit_id"] is None


# ---------------------------------------------------------------- MF7 tat dinh
def test_t005_MF7_build_lai_cung_ket_qua(tmp_path):
    src = thu_muc(tmp_path, (TEN_A, TEN_B, "x.jpg"))
    a, b = M.write(tmp_path / "a.json", dung(src)), M.write(tmp_path / "b.json", dung(src))
    assert a.read_bytes() == b.read_bytes()


# ---------------------------------------------------------------- MF8, MF13, MF14 trung noi dung
def test_t005_MF8_cung_sha_khac_ten(tmp_path):
    src = thu_muc(tmp_path, ("a.jpg", "b.jpg"), anh())
    doc = dung(src)
    x, y = doc["records"]
    assert x["file_sha256"] == y["file_sha256"] and x["image_content_id"] == y["image_content_id"]
    assert doc["duplicates"] == [["a", "b"]] and x["physical_unit_id"] == y["physical_unit_id"] is None
    assert doc["summary"]["exact_duplicate_images"] == 1


def test_t005_MF8_khong_gop_physical_unit_da_co():
    rows = [{"image_id": "a", "image_content_id": "h", "physical_unit_id": "1"}, {"image_id": "b", "image_content_id": "h", "physical_unit_id": "2"}]
    assert M.exact_duplicates(rows) == [["a", "b"]]
    assert [r["physical_unit_id"] for r in rows] == ["1", "2"]


def test_t005_MF13_khac_byte_cung_pixel(tmp_path):
    im = Image.effect_noise((32, 32), 50).convert("RGB")
    a, b = io.BytesIO(), io.BytesIO()
    im.save(a, "PNG", compress_level=0)
    im.save(b, "PNG", compress_level=9)
    assert a.getvalue() != b.getvalue()
    src = thu_muc(tmp_path, ("a.jpg",), a.getvalue())
    (src / "anomaly" / "b.jpg").write_bytes(b.getvalue())
    x, y = dung(src)["records"]
    assert x["image_content_id"] == y["image_content_id"] and x["file_sha256"] != y["file_sha256"]


def test_t005_MF13_ham_dung_chung_leak_guard(tmp_path):
    src = thu_muc(tmp_path, ("a.jpg",))
    r = dung(src)["records"][0]
    assert r["image_content_id"] == leak_guard.canonical_pixels(Image.open(src / "anomaly" / "a.jpg"))[1]


def test_t005_MF14_doi_mot_pixel(tmp_path):
    im = Image.new("RGB", (8, 8), (1, 2, 3))
    a = io.BytesIO()
    im.save(a, "PNG")
    im.putpixel((3, 3), (1, 2, 4))
    b = io.BytesIO()
    im.save(b, "PNG")
    src = thu_muc(tmp_path, ("a.jpg",), a.getvalue())
    (src / "anomaly" / "b.jpg").write_bytes(b.getvalue())
    x, y = dung(src)["records"]
    assert x["image_content_id"] != y["image_content_id"]


# ---------------------------------------------------------------- MF10 ghi nguyen tu
def test_t005_MF10_loi_giua_chung_giu_tep_cu(tmp_path, monkeypatch):
    src = thu_muc(tmp_path)
    p = M.write(tmp_path / "m.json", dung(src))
    cu = p.read_bytes()

    def hong(a, b):
        raise OSError("dia day")
    monkeypatch.setattr(M.os, "replace", hong)
    with pytest.raises(OSError):
        M.write(p, dung(src, role="development"))
    assert p.read_bytes() == cu and [x.name for x in tmp_path.glob("*.tmp*")] == []


def test_t005_MF10_hai_tien_trinh(tmp_path):
    src = thu_muc(tmp_path, (TEN_A, "x.jpg"))
    out = tmp_path / "m.json"
    code = ("import sys; from autoline import manifest as M; "
            "d = M.build(sys.argv[1], dataset_id='ALN-DS-003', usage=['reference'], role='reference', registry={'gold': set(), 'quarantined': set()}); "
            "[M.write(sys.argv[2], d) for _ in range(20)]")
    env = {**__import__("os").environ, "PYTHONPATH": str(ROOT / "src")}
    ps = [subprocess.Popen([sys.executable, "-c", code, str(src), str(out)], env=env) for _ in range(2)]
    assert [p.wait(60) for p in ps] == [0, 0]
    assert M.load(out)["records_sha256"] and [x.name for x in tmp_path.glob("*.tmp*")] == []


# ---------------------------------------------------------------- MF11 doi giua quet va bam
def _sau_quet(monkeypatch, viec):
    goc = M._scan

    def boc(src):
        out = goc(src)
        viec()
        return out
    monkeypatch.setattr(M, "_scan", boc)


def test_t005_MF11_tep_bien_mat(tmp_path, monkeypatch):
    src = thu_muc(tmp_path)
    _sau_quet(monkeypatch, (src / "anomaly" / TEN_A).unlink)
    with pytest.raises(M.ManifestError, match="bien mat"):
        dung(src)


def test_t005_MF11_tep_doi_noi_dung(tmp_path, monkeypatch):
    src = thu_muc(tmp_path)
    f = src / "anomaly" / TEN_A
    _sau_quet(monkeypatch, lambda: f.write_bytes(anh((200, 0, 0), (32, 8))))
    with pytest.raises(M.ManifestError, match="doi giua"):
        dung(src)
    assert not list(tmp_path.glob("*.json"))


def test_t005_MF11_cung_co_khac_noi_dung(tmp_path, monkeypatch):
    """Cung so byte: chi mtime lo viec doi."""
    import os
    src = thu_muc(tmp_path)
    f = src / "anomaly" / TEN_A
    st = f.stat()

    def doi():
        b = bytearray(f.read_bytes())
        b[-1] ^= 1
        f.write_bytes(bytes(b))
        os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns + 10 ** 9))
    _sau_quet(monkeypatch, doi)
    with pytest.raises(M.ManifestError, match="doi giua"):
        dung(src)


def test_t005_MF11_bam_dung_byte_da_doc(tmp_path, monkeypatch):
    """Mot lan doc: vua bam vua giai ma cung byte; khong mo lai duong dan."""
    src = thu_muc(tmp_path)
    so_lan = []
    goc = M._read_once

    def dem(f, size, mtime):
        so_lan.append(f)
        return goc(f, size, mtime)
    monkeypatch.setattr(M, "_read_once", dem)
    monkeypatch.setattr(M.Image, "open", lambda fp, *a, **k: _mo(fp))
    r = dung(src)["records"][0]
    assert len(so_lan) == 1 and r["file_sha256"] == leak_guard.sha256_file(src / "anomaly" / TEN_A)


_goc_open = Image.open


def _mo(fp):
    assert isinstance(fp, io.BytesIO), "phai giai ma tu byte da doc"
    return _goc_open(fp)


# ---------------------------------------------------------------- MF12 manifest bi thay
def test_t005_MF12_tep_manifest_bi_thay(tmp_path):
    src = thu_muc(tmp_path)
    p = M.write(tmp_path / "m.json", dung(src))
    sha = leak_guard.sha256_file(p)
    assert M.load(p, sha)["dataset_id"] == "ALN-DS-003"
    M.write(p, dung(src, role="development"))
    with pytest.raises(M.ManifestError, match="sha"):
        M.load(p, sha)


def test_t005_MF12_sua_ban_ghi_bi_phat_hien(tmp_path):
    src = thu_muc(tmp_path)
    p = M.write(tmp_path / "m.json", dung(src))
    d = json.loads(p.read_text(encoding="utf-8"))
    d["records"][0]["usage"] = "x"
    p.write_text(json.dumps(d), encoding="utf-8")
    with pytest.raises(M.ManifestError, match="records"):
        M.load(p)


def test_t005_MF12_khong_co_tep(tmp_path):
    with pytest.raises(M.ManifestError):
        M.load(tmp_path / "khong.json")


# ---------------------------------------------------------------- noi voi leak_guard + khong chep phan FID-002
def test_t005_manifest_doc_duoc_boi_leak_guard(tmp_path):
    src = thu_muc(tmp_path, (TEN_A,))
    p = M.write(tmp_path / "m.json", dung(src))
    doc = leak_guard.load_manifest(p)
    assert doc["kind"] == "raw_inventory"
    assert leak_guard.source_videos(doc) == {"new_inspection_04"}
    r = doc["records"][0]
    assert r["source_file_sha256"] == r["file_sha256"] and r["canonical_pixel_sha256"] == r["image_content_id"]


def test_t005_gan_trung_chi_ghi_khong_chan(tmp_path):
    src = thu_muc(tmp_path, ("a.jpg", "b.jpg"), anh())
    (src / "anomaly" / "b.jpg").write_bytes(anh((10, 20, 31)))
    doc = dung(src)
    assert len(doc["records"]) == 2 and isinstance(doc["near_duplicates"], list)


def test_t005_khong_chep_ham_fid002():
    for ten in ("splitter_images", "train_roles", "ad_fit_images", "physical_units"):
        assert not hasattr(M, ten)


def test_t005_MF9_khong_ro_video_khong_cho_phat_trien(tmp_path):
    with pytest.raises(M.ManifestError, match="khong xac dinh video"):
        dung(thu_muc(tmp_path, ("ten_la.jpg",)), role="development")


def test_t005_image_id_trung(tmp_path):
    src = thu_muc(tmp_path, ("a.jpg",))
    (src / "good").mkdir()
    (src / "good" / "a.jpg").write_bytes(anh())
    with pytest.raises(M.ManifestError, match="image_id"):
        dung(src)
