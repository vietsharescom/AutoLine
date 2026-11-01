"""ALN-FID-003 v1.2 §5 canary N1–N37 (phan FID-003 code duoc; N15 qua leak_guard; N20, N30–N32 thuoc FID-006 chua code) — chuan hoa anh Hydro, ALN-036.
Anh dung tay 400 x 300: nen xanh (60, 140, 60) · cap xam hang 100–160 · dai xanh dac (0, 128, 0) hang 260–300."""
import copy
import inspect
import subprocess
import sys
import threading
from pathlib import Path

import numpy as np
import pytest
import yaml
from PIL import Image, PngImagePlugin

from autoline import leak_guard, normalize as N

TID = "hydro_nen_v1_xam128"
CAT = N.load_catalog()
CFG = CAT[TID]["config"]
CON = CAT[TID]["serialization_contract"]
NEN, CAP = (60, 140, 60), (180, 180, 180)


def anh(thuoc=True, cham=False, cap=(100, 160)):
    a = np.zeros((300, 400, 3), np.uint8)
    a[:] = NEN
    a[260:] = (0, 128, 0)
    if cap:
        a[cap[0]:cap[1]] = CAP
        a[cap[0]:cap[1]:6] = (90, 90, 90)                     # ranh soi
    if thuoc:
        a[(165 if cham else 240):260, 300:390] = (250, 250, 250)
    return a


def luu(tmp_path, a, ten="goc.png"):
    p = tmp_path / ten
    Image.fromarray(a).save(p)
    return p


# ---------------------------------------------------------------- vung (§3.2)
def test_t003_N1_soi_chia_dinh_than_giu():
    a = anh()
    a[70:100, 50:54] = CAP
    L = N.regions(a, CFG)["labels"]
    assert (L[70:100, 50:54] != N.BG).all()


def test_t003_N2_soi_tach_nhe_giu():
    a = anh()
    a[80:95, 100:104] = CAP
    L = N.regions(a, CFG)["labels"]
    assert (L[80:95, 100:104] != N.BG).all()


def test_t003_N24_soi_tach_xa_than_khong_vao_BG():
    a = anh()
    a[20:24, 200:260] = CAP
    L = N.regions(a, CFG)["labels"]
    assert (L[20:24, 200:260] == N.U).all()


def test_t003_N3_thuoc_xa_cap_to():
    r = N.regions(anh(), CFG)
    assert (r["labels"][240:260, 300:390] == N.BG).all() and r["status"] == "PASS"


def test_t003_N3b_manh_vien_thuoc_tach_2px_to():
    a = anh()
    a[236:238, 320:330] = (230, 230, 120)                      # vien vang tach 2 px tren mep thuoc (hang 240), xa cap 76 px
    assert (N.regions(a, CFG)["labels"][236:238, 320:330] == N.BG).all()


def test_t003_N24b_manh_sat_thuoc_nhung_gan_cap_giu():
    a = anh(cham=False)
    a[200:260, 20:60] = (250, 250, 250)                        # thuoc thu 2, cach cap 40 px -> U (REVIEW), khong to
    a[196:198, 25:35] = CAP
    L = N.regions(a, CFG)["labels"]
    assert (L[196:198, 25:35] != N.BG).all()


def test_t003_N4_thuoc_cham_cap_REVIEW():
    r = N.regions(anh(cham=True), CFG)
    assert r["status"] == "REVIEW" and "thuoc_cham_cap" in r["reasons"]


def test_t003_N5_vien_xanh_sat_mep_to():
    assert N.regions(anh(), CFG)["labels"][99, 300] == N.BG


def test_t003_N6_diem_xanh_trong_than_khong_doi():
    a = anh()
    a[120:125, 200:205] = NEN
    r = N.regions(a, CFG)
    out = N.paint(a, r["labels"], CAT[TID]["background_color"])
    assert (r["labels"][120:125, 200:205] == N.M_CORE).all() and np.array_equal(out[120:125, 200:205], a[120:125, 200:205])


def test_t003_N25_xanh_ke_vung_U_khong_to():
    a = anh()
    a[20:24, 200:260] = CAP
    L = N.regions(a, CFG)["labels"]
    assert L[25, 230] == N.U and L[18, 230] == N.U


@pytest.mark.parametrize("cap", [None, (100, 104)])
def test_t003_N7_mask_rong_nho_FAIL(cap):
    assert N.regions(anh(cap=cap), CFG)["status"] == "FAIL"


def test_t003_N36_mask_khong_doc_nhan():
    assert list(inspect.signature(N.regions).parameters) == ["rgb", "cfg"]


def test_t003_dai_xanh_dac_la_BG():
    assert (N.regions(anh(), CFG)["labels"][260:] == N.BG).all()


# ---------------------------------------------------------------- to nen (§3.3)
def test_t003_N16_T3b_anh_thuong_PASS_vung_giu_khop_100():
    a = anh(thuoc=False)
    r = N.regions(a, CFG)
    out = N.paint(a, r["labels"], (128, 128, 128))
    keep = r["labels"] != N.BG
    assert r["status"] == "PASS" and np.array_equal(out[keep], a[keep]) and (out[~keep] == 128).all()


def test_t003_N9_moi_anh_deu_to(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh(thuoc=False)), tmp_path / "d", TID, catalog=CAT)
    with Image.open(tmp_path / "d" / rec["output_file"]) as im:
        out = np.asarray(im)
    assert (out[10, 10] == 128).all()


def test_t003_N13_identity(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT)
    with Image.open(tmp_path / "d" / rec["output_file"]) as im:
        assert im.size == (400, 300)
    with pytest.raises(N.NormalizeError, match="N13"):
        N.validate_record({**rec, "box_transform": "crop"})


# ---------------------------------------------------------------- dan xuat + dong doi (§3.5)
def test_t003_ban_ghi_du_20_truong(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT, annotation_ref={"gold_version": "x", "gt_ids": []})
    assert all(k in rec for k in N.RECORD_FIELDS) and rec["mask_source_image_id"] == "g0" and rec["status"] == "PASS"
    N.validate_record(rec)


def test_t003_REVIEW_khong_co_anh_ra(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh(cham=True)), tmp_path / "d", TID, catalog=CAT)
    assert rec["status"] == "REVIEW" and rec["output_sha256"] is None and "output_file" not in rec


def test_t003_N10_thieu_truong_tu_choi(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT)
    for k in ("mask_sha256", "normalize_version"):
        with pytest.raises(N.NormalizeError, match=k):
            N.validate_record({**rec, k: None})
        with pytest.raises(N.NormalizeError, match="thieu"):
            N.validate_record({x: v for x, v in rec.items() if x != k})


def test_t003_N12_khong_ghi_data_raw(tmp_path):
    with pytest.raises(N.NormalizeError, match="data/raw"):
        N.derive("g0", luu(tmp_path, anh()), N.RAW_DIR / "x_test_khong_tao", TID, catalog=CAT)
    assert not (N.RAW_DIR / "x_test_khong_tao").exists()


def test_t003_N19_hai_parent_tu_choi(tmp_path):
    with pytest.raises(N.NormalizeError, match="N19"):
        N.derive(["a", "b"], luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT)


def test_t003_N27_N21_mask_cua_anh_khac(tmp_path):
    rec = N.derive("g0", luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT)
    with pytest.raises(N.NormalizeError, match="N27"):
        N.validate_record({**rec, "mask_source_image_id": "g9"})


def test_t003_source_sha_lech_manifest_goc(tmp_path):
    with pytest.raises(N.NormalizeError, match="source_sha256"):
        N.derive("g0", luu(tmp_path, anh()), tmp_path / "d", TID, catalog=CAT, expected_source_sha256="0" * 64)


# ---------------------------------------------------------------- danh muc (§3.5b)
def test_t003_N22_transformation_ngoai_danh_muc():
    with pytest.raises(N.NormalizeError, match="khong co trong danh muc"):
        N.entry("hydro_nen_v9", CAT)


def test_t003_N35_sua_cau_hinh_tai_cho(tmp_path):
    doc = yaml.safe_load(N.CATALOG.read_text(encoding="utf-8"))
    doc["transformations"][0]["config"]["mo_px"] = 11
    p = tmp_path / "t.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    with pytest.raises(N.NormalizeError, match="processor_config_hash"):
        N.load_catalog(p)


def test_t003_N28_doi_hop_dong_ghi_tep():
    con = {**CON, "compress_level": 9}
    assert N.canon_sha(con) != CAT[TID]["serialization_contract_sha256"]


def test_t003_N29_cung_pixel_khac_metadata():
    a = anh()
    b1 = N.encode_png(a, CON)
    info = PngImagePlugin.PngInfo()
    info.add_text("x", "y")
    import io
    buf = io.BytesIO()
    Image.fromarray(a).save(buf, "PNG", compress_level=6, pnginfo=info)
    with Image.open(buf) as im:
        cid2 = leak_guard.canonical_pixels(im)[1]
    assert leak_guard.sha256_bytes(b1) != leak_guard.sha256_bytes(buf.getvalue())
    assert leak_guard.canonical_pixels(Image.fromarray(a))[1] == cid2


def test_t003_hop_dong_khong_ghi_metadata():
    with Image.open(__import__("io").BytesIO(N.encode_png(anh(), CON))) as im:
        assert not im.info.get("exif") and not im.info.get("icc_profile") and not getattr(im, "text", {})


# ---------------------------------------------------------------- dung lai (T7)
def test_t003_dung_lai_khop(tmp_path):
    p = luu(tmp_path, anh())
    rec = N.derive("g0", p, tmp_path / "d", TID, catalog=CAT)
    assert N.rebuild(rec, p, tmp_path / "d" / rec["mask_id"], CAT) == {"match": True, "problems": []}


def test_t003_N11_sua_1_byte_mask(tmp_path):
    p = luu(tmp_path, anh())
    rec = N.derive("g0", p, tmp_path / "d", TID, catalog=CAT)
    mp = tmp_path / "d" / rec["mask_id"]
    b = bytearray(mp.read_bytes())
    b[-20] ^= 1
    mp.write_bytes(bytes(b))
    kq = N.rebuild(rec, p, mp, CAT)
    assert not kq["match"] and any("N11" in x for x in kq["problems"])


def test_t003_N18_khai_parent_anh_khac(tmp_path):
    p = luu(tmp_path, anh())
    rec = N.derive("g0", p, tmp_path / "d", TID, catalog=CAT)
    khac = luu(tmp_path, anh(cap=(105, 165)), "khac.png")
    kq = N.rebuild(rec, khac, tmp_path / "d" / rec["mask_id"], CAT)
    assert not kq["match"] and any("source_sha256" in x for x in kq["problems"]) and any("output_sha256" in x for x in kq["problems"])


def test_t003_N18b_anh_khac_chi_o_vung_BG_anh_ra_trung_byte(tmp_path):
    """§3.5b: dung lai khop KHONG chung minh dung parent — anh khac chi o vung bi to cho ra cung byte; chi source_sha256 bat duoc."""
    p = luu(tmp_path, anh())
    rec = N.derive("g0", p, tmp_path / "d", TID, catalog=CAT)
    khac = luu(tmp_path, anh(thuoc=False), "khac.png")
    kq = N.rebuild(rec, khac, tmp_path / "d" / rec["mask_id"], CAT)
    assert kq["problems"] == ["source_sha256 khac tep parent (N18, N21)"] and not kq["match"]


def test_t003_N17_hai_tien_trinh_cung_byte(tmp_path):
    p = luu(tmp_path, anh())
    code = ("import sys,json;from autoline import normalize as N;"
            "r=N.derive('g0',sys.argv[1],sys.argv[2],'%s');print(json.dumps([r['output_sha256'],r['mask_sha256'],r['output_image_content_id']]))" % TID)
    src = str(Path(N.__file__).resolve().parents[1])
    env = {**__import__("os").environ, "PYTHONPATH": src}
    out = [subprocess.run([sys.executable, "-c", code, str(p), str(tmp_path / f"d{i}")], capture_output=True, text=True, env=env, check=True).stdout for i in (1, 2)]
    assert out[0] == out[1] and out[0].strip()


# ---------------------------------------------------------------- manifest + cong train (§3.4, T8)
def bo(tmp_path, cham=False, video="v1"):
    p = luu(tmp_path, anh(cham=cham))
    goc = leak_guard.write_manifest(tmp_path / "goc.json", "raw_inventory", [{"image_id": "g0", "source_video": video}])
    rec = N.derive("g0", p, tmp_path, TID, catalog=CAT)
    return rec, N.write_manifest(tmp_path / "der.json", [rec], goc)


def test_t003_manifest_derived_doc_lai(tmp_path):
    rec, m = bo(tmp_path)
    assert [r["image_id"] for r in N.require_pass_records(m)] == [rec["image_id"]]


def test_t003_N8_REVIEW_trong_manifest_train_tu_choi(tmp_path):
    _rec, m = bo(tmp_path, cham=True)
    with pytest.raises(N.NormalizeError, match="khong PASS"):
        N.require_pass_records(m)


def test_t003_N37_thieu_status_tu_choi(tmp_path):
    rec, _m = bo(tmp_path)
    r2 = {k: v for k, v in rec.items() if k != "status"}
    m2 = leak_guard.write_manifest(tmp_path / "der2.json", "derived", [r2], parent=tmp_path / "goc.json")
    with pytest.raises(N.NormalizeError, match="khong PASS"):
        N.require_pass_records(m2)


def test_t003_N34_khong_co_manifest_khong_co_ban_ghi(tmp_path):
    with pytest.raises(leak_guard.LeakGuardInconclusive):
        N.require_pass_records(tmp_path / "chua_ghi.json")


def test_t003_N23_hai_luong_ghi_cung_manifest(tmp_path):
    rec, _m = bo(tmp_path)
    loi = []

    def ghi():
        try:
            for _ in range(20):
                N.write_manifest(tmp_path / "chung.json", [rec], tmp_path / "goc.json")
        except Exception as e:      # noqa: BLE001
            loi.append(e)
    ts = [threading.Thread(target=ghi) for _ in range(2)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert not loi and N.require_pass_records(tmp_path / "chung.json")
    assert not list(tmp_path.glob(".chung.json.*.tmp"))


def test_t003_N15_dan_xuat_gold_chan_R20(tmp_path):
    _rec, m = bo(tmp_path, video="v_gold")
    with pytest.raises(leak_guard.LeakGuardError) as e:
        leak_guard.check_no_gold(leak_guard.load_manifest(m), {"gold": {"v_gold"}}, "train")
    assert e.value.code == "R20"


# ---------------------------------------------------------------- so do moi anh (T6) + chay ca nguon
def test_t003_so_do_be_rong_cap():
    c = N.regions(anh(), CFG)["counts"]
    assert c["rong_tv"] == 60 and c["rong_lech"] == 0 and c["cot_co_cap"] == 400 and c["core_ti_le"] == 0.2


def test_t003_run_source_du_tep(tmp_path):
    raw = tmp_path / "raw"
    (raw / "C/images").mkdir(parents=True)
    tep = []
    for i, a in enumerate((anh(), anh(cham=True))):
        p = raw / "C/images" / f"C01_A01_frame_00000{i}.png"
        Image.fromarray(a).save(p)
        tep.append({"path": f"C/images/{p.name}", "sha256": leak_guard.sha256_file(p)})
    (raw / "manifest_sha256.json").write_text(__import__("json").dumps({"tep": tep}), encoding="utf-8")
    info = N.run_source(raw, tmp_path / "out", TID, catalog=CAT)
    assert info["status"] == {"PASS": 1, "REVIEW": 1}
    doc = leak_guard.load_manifest(tmp_path / "out" / "manifest.json")
    assert leak_guard.source_videos(doc) == {"C01_A01"} and len((tmp_path / "out" / "so_do.jsonl").read_text().splitlines()) == 2


# ---------------------------------------------------------------- do giu loi + loai tru (T2, T9)
def test_t003_T2_box_keep():
    L = N.regions(anh(), CFG)["labels"]
    assert N.box_keep(L, (200, 110, 20, 20))["keep"] == 1.0
    k = N.box_keep(L, (200, 90, 20, 20))
    assert 0 < k["keep"] < 1 and k["bg"] > 0 and k["center_kept"] is True


def test_t003_T9_cap_nhom_lop_bi_loai_het():
    recs = [{"parent_image_id": "a", "status": "PASS"}, {"parent_image_id": "b", "status": "REVIEW", "exclusion_reason": "thuoc_cham_cap"}, {"parent_image_id": "c"}]
    boxes = [{"parent_image_id": "a", "group": "g1", "cls": "x"}, {"parent_image_id": "b", "group": "g2", "cls": "x"}, {"parent_image_id": "c", "group": "g2", "cls": "y"}]
    kq = N.exclusion_report(recs, boxes)
    assert kq["anh"] == {"PASS": 1, "REVIEW": 1, "FAIL": 1} and kq["cap_nhom_lop_bi_loai_het"] == [["g2", "x"], ["g2", "y"]]
    assert kq["ti_le_loai_theo_lop"] == {"x": 0.5, "y": 1.0} and kq["can_andy_quyet"] and kq["ly_do"] == {"thuoc_cham_cap": 1, "thieu_status": 1}
