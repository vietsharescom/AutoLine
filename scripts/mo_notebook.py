"""Hook PostToolUse (Andy Tin #2530): Claude ghi / sửa tệp .ipynb → tự mở tệp đó trong VS Code của Andy (`code -r`) để review từng ô.
Đọc JSON hook từ stdin; tệp khác .ipynb → bỏ qua. Không bao giờ chặn Claude (luôn exit 0)."""
import json
import shutil
import subprocess
import sys


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        d = json.load(sys.stdin)
        ti = d.get("tool_input") or {}
        f = ti.get("file_path") or ti.get("notebook_path") or (d.get("tool_response") or {}).get("filePath") or ""
        if not f.lower().endswith(".ipynb"):
            return 0
        code = shutil.which("code") or shutil.which("code.cmd")
        if code:
            subprocess.Popen([code, "-r", f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(json.dumps({"systemMessage": f"Đã mở notebook trong VS Code: {f}"}, ensure_ascii=False))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
