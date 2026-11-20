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


def test_quyen_khi_ide_chen_the_dau_tin():
    """Tin #2573: VS Code chèn <ide_opened_file> vào đầu tin → 'commit' của Andy từng không mở quyền."""
    tin = ("<ide_opened_file>The user opened the file d:\\AutoLine\\scripts\\x.ipynb in the IDE. This may or may not be "
           "related to the current task.</ide_opened_file>commit")
    assert C.quyen_tu_tin(tin) == ["commit"]
    # lệnh nằm trong nội dung dán / nhắc hệ thống KHÔNG phải lệnh Andy
    assert C.quyen_tu_tin("<pasted_content id=1>commit</pasted_content id=1> xem giúp") == []
    assert C.quyen_tu_tin("<system-reminder>push</system-reminder>ok") == []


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


def test_chan_nham_phien66():
    """Hồi quy Tin #2563: lệnh chỉ đọc có chữ `.git/…pre-commit` từng bị chặn như commit."""
    for c in ("Test-Path .git/hooks/pre-commit", "Get-Content .git/hooks/pre-commit",
              "python scripts/git_pre_commit.py --help", "Get-ChildItem docs/records/del_cu",
              "Get-Content runs/rm_log.txt", "Select-String -Path x.md -Pattern 'rm'"):
        assert C.quyet("PowerShell", {"command": c}, set()) is None, c


def test_van_chan_cach_viet_khac():
    """Sửa chặn nhầm không được làm lọt lệnh thật."""
    for c in ("git -c user.name=x commit -m y", "git --no-pager commit -m y", "git -C D:/AutoLine commit -m y",
              "cd x; git commit -m y", "git.exe push", "Get-Date | git commit -F -", "(git commit -m y)"):
        assert C.quyet("PowerShell", {"command": c}, set()), c
    assert C.quyet("PowerShell", {"command": "git log --grep commit"}, set()) is None
    assert C.quyet("PowerShell", {"command": "x; Remove-Item a.md"}, set())
    assert C.quyet("Bash", {"command": "ls && rm a.md"}, set())


def test_lvl_chi_doc_qua_hook_dang_chay():
    """RPT-056 §J dòng 4: luật LVL chỉ đọc (hook_guard, chưa từng nối) nay chạy trong chan_hanh_dong — kể cả khi có cờ."""
    tat_ca = {"commit", "push", "xoa", "di_chuyen", "ghi_ngoai"}
    for c in (r"Remove-Item D:\LineVue_Label\x.txt", r"Set-Content D:\Auto_Label\a.md x", "rm -rf /d/LineVue_Label/runs"):
        assert "CHỈ ĐỌC" in (C.quyet("PowerShell", {"command": c}, tat_ca) or ""), c
    for c in (r"Get-Content D:\LineVue_Label\PROJECT_STATUS.md", r"git -C D:\LineVue_Label log --oneline -3"):
        assert C.quyet("PowerShell", {"command": c}, set()) is None, c


def test_pre_commit_in_tieng_viet_khi_git_goi():
    """Tin #2575: git gọi hook KHÔNG có PYTHONIOENCODING → print tiếng Việt gãy (cp1252) → commit bị huỷ."""
    import os
    import subprocess
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8")}
    r = subprocess.run([sys.executable, "-c", "import git_pre_commit as g; g.stdout_utf8(); print('[pre-commit] chạy toàn bộ test')"],
                       cwd=ROOT / "scripts", env=env, capture_output=True)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")[-300:]
    assert "chạy toàn bộ test" in r.stdout.decode("utf-8")


def test_ghi_ngoai_du_an():
    assert C.quyet("Write", {"file_path": r"C:\Windows\x.txt"}, set())
    assert C.quyet("Write", {"file_path": str(ROOT / "docs/x.md")}, set()) is None
    assert C.quyet("Write", {"file_path": r"C:\Users\PC\AppData\Local\Temp\claude\a\scratchpad\x.py"}, set()) is None
    assert C.quyet("Edit", {"file_path": str(Path.home() / ".claude/projects/d--AutoLine/memory/MEMORY.md")}, set()) is None


# ---- cờ duyệt theo phiên (Tin #2598 / #2602)
def test_co_duyet_rieng_tung_phien(tmp_path):
    """Tin #2598: phiên B (Andy gõ 'end') ghi đè cờ chung → quyền 'cho phép ghi ngoài' của phiên A mất. Nay mỗi phiên một tệp."""
    goc = tmp_path / "duyet.json"
    assert C.ghi_co("cho phép ghi ngoài", "phien-A", goc) == ["ghi_ngoai"]
    assert C.ghi_co("end", "phien-B", goc) == []
    assert C.doc_co("phien-A", goc) == {"ghi_ngoai"}, "phiên B không được xoá quyền của phiên A"
    assert C.doc_co("phien-B", goc) == set()
    assert C.doc_co("phien-C", goc) == set(), "phiên chưa có tin nào → không quyền (không lùi về tệp chung)"
    C.ghi_co("commit", None, goc)                       # chạy tay, không session_id → tệp chung
    assert C.doc_co("phien-C", goc) == set(), "cờ tệp chung không mở quyền cho phiên có session_id"
    assert C.doc_co(None, goc) == {"commit"}
    assert C.tep_co("../../x", goc).parent == tmp_path / "duyet", "session_id lạ không thoát khỏi thư mục cờ"


def test_hook_pretooluse_doc_co_dung_phien(tmp_path, monkeypatch, capsys):
    """Đường hook thật: PreToolUse nhận session_id trong JSON stdin → đọc cờ của đúng phiên đó."""
    import io
    import json
    monkeypatch.setattr(C, "CO", tmp_path / "duyet.json")
    monkeypatch.setattr(C, "CO_PHIEN", tmp_path / "duyet")
    monkeypatch.setattr(C, "NHAT_KY", tmp_path / "chan.jsonl")
    C.ghi_co("cho phép ghi ngoài", "A")
    C.ghi_co("end", "B")
    vao = {"tool_name": "Write", "tool_input": {"file_path": r"D:\ISO\x.md"}}

    def chay(sid):
        class _In:
            buffer = io.BytesIO(json.dumps(dict(vao, session_id=sid)).encode("utf-8"))
        monkeypatch.setattr(C.sys, "stdin", _In)
        monkeypatch.setattr(C, "ghi_nhat_ky_chan", lambda *a, **k: None)
        C.main()
        return capsys.readouterr().out
    assert chay("A") == "", "phiên A có quyền ghi ngoài → cho qua"
    assert '"deny"' in chay("B"), "phiên B không có quyền → chặn"


# ---- dòng nhắc hàng đợi (lỗi "trống" sai mọi tin 19/11)
def test_dong_nhac_hang_doi_dang_moi():
    st = ("## HÀNG ĐỢI PHIÊN (…)\n| # | Việc | Giao lúc | Trạng thái |\n|---|---|---|---|\n"
          "| (phiên 65) 2 · Tin #2 | việc B | 2026-11-19 | ĐANG LÀM — x |\n"
          "| (phiên 65) 1 · Tin #1 | việc A | 2026-11-19 | ĐANG CHỜ ANDY KIỂM |\n"
          "| (phiên 64) 9 · Tin #0 | việc cũ | 2026-11-18 | XONG |\n")
    q = S.queue(st)
    assert "trống" not in q and "tổng 2 việc" in q and "ĐANG LÀM: #(phiên 65) 2" in q


def test_dong_nhac_viec_xong_co_chu_cho_khong_bi_dem():
    """Phiên 66: ô 'XONG bảng … · CHỜ: làm nhóm A' từng bị đếm là việc CHỜ (dòng nhắc sai + vượt ngân sách mỗi tin)."""
    st = ("## HÀNG ĐỢI PHIÊN (…)\n| # | Việc | Giao lúc | Trạng thái |\n|---|---|---|---|\n"
          "| (phiên 66) 2 · Tin #2 | việc B | 2026-11-19 | ĐANG CHỜ — sau A |\n"
          "| (phiên 66) 1 · Tin #1 | việc A | 2026-11-19 | XONG bảng · CHỜ: làm tiếp |\n")
    q = S.queue(st)
    assert "CHỜ: #(phiên 66) 2" in q and "(phiên 66) 1" not in q


def test_dong_nhac_hang_doi_file_that_khong_trong():
    st = S._read(S.STATUS)
    if "(phiên " in st:
        assert "trống" not in S.queue(st)
