"""ALN-300 (RPT-046 v1.4 V1): cây lớp L0–L3 + bảng ánh xạ nhãn nguồn — test máy kiểm nhãn không hợp lệ + phủ đủ nhãn nguồn."""
import copy
import csv
import glob
from pathlib import Path

import pytest
import yaml

from autoline import canonical_taxonomy as ct

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def cay():
    return ct.load_cay()


@pytest.fixture(scope="module")
def ax(cay):
    return ct.load_anh_xa(cay=cay)


def _ghi(tmp_path, ten, d):
    p = tmp_path / ten
    p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return p


def test_cay_hop_le_va_du_7_lop_hydro(cay):
    assert sorted(cay["hydro"]) == list(range(1, 8))
    assert {n["id"] for n in cay["nodes"].values() if n["tang"] == "L0"} == {"DEFECT", "NON_DEFECT", "UNCERTAIN"}


def test_hydro_muc_do_giu_nguyen_manifest(cay):
    ten = ct.kiem_hydro_manifest(cay)
    assert ten[4] == "long scratch"


def test_cay_v11_qd289(cay):
    """QĐ 289: ABRASION là L2 dưới MATERIAL_REMOVAL (bỏ SURFACE_DAMAGE) · BROKEN_STRAND dưới STRAND_SEPARATION."""
    assert ct.to_tien(cay, "ABRASION") == ["DEFECT", "MATERIAL_REMOVAL", "ABRASION"]
    assert "SURFACE_DAMAGE" not in cay["nodes"]
    assert ct.to_tien(cay, "BROKEN_STRAND") == ["DEFECT", "STRAND_SEPARATION", "BROKEN_STRAND"]
    assert "can_cu" in cay["nodes"]["ABRASION"]


def test_gouge_gop_scratch_qd213_214(cay, ax):
    """QĐ 213 / 214: gouge-nick không có lớp riêng; mọi nhãn gouge → LONG_SCRATCH."""
    assert "GOUGE_NICK" not in cay["nodes"]
    assert ct.tra("linevue_nhom_andy", "gouge_nick", ax, cay)["dich"] == "LONG_SCRATCH"
    assert ct.tra("linevue_lop_andy", "gouge-nick", ax, cay)["dich"] == "LONG_SCRATCH"
    assert ct.tra("gpt_tu_khoa", "Surface gouging", ax, cay)["dich"] == "LONG_SCRATCH"


def test_dong_mo_ho_co_ma(ax):
    for ng, k in ax.items():
        if ng == "_meta" or ng == "gpt_tu_khoa":
            continue
        for r in k["dong"]:
            if r.get("mo_ho"):
                assert r.get("ma_mo_ho", "").startswith("M"), (ng, r["nhan"])


def test_d8_bong_loa_doi_mau_la_co_cham_den_canh_bao(cay):
    for k in ("GLARE", "SHADOW", "DISCOLORATION"):
        assert cay["nodes"][k]["vai_tro"] == "co"
        assert ct.to_tien(cay, k)[0] == "NON_DEFECT"
    assert cay["nodes"]["BLACK_SPOT"]["canh_bao"] is True


def test_tach_lop_thuoc_tinh_trang_thai(cay):
    ids = set(cay["nodes"])
    for k in cay["meta"]["thuoc_tinh"]:
        assert k.upper() not in ids
    assert set(cay["meta"]["trang_thai_quyet_dinh"]) == {"KEEP", "REVIEW", "REJECT", "UNCERTAIN", "CONFLICT_REVIEW"}


@pytest.mark.parametrize("sua, loi", [
    (lambda d: d["nodes"].append(dict(d["nodes"][0])), "trùng"),
    (lambda d: d["nodes"].append({"id": "X", "tang": "L2", "cha": "KHONG_CO", "vai_tro": "lop_loi"}), "cha không tồn tại"),
    (lambda d: d["nodes"].append({"id": "X", "tang": "L2", "cha": "DEFECT", "vai_tro": "lop_loi"}), "không đúng tầng"),
    (lambda d: d["nodes"].append({"id": "X", "tang": "L2", "cha": "FUSION", "vai_tro": "lop_la"}), "vai_tro sai"),
    (lambda d: d["nodes"].append({"id": "X", "tang": "L2", "cha": "FUSION", "vai_tro": "lop_loi", "trang_thai_lop": "hydro_chuan", "hydro_class_id": 2}), "hydro_class_id"),
    (lambda d: d["muc_do"].update({"KHONG_CO": ["a"]}), "muc_do"),
])
def test_cay_sai_bi_bat(tmp_path, sua, loi):
    d = yaml.safe_load(ct.CAY.read_text(encoding="utf-8"))
    sua(d)
    with pytest.raises(ct.LoiCay, match=loi):
        ct.load_cay(_ghi(tmp_path, "cay.yaml", d))


def test_hydro_muc_do_lech_manifest_bi_bat(tmp_path):
    d = yaml.safe_load(ct.CAY.read_text(encoding="utf-8"))
    d["muc_do"]["LONG_SCRATCH"] = ["nhe", "nang"]
    with pytest.raises(ct.LoiCay, match="manifest"):
        ct.kiem_hydro_manifest(ct.load_cay(_ghi(tmp_path, "cay.yaml", d)))


def _ax_sai(tmp_path, cay, sua):
    d = yaml.safe_load(ct.ANH_XA.read_text(encoding="utf-8"))
    sua(d)
    return lambda: ct.load_anh_xa(_ghi(tmp_path, "ax.yaml", d), cay=cay)


@pytest.mark.parametrize("sua, loi", [
    (lambda d: d["nguon"]["hydro"]["nhan"][0].update(dich="KHONG_CO"), "dich không tồn tại"),
    (lambda d: d["nguon"]["hydro"]["nhan"][0].update(nhan="broken strands"), "manifest"),
    (lambda d: d["nguon"]["hydro"]["nhan"].append(dict(d["nguon"]["hydro"]["nhan"][0])), "trùng"),
    (lambda d: d["nguon"]["hydro"]["nhan"][0].pop("mapping_rule_version"), "mapping_rule_version"),
    (lambda d: d["nguon"]["hydro"]["nhan"][0].update(do_tin="chac"), "do_tin"),
    (lambda d: d["nguon"]["hydro"]["nhan"][0].update(dich=None), "phải có dich"),
    (lambda d: d["nguon"]["linevue_nhom_andy"]["nhan"][-1].update(do_tin="low"), "do_tin none"),
    (lambda d: d["nguon"]["gpt_tu_khoa"]["nhan"][0].update(do_tin="high"), "GPT"),
    (lambda d: d["nguon"]["linevue_lop_andy"]["nhan"][3].update(gan={"muc_do": "rat_nang"}), "mức"),
    (lambda d: d["nguon"]["linevue_lop_andy"]["nhan"][3].update(gan={"mau": "do"}), "thuộc tính"),
    (lambda d: d.update(taxonomy_version="9.9.9"), "taxonomy"),
])
def test_anh_xa_sai_bi_bat(tmp_path, cay, sua, loi):
    with pytest.raises(ct.LoiCay, match=loi):
        _ax_sai(tmp_path, cay, sua)()


def test_tra_hydro_exact(cay, ax):
    r = ct.tra("hydro", "crushed", ax, cay)
    assert r["dich"] == "CRUSHED" and r["do_tin"] == "exact" and r["duong"][:2] == ["DEFECT", "DEFORMATION"]


def test_nhan_la_khong_doan(cay, ax):
    r = ct.tra("linevue_nhom_andy", "rust_xyz", ax, cay)
    assert r["loai"] == "khong_co" and r["dich"] is None and r["mo_ho"]


def test_chuoi_the_duoi_nguong_la_ghi_nhan_qd284(cay, ax):
    """QĐ 284: không vết + abrasion nhẹ dưới ngưỡng = không lỗi, abrasion chỉ ghi nhận."""
    r = ct.tra_chuoi_the("linevue_lop_andy", "khong_vet N04 abrasion_nhe nho_duoi_nguong", ax, cay)
    assert r["trang_thai"] is None and r["dau_hieu_ghi_nhan"] == ["ABRASION"]
    assert "ABRASION" not in r["lop"] and r["gan"]["duoi_nguong"] is True


def test_chuoi_the_xung_dot_l0(cay, ax):
    r = ct.tra_chuoi_the("linevue_lop_andy", "abrasion_nhe mold", ax, cay)
    assert r["trang_thai"] == "CONFLICT_REVIEW"      # DEFECT (abrasion) + NON_DEFECT (mốc), không dưới ngưỡng


def test_chuoi_the_thuoc_tinh(cay, ax):
    r = ct.tra_chuoi_the("linevue_lop_andy", "gt_rong vet_doc_bien", ax, cay)
    assert r["gan"] == {"co_nhan": "gt_rong", "vi_tri_ngang": "bien"} and r["trang_thai"] is None


def test_gpt_tu_khoa(cay, ax):
    assert ct.tra("gpt_tu_khoa", "Long scratches", ax, cay)["dich"] == "LONG_SCRATCH"
    assert ct.tra("gpt_tu_khoa", "Strand damage", ax, cay)["trang_thai"] == "UNCERTAIN"
    assert ct.tra("gpt_tu_khoa", "deposit with scratch", ax, cay)["trang_thai"] == "CONFLICT_REVIEW"


def _csv_nhom_andy():
    f = glob.glob(str(ROOT / "experiments" / "ALN-EXP-065_*" / "nhom_andy_v5_20261113.csv"))
    if not f:
        pytest.skip("không có CSV nhóm Andy v5")
    return list(csv.DictReader(open(f[0], encoding="utf-8-sig")))


def test_phu_du_nhan_linevue_nhom_andy(cay, ax):
    """Mọi giá trị nhom_andy (v5) có dòng ánh xạ (lớp hoặc chua_anh_xa ghi rõ)."""
    thieu = {r["nhom_andy"] for r in _csv_nhom_andy() if ct.tra("linevue_nhom_andy", r["nhom_andy"], ax, cay)["loai"] == "khong_co"}
    assert not thieu, thieu


def test_phu_du_nhan_linevue_lop_andy(cay, ax):
    thieu = set()
    for r in _csv_nhom_andy():
        k = ct.tra_chuoi_the("linevue_lop_andy", r["lop_andy"], ax, cay)
        thieu |= {p["nhan"] for p in k["phan"] if p["loai"] == "khong_co"}
    assert not thieu, thieu


def test_phu_du_ten_gpt_co_ket_qua(cay, ax):
    """Mọi tên GPT trong CSV ra node (có thể UNCERTAIN) — không lỗi."""
    for r in _csv_nhom_andy():
        assert ct.tra("gpt_tu_khoa", r["ten_gpt"], ax, cay)["dich"] in cay["nodes"]


def test_thu_muc_andy1011_neu_co(cay, ax):
    d = ROOT / "Andy1011"
    if not d.is_dir():
        pytest.skip("Andy1011/ ngoài git")
    thieu = {p.name for p in d.iterdir() if p.is_dir() and ct.tra("linevue_thu_muc_andy", p.name, ax, cay)["loai"] == "khong_co"}
    assert not thieu, thieu


def test_dong_phang(cay, ax):
    c, a = ct.dong_phang(cay, ax)
    assert len(c) == len(cay["nodes"]) and all(r["mapping_rule_version"] for r in a)


def test_quy_tac_mo_lop_qd285(cay):
    q = cay["meta"]["quy_tac_mo_lop"]
    assert (q["auc_toi_thieu"], q["can_duoi_ktc_toi_thieu"], q["so_vet_toi_thieu"], q["so_video_toi_thieu"]) == (0.75, 0.70, 30, 5)
    assert q["cung_bo_cung_vung_do"] and q["nguoi_thu_2_dong_y"]


def test_other_la_vung_am_qd286(cay):
    """QĐ 286: OTHER không phải lớp train — vùng âm, model học bỏ qua; mọi mục con thuộc nhánh không lỗi."""
    assert cay["meta"]["train_other"] == "vung_am" and cay["nodes"]["OTHER"]["train"] == "vung_am"
    con = [n for n in cay["nodes"].values() if n.get("cha") == "OTHER"]
    assert len(con) == 11 and all(n["vai_tro"] in ("mau_am", "co") for n in con)
    assert all(ct.to_tien(cay, n["id"])[0] == "NON_DEFECT" for n in con)
