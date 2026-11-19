"""ALN-354: bộ sinh từ điển đặc tính không được làm mất mục viết tay (vd `chuan_anh`, QĐ 341)."""
import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("tu_dien", ROOT / "scripts/ref018_tu_dien.py")
T = importlib.util.module_from_spec(sp)
sp.loader.exec_module(T)


def test_giu_muc_khong_do_bo_sinh_tao(tmp_path):
    p = tmp_path / "fd.yaml"
    p.write_text(yaml.safe_dump({"tu_dien": ["cu"], "chuan_anh": {"x": 1}}), encoding="utf-8")
    out = T.giu_muc_tay({"tu_dien": ["moi"]}, p)
    assert out["tu_dien"] == ["moi"] and out["chuan_anh"] == {"x": 1}


def test_tep_that_con_chuan_anh():
    assert "chuan_anh" in yaml.safe_load((ROOT / "configs/ref018_v3/feature_dictionary.yaml").read_text(encoding="utf-8"))
