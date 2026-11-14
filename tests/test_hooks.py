"""Co che nhac + chan (docs/iso/AIMS_MANUAL.md §8.4): the nhac doc dung tu so tay; chan ghi ngoai du an (canary)."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


digest = _load("session_digest")
guard = _load("hook_guard")


def test_digest_has_working_on_and_full_card():
    text = digest.build()
    assert "WORKING_ON:" in text and "khong tim thay" not in text
    for layer in ("0 KHÔNG CHẶN", "1 TRUNG THỰC", "2 HỎI ANDY TRƯỚC", "3 LUÔN GIỮ", "4 HƯỚNG", "5 GHI"):   # thẻ QĐ 275 (Andy #1362)
        assert layer in text
    assert "THIEU" not in text


def test_digest_json_is_valid_hook_output():
    out = json.loads(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": digest.build()}}))
    assert out["hookSpecificOutput"]["additionalContext"].startswith("[ALN memory digest]")


def test_remind_line_present():
    line = digest._block(digest._read(digest.MANUAL), "REMIND-LINE")
    assert line.startswith("[ALN nhắc]") and len(line) < 300


def test_queue_lists_doing_and_waiting():
    st = ("## HÀNG ĐỢI PHIÊN (x)\n| # | Việc | Giao lúc | Trạng thái |\n|---|---|---|---|\n"
          "| 1 | duyệt SRS | 09:00 | XONG |\n| 2 | viết FID-001 | 09:05 | ĐANG LÀM |\n| 3 | đo Qwen3-VL | 09:20 | CHỜ |\n## KHÁC\n")
    q = digest.queue(st)
    assert "ĐANG LÀM: #2 viết FID-001" in q and "CHỜ: #3 đo Qwen3-VL" in q and "tổng 3" in q
    assert "trống" in digest.queue("## HÀNG ĐỢI PHIÊN\n| # | Việc |\n|---|---|\n")


def test_guard_blocks_write_outside_project():                       # canary: phai bat duoc
    code, msg = guard.check_path({"tool_input": {"file_path": "D:\\OTHER_PROJECT\\docs\\records\\X.md"}})
    assert code == 2 and "CHẶN" in msg


def test_guard_payload_with_bom_still_blocks_and_garbage_blocks():
    raw = '\ufeff{"tool_input": {"file_path": "D:\\\\OTHER_PROJECT\\\\x.md"}}'.encode("utf-8")
    assert guard.check_path(guard.parse_payload(raw))[0] == 2                    # BOM khong lam lot
    assert guard.check_path(guard.parse_payload(b"{khong phai json"))[0] == 2    # doc loi -> chan, khong cho qua


def test_guard_allows_claude_tmp_only(tmp_path):                     # CA-001: thu muc tam cua Claude duoc ghi
    tmp = tmp_path / "claude"
    assert guard.check_path({"tool_input": {"file_path": str(tmp / "sess" / "scratchpad" / "msg.txt")}}, tmp=tmp)[0] == 0
    assert guard.check_path({"tool_input": {"file_path": str(tmp_path / "khac.txt")}}, tmp=tmp)[0] == 2       # canh claude\ -> chan
    assert guard.check_path({"tool_input": {"file_path": str(tmp / ".." / "khac.txt")}}, tmp=tmp)[0] == 2      # ..\ thoat ra -> chan
    assert guard.check_path({"tool_input": {"file_path": "D:\\OTHER_PROJECT\\x.md"}}, tmp=tmp)[0] == 2            # du an khac van chan
    assert guard.CLAUDE_TMP.name == "claude"


def test_guard_detects_git_commit_variants():                       # CA-002: `git -C .. commit` tung lot hook
    for cmd in ("git commit -m x", "git -C D:\\AutoLine commit --dry-run", "git -C \"D:\\a b\" commit",
                "$x = 1; git commit -F m.txt", "cd /d/AutoLine && git push", "git --no-pager -c a=b commit",
                "\"C:\\Program Files\\Git\\bin\\git.exe\" commit", "GIT COMMIT"):
        assert guard.is_git_commit(cmd), cmd
    for cmd in ("git status --short", "git -C D:\\OTHER_PROJECT log --oneline -1", "git log --grep commit",
                "python -m pytest tests -q", "", "git diff --stat"):
        assert not guard.is_git_commit(cmd), cmd


def test_guard_blocks_shell_writes_to_readonly_projects():       # canary QĐ 170 câu 5–6: LVL + Auto_Label chỉ đọc
    for cmd in ("Remove-Item -Recurse D:\\LineVue_Label\\runs\\x", "rm -rf /d/Auto_Label/data/raw/x",
                "Move-Item D:\\Auto_Label\\models\\sam3 D:\\AutoLine\\models", "echo x > D:\\LineVue_Label\\a.txt",
                "Set-Content -Path 'D:/LineVue_Label/PROJECT_STATUS.md' -Value x", "git -C D:\\LineVue_Label commit -m x",
                "cd D:\\LineVue_Label; git add .", "Copy-Item D:\\AutoLine\\x.md D:\\LineVue_Label\\docs\\x.md",
                "python -c \"open(r'D:\\Auto_Label\\x.txt','w').write('1')\"", "New-Item -ItemType Directory D:\\Auto_Label\\tmp",
                "$a = 1; del d:\\auto_label\\x.json", "Get-Content D:\\AutoLine\\a.md | Tee-Object D:\\LineVue_Label\\a.md",
                "python x.py | Out-File D:\\Auto_Label\\log.txt"):
        assert guard.check_readonly(cmd)[0] == 2, cmd
    for cmd in ("Get-ChildItem D:\\LineVue_Label\\docs", "Get-Content -Encoding UTF8 D:\\Auto_Label\\README.md",
                "git -C D:\\LineVue_Label log --oneline -5", "Copy-Item D:\\LineVue_Label\\docs\\a.md D:\\AutoLine\\docs\\a.md",
                "python -c \"print(open(r'D:\\LineVue_Label\\x.md',encoding='utf-8').read())\"", "Remove-Item D:\\AutoLine\\tmp.txt",
                "Get-Content D:\\LineVue_Label\\README.md | Select-String md", "ls D:\\LineVue_Label_backup_ref", "",
                "python s.py \"D:\\LineVue_Label\" \"D:\\AutoLine\" | Tee-Object C:\\Users\\PC\\AppData\\Local\\Temp\\claude\\o.tsv"):
        assert guard.check_readonly(cmd)[0] == 0, cmd


def test_guard_path_junction_and_dotdot(tmp_path):                # GPT R4 (tin #50): `..` + junction / symlink thoát ra phải bị chặn
    import pytest
    root, out = tmp_path / "root", tmp_path / "ngoai"
    root.mkdir()
    out.mkdir()
    assert guard.inside(str(root / "a" / ".." / ".." / "ngoai" / "x.txt"), root) is False
    link = root / "lien_ket"
    try:
        import _winapi
        _winapi.CreateJunction(str(out), str(link))
    except (ImportError, OSError):
        try:
            link.symlink_to(out, target_is_directory=True)
        except OSError:
            pytest.skip("không tạo được junction / symlink trên máy này")
    assert guard.inside(str(link / "x.txt"), root) is False
    assert guard.inside(str(root / "trong.txt"), root) is True


def test_guard_git_tag_branch_list_is_read():                     # canary M6 (ALN-RPT-002): liệt kê tag / branch = đọc
    for cmd in ("git -C D:\\LineVue_Label tag --list 'lvl-*'", "git -C D:\\LineVue_Label tag -l", "git -C D:\\LineVue_Label tag",
                "git -C D:\\LineVue_Label branch -a", "git -C D:\\LineVue_Label branch | Select-String main"):
        assert guard.check_readonly(cmd)[0] == 0, cmd
    for cmd in ("git -C D:\\LineVue_Label tag v9", "git -C D:\\LineVue_Label tag -d lvl-v1.5-final",
                "git -C D:\\LineVue_Label branch moi", "git -C D:\\LineVue_Label branch -D main",
                "git -C D:\\LineVue_Label tag --list; git -C D:\\LineVue_Label commit -m x"):
        assert guard.check_readonly(cmd)[0] == 2, cmd


def test_guard_allows_inside_and_relative():
    assert guard.check_path({"tool_input": {"file_path": str(ROOT / "docs" / "iso" / "SRS.md")}})[0] == 0
    assert guard.check_path({"tool_input": {"file_path": "docs/iso/SRS.md"}})[0] == 0
    assert guard.check_path({})[0] == 0
