#!/usr/bin/env python3
"""Chan bang code (docs/iso/AIMS_MANUAL.md §8.4). Doc JSON cua hook PreToolUse tu stdin.
  python scripts/hook_guard.py path    -> chan Edit / Write / NotebookEdit ngoai D:\\AutoLine (L3);
                                          cho qua thu muc tam cua Claude (%TEMP%\\claude\\, CA-001)
  python scripts/hook_guard.py commit  -> moi lenh Bash / PowerShell: (1) chan lenh GHI vao du an chi doc (LVL, Auto_Label —
                                          QD 170 cau 5-6; heuristic, AIMS §8.4); (2) neu la git [-C ..] commit|push thi chay
                                          pytest (gom check_docs); chan neu do (L2, L4; CA-002)
Ma thoat 2 = chan (Claude Code dua stderr cho Claude); 0 = cho qua."""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Thu muc tam cua Claude Code (scratchpad, vd C:\Users\..\AppData\Local\Temp\claude\..) — ngoai du an nhung duoc ghi (CA-001)
CLAUDE_TMP = Path(tempfile.gettempdir()) / "claude"


def parse_payload(raw: bytes) -> dict:
    """JSON cua hook; bo BOM (PowerShell 5.1 them BOM khi pipe). Loi doc -> {'_unreadable': True} de che do path CHAN thay vi cho qua."""
    text = raw.decode("utf-8-sig", errors="replace").strip().lstrip("﻿")
    if not text:
        return {}
    try:
        return json.loads(text)
    except ValueError:
        return {"_unreadable": True}


def _payload() -> dict:
    try:
        return parse_payload(sys.stdin.buffer.read())
    except OSError:
        return {"_unreadable": True}


def inside(path_str: str, root: Path = ROOT) -> bool:
    if not path_str:
        return True
    p = Path(path_str)
    if not p.is_absolute():
        p = root / p
    try:
        p.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def check_path(payload: dict, root: Path = ROOT, tmp: Path = CLAUDE_TMP) -> tuple:
    if payload.get("_unreadable"):
        return 2, "[ALN L3 CHẶN] Không đọc được dữ liệu hook (JSON lỗi) — chặn để an toàn; báo Andy kiểm .claude/settings.json."
    ti = payload.get("tool_input") or {}
    target = ti.get("file_path") or ti.get("notebook_path") or ""
    if inside(target, root) or (target and Path(target).is_absolute() and inside(target, tmp)):
        return 0, ""
    return 2, (f"[ALN L3 CHẶN] Không ghi ngoài {root}: {target}. Dự án khác chỉ được ĐỌC từ phiên ALN "
               "(AIMS_MANUAL §8, L3). Cần sửa ở dự án khác → ghi việc trong PROJECT_STATUS, làm trong phiên của dự án đó.")


# git [tuy chon toan cuc: -C <dir>, -c k=v, --x[=y], -p ...] commit|push — CA-002: "if": "Bash(git commit*)" chi khop tien to,
# `git -C D:\AutoLine commit` lot hook -> tu doc lenh tu payload, khong dua vao "if" cua settings.json
_ARG = r"""(?:"[^"]*"|'[^']*'|\S+)"""
GIT_COMMIT_RE = re.compile(r"\bgit(?:\.exe)?[\"']?(?:\s+(?:-[Cc]\s+" + _ARG + r"|--?[\w-]+(?:=" + _ARG + r")?))*\s+(?:commit|push)\b",
                           re.IGNORECASE)


def is_git_commit(command: str) -> bool:
    return bool(GIT_COMMIT_RE.search(command or ""))


# Du an chi doc (QD 170 cau 5-6): Edit / Write da bi chan boi check_path (ngoai ROOT); day chan lenh shell ghi vao do.
# Heuristic — bat cac kieu ghi thuong gap; script python chay tu tep khac van lot (ghi ro o AIMS §8.4).
READONLY_NAMES = ("LineVue_Label", "Auto_Label")
_RO = r"""(?:[A-Za-z]:|/[A-Za-z])[\\/]+(?:""" + "|".join(READONLY_NAMES) + r""")(?![\w-])"""
READONLY_RE = re.compile(_RO, re.IGNORECASE)
ABS_PATH_RE = re.compile(r"""(?:[A-Za-z]:|/[A-Za-z])[\\/]+[^\s"';|&<>]*""")
_START = r"(?:^|[;&|\n({]|\$\()\s*"
WRITE_CMD_RE = re.compile(_START + r"(?:Remove-Item|rm|rmdir|rd|del|erase|Move-Item|mv|move|Rename-Item|ren|Set-Content|Add-Content|"
                          r"Clear-Content|New-Item|ni|mkdir|md|touch|truncate|sed\s+-i)\b", re.IGNORECASE)
# chep / ghi-ra-dich: chi chan khi DICH (duong dan tuyet doi cuoi) nam trong du an chi doc (doc LVL roi ghi scratchpad -> cho qua)
COPY_CMD_RE = re.compile(_START + r"(?:Copy-Item|cp|copy|cpi|robocopy|xcopy|tee|Tee-Object|Out-File)\b", re.IGNORECASE)
REDIRECT_RE = re.compile(r">{1,2}\s*[\"']?" + _RO, re.IGNORECASE)
PY_WRITE_RE = re.compile(r"write_text|write_bytes|shutil\.(?:rmtree|move)|os\.(?:remove|unlink|rename|replace|makedirs|mkdir|rmdir)|"
                         r"\.unlink\(|\.mkdir\(|\.rename\(|\.rmdir\(|open\([^)]*[\"'][wax]", re.IGNORECASE)
GIT_WRITE_RE = re.compile(r"\bgit(?:\.exe)?[\"']?(?:\s+(?:-[Cc]\s+" + _ARG + r"|--?[\w-]+(?:=" + _ARG + r")?))*\s+"
                          r"(?:commit|push|pull|fetch|add|rm|mv|reset|checkout|switch|restore|clean|stash|merge|rebase|tag|branch|"
                          r"gc|init|apply|am|cherry-pick|revert|config|lfs)\b", re.IGNORECASE)
# `git tag` / `git branch` chi LIET KE = DOC (M6, ALN-RPT-002): khong doi so · co -l / --list (mau ten theo sau duoc) · hoac chi co co liet ke
_GIT_LIST_DANGER = {"-d", "-D", "--delete", "-m", "-M", "--move", "-c", "-C", "--copy", "-f", "--force", "-s", "-u", "-F",
                    "-t", "--track", "--set-upstream-to", "--unset-upstream", "--edit-description"}
_GIT_LIST_FLAGS = {"branch": {"-a", "--all", "-r", "--remotes", "-v", "-vv", "--verbose", "--merged", "--no-merged", "--show-current"},
                   "tag": {"--merged", "--no-merged"}}


def _git_list_only(sub: str) -> bool:
    """sub bat dau bang 'tag' / 'branch' (tieu lenh git). True neu chi liet ke."""
    toks = re.split(r"[|;&\n)]", sub, maxsplit=1)[0].split()
    if not toks or toks[0].lower() not in _GIT_LIST_FLAGS:
        return False
    args = toks[1:]
    if any(a in _GIT_LIST_DANGER or a.split("=")[0] in _GIT_LIST_DANGER for a in args):
        return False
    if not args or any(a in ("-l", "--list") for a in args):
        return True
    ok, i = _GIT_LIST_FLAGS[toks[0].lower()], 0
    while i < len(args):
        a = args[i]
        if a in ("--contains", "--no-contains", "--points-at"):
            i += 2
            continue
        if not (a in ok or a.startswith("--sort=") or re.fullmatch(r"-n\d*", a) or a.startswith("--format=")):
            return False
        i += 1
    return True


def readonly_violation(command: str) -> str:
    """Tra ve ly do neu lenh ghi / xoa / chuyen trong du an chi doc; '' neu cho qua. Doc (ls, cat, Get-ChildItem, git log...) cho qua."""
    cmd = command or ""
    if not READONLY_RE.search(cmd):
        return ""
    if REDIRECT_RE.search(cmd):
        return "chuyen huong > vao du an chi doc"
    if WRITE_CMD_RE.search(cmd):
        return "lenh ghi / xoa / chuyen co duong dan du an chi doc"
    for m in GIT_WRITE_RE.finditer(cmd):
        sub = cmd[m.end() - len(m.group(0).split()[-1]):]                # tu tieu lenh git tro di
        if not _git_list_only(sub):
            return "lenh git co ghi trong du an chi doc"
    if PY_WRITE_RE.search(cmd):
        return "ma ghi tep (python) co duong dan du an chi doc"
    if COPY_CMD_RE.search(cmd):
        paths = ABS_PATH_RE.findall(cmd)
        if paths and READONLY_RE.match(paths[-1]):                  # duong dan tuyet doi cuoi = dich chep
            return "chep VAO du an chi doc (dich la duong dan cuoi)"
    return ""


def check_readonly(command: str) -> tuple:
    why = readonly_violation(command)
    if not why:
        return 0, ""
    names = " / ".join(READONLY_NAMES)
    return 2, (f"[ALN L3 CHẶN] {why}: {names} CHỈ ĐỌC (QĐ 170 câu 5–6, AIMS_MANUAL §8.4). "
               "Cần đổi ở đó → hỏi Andy (mở lại LVL = QĐ mới).")


def check_commit(root: Path = ROOT) -> tuple:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "-m", "pytest", "tests", "-q"], cwd=root, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    if r.returncode == 0:
        return 0, ""
    tail = "\n".join((r.stdout + r.stderr).strip().splitlines()[-15:])
    return 2, ("[ALN L2/L4 CHẶN commit/push] pytest (gồm check_docs) đang đỏ — sửa trước, rồi hỏi Andy. "
               "AIMS_MANUAL §8.4, §9.\n" + tail)


def main(argv) -> int:
    mode = argv[0] if argv else ""
    if mode == "path":
        code, msg = check_path(_payload())
    elif mode == "commit":
        payload = _payload()
        command = (payload.get("tool_input") or {}).get("command", "")
        code, msg = check_readonly(command)
        if code:
            pass
        elif payload.get("_unreadable") or is_git_commit(command):    # doc loi -> van chay pytest (an toan)
            code, msg = check_commit()
        else:
            code, msg = 0, ""
    else:
        print("usage: hook_guard.py path|commit", file=sys.stderr)
        return 0
    if msg:
        print(msg, file=sys.stderr)
    return code


if __name__ == "__main__":
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
