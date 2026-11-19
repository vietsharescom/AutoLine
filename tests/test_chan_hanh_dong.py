"""RPT-056 GĐ 1 (QĐ 390 / 391 / 392, Andy Tin #2558): máy bảo vệ quyền Andy (K4) + dòng nhắc hàng đợi đúng."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chan_hanh_dong as C  # noqa: E402
import session_digest as S  # noqa: E402


# ---- quyền từ tin Andy: chỉ lệnh rõ ràng mới mở quyền
def test_quyen_tu_tin():
    assert C.quyen_tu_tin("commit") == ["commit"]
    assert C.quyen_tu_tin("Commit, bỏ COPILOT.md") == ["commit"]
    assert C.quyen_tu_tin("đồng ý xoá tệp tạm") == ["xoa"]
    assert C.quyen_tu_tin("push") == ["push"]
    # câu bàn luận có chữ commit KHÔNG phải lệnh (Tin #2557)
    assert C.quyen_tu_tin("2. khi nào cần commit claude báo andy") == []
    assert C.quyen_tu_tin("quyết định 3 và quyết định 4 ok") == []
    assert C.quyen_tu_tin(None) == []


# ---- chặn / cho qua
def test_chan_commit_push_khi_khong_co_quyen():
    assert C.quyet("PowerShell", {"command": "git commit -m x"}, set())
    assert C.quyet("Bash", {"command": "git add -A && git commit -m 'x'"}, set())
    assert C.quyet("Bash", {"command": "git push origin master"}, set())
    assert C.quyet("PowerShell", {"command": "git commit -m x"}, {"commit"}) is None
    assert C.quyet("Bash", {"command": "git push"}, {"commit"}), "quyền commit KHÔNG mở push"


def test_no_verify_luon_chan():
    assert C.quyet("Bash", {"command": "git commit --no-verify -m x"}, {"commit"})


def test_chan_xoa_di_chuyen_ngoai_scratchpad():
    assert C.quyet("PowerShell", {"command": "Remove-Item docs/x.md"}, set())
    assert C.quyet("Bash", {"command": "rm -rf runs/STAGE1"}, set())
    assert C.quyet("PowerShell", {"command": "Move-Item a.md b.md"}, set())
    assert C.quyet("Bash", {"command": "git rm scripts/x.py"}, set())
    assert C.quyet("PowerShell", {"command": "Remove-Item docs/x.md"}, {"xoa"}) is None
    sp = r"C:\Users\PC\AppData\Local\Temp\claude\abc\scratchpad\nbhinh\*.png"
    assert C.quyet("PowerShell", {"command": f"Remove-Item {sp}"}, set()) is None


def test_lenh_thuong_khong_bi_chan():
    for c in ("git status --short", "git diff --stat", "git log --oneline -5", "python -m pytest tests -q",
              "Get-ChildItem runs", "python scripts/check_docs.py", "git worktree prune"):
        assert C.quyet("PowerShell", {"command": c}, set()) is None, c


def test_ghi_ngoai_du_an():
    assert C.quyet("Write", {"file_path": r"C:\Windows\x.txt"}, set())
    assert C.quyet("Write", {"file_path": str(ROOT / "docs/x.md")}, set()) is None
    assert C.quyet("Write", {"file_path": r"C:\Users\PC\AppData\Local\Temp\claude\a\scratchpad\x.py"}, set()) is None
    assert C.quyet("Edit", {"file_path": str(Path.home() / ".claude/projects/d--AutoLine/memory/MEMORY.md")}, set()) is None


# ---- dòng nhắc hàng đợi (lỗi "trống" sai mọi tin 19/11)
def test_dong_nhac_hang_doi_dang_moi():
    st = ("## HÀNG ĐỢI PHIÊN (…)\n| # | Việc | Giao lúc | Trạng thái |\n|---|---|---|---|\n"
          "| (phiên 65) 2 · Tin #2 | việc B | 2026-11-19 | ĐANG LÀM — x |\n"
          "| (phiên 65) 1 · Tin #1 | việc A | 2026-11-19 | ĐANG CHỜ ANDY KIỂM |\n"
          "| (phiên 64) 9 · Tin #0 | việc cũ | 2026-11-18 | XONG |\n")
    q = S.queue(st)
    assert "trống" not in q and "tổng 2 việc" in q and "ĐANG LÀM: #(phiên 65) 2" in q


def test_dong_nhac_hang_doi_file_that_khong_trong():
    st = S._read(S.STATUS)
    if "(phiên " in st:
        assert "trống" not in S.queue(st)
