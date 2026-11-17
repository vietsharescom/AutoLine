"""Andy Tin #2214 — đổi SAD thì đồng bộ hết (AIMS §8.1b): QĐ mới nhất ở Version History SAD có mặt ở SRS · BO_CHOT · CONS-040 ·
bo_chot.yaml · CLAUDE.md · CHANGELOG · PROJECT_STATUS · sổ cái · RPT-008 · TASK v0.2 · dòng nhắc; Word kế hoạch không cũ hơn .md."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts/check_docs.py")
CD = importlib.util.module_from_spec(_s)
_s.loader.exec_module(CD)


def test_sad_dong_bo_sach():
    loi = CD.sad_dong_bo_thieu()
    assert not loi, "\n".join(loi)


def test_sad_dong_bo_bat_lech(tmp_path):
    (tmp_path / "docs/iso").mkdir(parents=True)
    (tmp_path / "docs/iso/SOFTWARE_ARCHITECTURE.md").write_text("# SAD\n# Version History:\n# v9.9 2099-01-01 QĐ 999 thử\n", encoding="utf-8")
    (tmp_path / "docs/iso/SRS.md").write_text("SRS QĐ 1\n", encoding="utf-8")
    (tmp_path / "CLAUDE.md").write_text("QĐ 999\n", encoding="utf-8")
    loi = CD.sad_dong_bo_thieu(tmp_path)
    assert any("SRS" in x and "QĐ 999" in x for x in loi)
    assert not any(x.startswith("CLAUDE.md") for x in loi)
