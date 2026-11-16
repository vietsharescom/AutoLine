"""Spec Pack (Andy Tin #1782) — tổng hợp đặc tính cho model đọc từ Sổ V3, luật 4 tầng QĐ 340."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.spec_pack import build, view  # noqa: E402


def test_6_view():                                               # Andy Tin #1787
    ten = view()
    assert ten == ["V1_cap_vat_lieu", "V2_dac_tinh_lop", "V3_cap_lop_kho", "V4_vung_li_ti", "V5_quy_dinh_box", "V6_other_am_co"]
    for k in ten:
        rows = view(k)
        assert rows and all(r["nguon"] for r in rows), k        # mỗi dòng có nguồn


def test_spec_pack_luat_tang():
    p, loai = build()
    ids = {r["feature_id"]: r for r in p["dac_tinh"]}
    assert ids["LONG_SCRATCH.nham"]["tang"] == 1                 # LineVue AUC 0,88
    assert ids["BENT_STRAND.z_rong_dai"]["tang"] == 2            # chỉ Hydro 0,996
    lid = {r["feature_id"] for r in loai}
    assert "LONG_SCRATCH.L_tb" in lid and "LONG_SCRATCH.coh" in lid   # ngược chiều / LV 0,40
    assert len(p["lop"]) >= 9 and len(p["sha256"]) == 64
    assert all(r["tang"] in (1, 2, 3, 4) for r in p["dac_tinh"])
