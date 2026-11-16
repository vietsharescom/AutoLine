"""Andy Tin #1805 — prompt GPT CLASSIFICATION v2 sinh từ Sổ V3 + kiểm chéo mô tả tự do (Verification 4b)."""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.ten_lop import kiem_cheo  # noqa: E402

P = ROOT / "configs/prompts/goi_ten_v2.yaml"


def test_prompt_v2_du_6_phan_va_enum():
    d = yaml.safe_load(P.read_text(encoding="utf-8"))
    assert list(d["phan"]) == ["1_vai_tro", "2_nhiem_vu", "3_class_card", "4_cap_lop_kho", "5_feature_card", "6_dau_ra"]
    assert "Feature Card" not in d["system_A"] and "Feature Card" in d["system_B"]
    for lop in ("LONG_SCRATCH", "DEPOSIT", "ABRASION", "WELDED_STRAND", "OTHER", "NON_DEFECT", "UNCERTAIN"):
        assert lop in d["lop_enum"]
    s = json.loads((ROOT / "configs/prompts" / d["schema"]).read_text(encoding="utf-8"))
    item = s["properties"]["ket_qua"]["items"]
    assert item["properties"]["lop"]["enum"] == d["lop_enum"] and "feature_ids" in item["required"]


def test_kiem_cheo_mo_ta():
    assert kiem_cheo("LONG_SCRATCH", "thin bright surface gouging along strands")["trang_thai"] == "KHOP"
    assert kiem_cheo("CRUSHED", "long scratch along the strand")["trang_thai"] == "CONFLICT_REVIEW"
    assert kiem_cheo("NON_DEFECT", "dust and mold spots")["trang_thai"] == "KHOP"
    assert kiem_cheo("DEPOSIT", "something unusual")["trang_thai"] == "KHONG_RO"
