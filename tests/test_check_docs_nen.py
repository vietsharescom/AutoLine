"""ALN-361 (QĐ 389, Andy Tin #2546): check_docs đóng băng vi phạm cũ làm mức nền — vi phạm MỚI phải hiện và trả mã lỗi."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs as C  # noqa: E402


def test_tep_muc_nen_co_va_doc_duoc():
    nen = C.muc_nen()
    assert C.NEN.exists() and len(nen) > 1000, "thiếu configs/check_docs_nen.json"


def test_tach_moi_cu(monkeypatch):
    monkeypatch.setattr(C, "muc_nen", lambda: {"cũ A", "cũ B"})
    moi, cu = C.tach_nen(["cũ A", "mới X", "cũ B"])
    assert moi == ["mới X"] and sorted(cu) == ["cũ A", "cũ B"]


def test_main_chi_loi_khi_co_vi_pham_moi(monkeypatch, capsys):
    monkeypatch.setattr(C, "muc_nen", lambda: {"cũ A"})
    monkeypatch.setattr(C, "check", lambda: ["cũ A"])
    assert C.main([]) == 0
    monkeypatch.setattr(C, "check", lambda: ["cũ A", "mới X"])
    assert C.main([]) == 1
    assert "mới X" in capsys.readouterr().out
