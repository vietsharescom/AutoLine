"""Test scripts/backlog.py — backlog chuẩn ALN-nnn (ALN-RPT-006, Andy Tin #170 / #172). Repo thật phải sạch; lỗi giả phải bị bắt (canary)."""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
_s = importlib.util.spec_from_file_location("backlog", ROOT / "scripts" / "backlog.py")
BL = importlib.util.module_from_spec(_s)
_s.loader.exec_module(BL)
import progress  # noqa: E402

DOCS = {"EXP-001": {"version": "v1.0", "status": "DONE"}, "FID-001": {"version": "v0.1", "status": "DRAFT"}}


def _bl(*items):
    return {"items": [{"key": "ALN-001", "loai": "Epic", "cha": "P1", "ten": "e", "trang_thai": "To Do"}] + list(items)}


def test_repo_backlog_sach():
    assert BL.problems(BL.load(), progress.collect()) == []


def test_tu_tinh_trang_thai():
    bl = _bl({"key": "ALN-011", "loai": "Task", "cha": "ALN-001", "ten": "a", "trang_thai": "To Do", "kiem": ["exp:EXP-001"], "dod": "EXP-001 DONE"},
             {"key": "ALN-012", "loai": "Story", "cha": "ALN-001", "ten": "b", "trang_thai": "To Do", "blocked_by": ["ALN-013"], "dod": "FID-001 DONE",
              "kiem": ["fid:FID-001"]},
             {"key": "ALN-013", "loai": "Task", "cha": "ALN-012", "ten": "c", "trang_thai": "Waiting Andy"})
    it = BL.compute(bl, DOCS)
    assert it["ALN-011"]["st"] == "Done"                       # kiem dat -> Done
    assert it["ALN-012"]["st"] == "Blocked"                    # blocked_by chua Done -> Blocked
    assert it["ALN-001"]["st"] == "In Progress"                # epic: co viec Done / Waiting
    assert BL.problems(bl, DOCS) == []


def test_bat_loi():                                            # canary: ma trung, cha sai, blocked_by khong co, vong, Done khong bang chung, FID chua gan
    bl = _bl({"key": "ALN-011", "loai": "Task", "cha": "ALN-999", "ten": "a", "trang_thai": "Done"},
             {"key": "ALN-011", "loai": "Task", "cha": "ALN-001", "ten": "b", "trang_thai": "To Do"},
             {"key": "ALN-012", "loai": "Task", "cha": "ALN-001", "ten": "c", "trang_thai": "To Do", "blocked_by": ["ALN-013", "ALN-404"]},
             {"key": "ALN-013", "loai": "Task", "cha": "ALN-001", "ten": "d", "trang_thai": "To Do", "blocked_by": ["ALN-012"]},
             {"key": "ALN-014", "loai": "Task", "cha": "ALN-001", "ten": "e", "trang_thai": "Done", "kiem": ["fid:FID-001"]})
    e = " | ".join(BL.problems(bl, DOCS))
    for s in ("mã trùng ALN-011", "cha 'ALN-999'", "ALN-404 không có", "vòng phụ thuộc", "Done nhưng không có kiem", "ghi Done nhưng kiểm chưa đạt",
              "EXP-001 có tệp nhưng chưa gắn"):
        assert s in e, s


def test_html_co_bang_va_loc():
    h = BL.build_html(BL.load(), progress.collect())
    assert 'id="bl"' in h and "Waiting Andy" in h and 'id="bl-q"' in h
