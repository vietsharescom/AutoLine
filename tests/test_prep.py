"""ALN-FID-005 v1.3 §5 canary 005.PR1–PR6 — chuan bi anh (dot 3a-2). So tinh tay; smart_resize doi chieu V0 ghi trong code nguon."""
import io
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from autoline import leak_guard, prep as P

CFG = {"crop": "cable_mask", "pad_px": 10, "tiles": 2, "tile_overlap": 0.25, "zoom": 1.0, "max_pixels": 1016064, "resample": "lanczos"}


def bo_mask(tmp_path, status="PASS", **kw):
    """Anh goc + mask PNG + manifest dan xuat dung schema FID-003 §3.5."""
    anh = tmp_path / "goc.png"
    Image.new("RGB", (400, 1000), (9, 9, 9)).save(anh)
    m = np.zeros((1000, 400), np.uint8)
    m[100:900, 150:250] = 255
    b = io.BytesIO()
    Image.fromarray(m).save(b, "PNG")
    mp = tmp_path / "mask.png"
    mp.write_bytes(b.getvalue())
    r = {"image_id": "d1", "parent_image_id": "goc", "mask_source_image_id": "goc", "source_sha256": leak_guard.sha256_file(anh),
         "mask_sha256": leak_guard.sha256_file(mp), "status": status, **kw}
    r = {k: v for k, v in r.items() if v is not None}
    goc = leak_guard.write_manifest(tmp_path / "goc.json", "raw_inventory", [{"image_id": "goc", "source_video": "v1"}])
    return anh, mp, leak_guard.write_manifest(tmp_path / "der.json", "derived", [r], parent=goc)


# ---------------------------------------------------------------- PR1 mask hong
@pytest.mark.parametrize("xyxy,flags", [(None, ""), ((1, 2, 2, 3), ""), ((10, 0, 200, 100), "nhieu_manh")])
def test_t005_PR1_mask_hong_khong_co(xyxy, flags):
    with pytest.raises(P.PrepError, match="mask"):
        P.plan((400, 1000), CFG, mask_xyxy=xyxy, mask_flags=flags)


def test_t005_PR1_dai_tu_mask():
    kq = P.plan((400, 1000), CFG, mask_xyxy=(150, 100, 250, 900))
    assert kq["strip"] == [140, 0, 260, 1000] and kq["degraded"] is False and kq["purpose"] == "official"


# ---------------------------------------------------------------- PR2 allow_degraded
def test_t005_PR2_degraded_voi_official_bi_tu_choi():
    with pytest.raises(P.PrepError, match="diagnostic_only"):
        P.plan((400, 1000), CFG, allow_degraded=True, purpose="official")


def test_t005_PR2_official_la_mac_dinh():
    with pytest.raises(P.PrepError, match="diagnostic_only"):
        P.plan((400, 1000), CFG, allow_degraded=True)


def test_t005_PR2_muc_dich_la():
    with pytest.raises(P.PrepError, match="purpose"):
        P.plan((400, 1000), CFG, mask_xyxy=(150, 100, 250, 900), purpose="train")


def test_t005_PR2_diagnostic_dem_rieng():
    hong = P.plan((400, 1000), CFG, allow_degraded=True, purpose="diagnostic_only")
    tot = P.plan((400, 1000), CFG, mask_xyxy=(150, 100, 250, 900))
    assert hong["degraded"] is True and hong["strip"] == [0, 0, 400, 1000]
    assert P.count_plans([hong, tot, tot]) == {"official": 2, "degraded_diagnostic": 1}


def test_t005_PR2_ket_qua_degraded_khong_vao_cong():
    hong = P.plan((400, 1000), CFG, allow_degraded=True, purpose="diagnostic_only")
    assert hong["gate_eligible"] is False
    assert P.plan((400, 1000), CFG, mask_xyxy=(150, 100, 250, 900))["gate_eligible"] is True


# ---------------------------------------------------------------- PR3 K5
def test_t005_PR3_ghi_ro_canh_dai_canh_ngan():
    r = P.check_k5((1000, 500), (960, 490))
    assert (r["long_design"], r["long_resized"], r["short_design"], r["short_resized"]) == (1000, 960, 500, 490)
    assert r["dev_long"] == pytest.approx(0.04) and r["dev_short"] == pytest.approx(0.02) and r["dev"] == pytest.approx(0.04)


@pytest.mark.parametrize("thuc", [(949, 500), (1000, 474), (1051, 500), (1000, 526)])
def test_t005_PR3_lech_qua_5_phan_tram(thuc):
    with pytest.raises(P.PrepError, match="K5"):
        P.check_k5((1000, 500), thuc)


@pytest.mark.parametrize("thuc", [(950, 500), (1050, 500), (1000, 475), (1000, 525)])
def test_t005_PR3_dung_5_phan_tram_chua_vuot(thuc):
    assert P.check_k5((1000, 500), thuc)["dev"] == pytest.approx(0.05)


def test_t005_PR3_dao_chieu_bi_bat():
    """Doi cho rong / cao: cung tap canh nhung sai truc."""
    with pytest.raises(P.PrepError, match="K5"):
        P.check_k5((1000, 500), (500, 1000))


def test_t005_PR3_doc_canh_dai_la_chieu_cao():
    r = P.check_k5((500, 1000), (500, 960))
    assert (r["long_design"], r["long_resized"]) == (1000, 960)


@pytest.mark.parametrize("wh,kq", [((1920, 1080), (1344, 736)), ((710, 2160), (576, 1728))])
def test_t005_smart_resize_khop_v0(wh, kq):
    assert P.smart_resize(*wh, 1016064) == kq


# ---------------------------------------------------------------- PR4 o <-> anh
@pytest.mark.parametrize("tile,rel", [((100, 200, 300, 600), [100, 250, 500, 750]), ((0, 0, 512, 512), [0, 0, 1000, 1000]), ((7, 3, 110, 90), [13, 17, 901, 333])])
def test_t005_PR4_o_anh_o(tile, rel):
    x, y, w, h = P.tile_to_image(rel, tile)
    a, b, c, d = P.image_to_tile([x, y, w, h], tile)
    tw, th = tile[2] - tile[0], tile[3] - tile[1]
    assert [a * 1000 / tw, b * 1000 / th, c * 1000 / tw, d * 1000 / th] == pytest.approx(rel)


def test_t005_PR4_tinh_tay():
    assert P.tile_to_image([100, 250, 500, 750], (100, 200, 300, 600)) == [120, 300, 80, 200]
    assert P.image_to_tile([120, 300, 80, 200], (100, 200, 300, 600)) == [20, 100, 100, 300]


def test_t005_PR4_chia_o_phu_het_chieu_dai():
    o = P.plan_tiles((0, 0, 100, 1000), 3, 0.25)
    assert o[0][1] == 0 and o[-1][3] == 1000 and all(o[i][3] > o[i + 1][1] for i in range(2))


@pytest.mark.parametrize("n,ov", [(0, 0.1), (2, 0.5), (2, -0.1)])
def test_t005_PR4_tham_so_la(n, ov):
    with pytest.raises(P.PrepError):
        P.plan_tiles((0, 0, 10, 10), n, ov)


def test_t005_prep_hash_doi_khi_doi_tham_so():
    assert P.prep_hash(CFG) != P.prep_hash({**CFG, "tiles": 3})
    with pytest.raises(P.PrepError, match="thieu"):
        P.prep_hash({k: v for k, v in CFG.items() if k != "zoom"})


# ---------------------------------------------------------------- PR5, PR6 mask tu manifest dan xuat FID-003
def test_t005_PR5_mask_pass_dung_duoc(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    r = P.mask_from_manifest(man, "d1", anh, mp)
    assert r["mask_xyxy"] == (150, 100, 250, 900) and r["mask_flags"] == ""


@pytest.mark.parametrize("st", ["REVIEW", "FAIL"])
def test_t005_PR5_review_fail(tmp_path, st):
    anh, mp, man = bo_mask(tmp_path, st)
    with pytest.raises(P.PrepError, match=st):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR5_thieu_status_la_fail(tmp_path):
    anh, mp, man = bo_mask(tmp_path, None)
    with pytest.raises(P.PrepError, match="status"):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR5_khong_tim_thay_ban_ghi(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    with pytest.raises(P.PrepError, match="khong co"):
        P.mask_from_manifest(man, "d9", anh, mp)


def test_t005_PR5_khong_tim_thay_mask(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    mp.unlink()
    with pytest.raises(P.PrepError, match="FAIL"):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR5_manifest_khong_phai_dan_xuat(tmp_path):
    anh, mp, _ = bo_mask(tmp_path)
    with pytest.raises(P.PrepError, match="derived"):
        P.mask_from_manifest(tmp_path / "goc.json", "goc", anh, mp)


def test_t005_PR5_khong_co_manifest(tmp_path):
    anh, mp, _ = bo_mask(tmp_path)
    with pytest.raises(P.PrepError):
        P.mask_from_manifest(tmp_path / "khong.json", "d1", anh, mp)


def test_t005_PR6_mask_cua_anh_khac(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    Image.new("RGB", (400, 1000), (200, 9, 9)).save(anh)
    with pytest.raises(P.PrepError, match="source_sha256"):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR6_mask_bi_sua(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    Image.new("L", (400, 1000), 255).save(mp)
    with pytest.raises(P.PrepError, match="mask_sha256"):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR6_mask_khac_parent(tmp_path):
    anh, mp, man = bo_mask(tmp_path, mask_source_image_id="anh_khac")
    with pytest.raises(P.PrepError, match="mask_source_image_id"):
        P.mask_from_manifest(man, "d1", anh, mp)


def test_t005_PR6_mask_lech_co_anh(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    Image.new("RGB", (401, 1000)).save(anh)
    d = leak_guard.load_manifest(man)
    r = dict(d["records"][0], source_sha256=leak_guard.sha256_file(anh))
    man2 = leak_guard.write_manifest(tmp_path / "der2.json", "derived", [r], parent=tmp_path / "goc.json")
    with pytest.raises(P.PrepError, match="co"):
        P.mask_from_manifest(man2, "d1", anh, mp)


def test_t005_mask_ca_bo_vao_plan(tmp_path):
    anh, mp, man = bo_mask(tmp_path)
    r = P.mask_from_manifest(man, "d1", anh, mp)
    kq = P.plan((400, 1000), CFG, **r)
    assert kq["strip"] == [140, 0, 260, 1000] and len(kq["tiles"]) == 2


def test_t005_khong_tu_tao_mask():
    src = Path(P.__file__).read_text(encoding="utf-8")
    assert "sam3" not in src.lower().split('"""', 2)[2] and "cv2" not in src
