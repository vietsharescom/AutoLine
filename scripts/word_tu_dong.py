"""Andy Tin #2217: tự sinh lại Word mỗi khi bản .md kế hoạch được cập nhật (bởi Claude hoặc Andy sửa tay).

Danh sách tệp: `check_docs.SAD_WORD` (KE_HOACH_CHUAN v1.6 · TASK v0.2). Tệp .docx cũ hơn .md (hoặc chưa có) → sinh lại bằng
`scripts/md2docx.py`; TASK đổi → sinh lại Gantt trước (hình nhúng trong Word). Word đang mở (khoá tệp) → in cảnh báo, không lỗi.
Gọi từ hook PostToolUse (Edit / Write) và UserPromptSubmit (bắt cả lúc Andy sửa tay). Luôn thoát 0 — không chặn phiên.
    python scripts/word_tu_dong.py            # kiểm + sinh lại tệp cũ
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_docs import SAD_WORD  # noqa: E402


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.stdin.read() if not sys.stdin.isatty() else None   # hook gửi JSON — không cần dùng
    except Exception:  # noqa: BLE001
        pass
    for goc in SAD_WORD:
        md, dx = ROOT / (goc + ".md"), ROOT / (goc + ".docx")
        if not md.exists() or (dx.exists() and dx.stat().st_mtime >= md.stat().st_mtime):
            continue
        if "CHI_TIET_TASK" in md.name:
            subprocess.run([sys.executable, str(ROOT / "scripts/gantt_task.py")], cwd=ROOT, capture_output=True)
        r = subprocess.run([sys.executable, str(ROOT / "scripts/md2docx.py"), str(dx), str(md)], cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0:
            print(f"[Word tự động] đã sinh lại {dx.name}")
        elif "PermissionError" in (r.stderr or ""):
            print(f"[Word tự động] {dx.name} đang mở trong Word — đóng tệp, lần sau sẽ tự sinh lại")
        else:
            print(f"[Word tự động] lỗi sinh {dx.name}: {(r.stderr or '').strip().splitlines()[-1:]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
