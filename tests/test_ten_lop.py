"""QĐ 341 — T2-N2 quy đổi tên GPT → node (Sổ đặc tính V3 defect_spec.yaml quy_doi_ten_gpt) + 5 phần V2 đã sang V3."""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.ten_lop import KIEM, quy_doi, ten_xuat  # noqa: E402


def test_ho_vet_xuoc_gop_scratch():                       # QĐ 213 / 214
    for t in ("long scratch", "Surface scratch", "surface gouging", "gouge-nick", "scrape", "scraped strand", "strand scraping"):
        assert quy_doi(t) == "LONG_SCRATCH", t
    assert ten_xuat("LONG_SCRATCH") == "scratch"


def test_lop_khac_va_kiem():
    assert quy_doi("melted strands") == "WELDED_STRAND"
    assert quy_doi("strand gap") == "SPACED_STRAND"
    assert quy_doi("dent / crush") == "CRUSHED"
    assert quy_doi("residue coating") == "DEPOSIT"
    assert quy_doi("worn surface") == "ABRASION"
    assert quy_doi("dirt") == "DIRT_MOLD"          # node con của OTHER (cây 1.1.0)
    assert quy_doi("unknown thing") == KIEM
    assert quy_doi("") == KIEM


def test_5_phan_v2_da_sang_v3():
    d = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    a = yaml.safe_load((ROOT / "configs/ref018_v3/annotation_spec.yaml").read_text(encoding="utf-8"))
    e = yaml.safe_load((ROOT / "configs/ref018_v3/feature_dictionary.yaml").read_text(encoding="utf-8"))
    assert "source_class_mapping" in d["quy_doi_ten_gpt"]["bang_nguon"] and len(d["thang_muc"]) == 9 and d["khong_loi_sat_nguong"]
    assert a["quy_uoc_box"] and a["quy_uoc_ve_ref016"] and e["chuan_anh"]
