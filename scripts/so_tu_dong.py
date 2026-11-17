"""Andy Tin #2288: tự sinh lại Sổ đặc tính V3 (Excel) + RPT-053 §0b mỗi khi một tệp nguồn đổi (Claude sửa hoặc Andy sửa tay).

Nguồn = mọi tệp trong `ref018_v3.so_cu()`: configs/ref018_v3/*.yaml · chuan_v02_khoa.yaml · taxonomy · spec_pack / feature card ·
script sinh · các script có ngưỡng viết cứng (ban_do_dac_ta.VIET_CUNG). Có tệp mới hơn Excel → chạy `ref018_v3.py --excel`
(~3 giây; sinh lại cả sheet DT00b bảng tổng + RPT-053 §0b link). Excel đang mở (khoá tệp) → in cảnh báo, không lỗi.
Gọi từ hook PostToolUse (Edit / Write) và UserPromptSubmit (như word_tu_dong.py). Luôn thoát 0 — không chặn phiên.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.stdin.read() if not sys.stdin.isatty() else None   # hook gửi JSON — không cần dùng
    except Exception:  # noqa: BLE001
        pass
    kw = dict(cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
              env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    c = subprocess.run([sys.executable, str(ROOT / "scripts/ref018_v3.py"), "--check"], **kw)
    if c.returncode == 0:
        return 0
    r = subprocess.run([sys.executable, str(ROOT / "scripts/ref018_v3.py"), "--excel"], **kw)
    if r.returncode == 0:
        print("[Sổ tự động] nguồn đặc tả đổi → đã sinh lại ALN-REF-018_V3_SO_DAC_TINH.xlsx (+ DT00b + RPT-053 §0b)")
    elif "PermissionError" in (r.stderr or ""):
        print("[Sổ tự động] Sổ Excel đang mở — đóng tệp, lần sau sẽ tự sinh lại")
    else:
        print(f"[Sổ tự động] lỗi sinh Sổ: {(r.stderr or '').strip().splitlines()[-1:]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
