"""RPT-056 GĐ 1 (QĐ 390 / 392): git pre-commit — test đỏ thì KHÔNG cho commit (G5). check_docs chỉ IN cảnh báo vi phạm MỚI,
không chặn (QĐ 275: test hồ sơ chỉ báo). Gọi từ .git/hooks/pre-commit. Bỏ qua hook bằng --no-verify bị hook Claude chặn.
    python scripts/git_pre_commit.py
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def stdout_utf8() -> None:
    """Phiên 66 (Tin #2575): git gọi hook không có PYTHONIOENCODING → stdout cp1252 trên Windows → dòng in tiếng Việt đầu
    tiên gãy (UnicodeEncodeError), hook thoát lỗi, commit bị huỷ dù test chưa chạy. Ép UTF-8 trước mọi print."""
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass


def main() -> int:
    stdout_utf8()
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    print("[pre-commit] chạy toàn bộ test (~2–3 phút) …", flush=True)
    t = subprocess.run([sys.executable, "-m", "pytest", "tests", "-q", "-x", "-p", "no:cacheprovider"], cwd=ROOT, env=env)
    c = subprocess.run([sys.executable, "scripts/check_docs.py"], cwd=ROOT, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    print("[pre-commit] " + ((c.stdout or "").strip().splitlines() or ["check_docs: ?"])[-1] + " (chỉ cảnh báo, không chặn — QĐ 275)")
    if t.returncode != 0:
        print("[pre-commit] TEST ĐỎ → KHÔNG commit. Sửa test rồi commit lại.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
