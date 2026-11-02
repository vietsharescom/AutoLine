"""QĐ 92: nhan + so LineVue v1.5 cua LVL bi khoa — tai lieu quyet dinh khong duoc trich (configs/cam_dung.yaml)."""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs as cd  # noqa: E402


def test_repo_khong_trich_so_bi_khoa():
    assert cd.cam_dung_vi_pham(ROOT) == []


def _repo_gia(tmp_path: Path, noi_dung: str) -> Path:
    (tmp_path / "configs").mkdir()
    shutil.copy(ROOT / "configs" / "cam_dung.yaml", tmp_path / "configs" / "cam_dung.yaml")
    import yaml
    cfg = yaml.safe_load((ROOT / "configs" / "cam_dung.yaml").read_text(encoding="utf-8"))
    for item in cfg["tep_kiem"]:
        p = tmp_path / item["tep"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("# sach\n", encoding="utf-8")
    first = tmp_path / cfg["tep_kiem"][0]["tep"]
    first.write_text(noi_dung, encoding="utf-8")
    return tmp_path


def test_canary_trich_so_v15_bi_bat(tmp_path):
    root = _repo_gia(tmp_path, "GPT cat dai x2 F1 0,44 tren GT1\n")
    errs = cd.cam_dung_vi_pham(root)
    assert errs and "QĐ 92" in errs[0]


def test_dong_giai_thich_co_danh_dau_khong_tinh(tmp_path):
    root = _repo_gia(tmp_path, "GT3 la bo test cu — KHOÁ QĐ 92\n")
    assert cd.cam_dung_vi_pham(root) == []


def test_phan_ii_lich_su_khong_kiem(tmp_path):
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs" / "cam_dung.yaml").write_text(
        'qd: 92\ndanh_dau: "KHOÁ QĐ 92"\nmau_cam: [\'\\bGT[123]\\b\']\ntep_kiem:\n  - {tep: "a.md", den: "# PHẦN II"}\n',
        encoding="utf-8")
    (tmp_path / "a.md").write_text("sach\n# PHẦN II\nGT3 lich su\n", encoding="utf-8")
    assert cd.cam_dung_vi_pham(tmp_path) == []
