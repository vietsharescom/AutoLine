"""Andy Tin #2219: tự vẽ lại PNG lưu đồ kiến trúc đích mỗi khi tệp nguồn mermaid (.mmd) được cập nhật.

Cặp nguồn → ảnh ở `CAP` (sửa ở đây khi đổi tệp nguồn). .mmd mới hơn ảnh đầu tiên (hoặc ảnh chưa có) → vẽ bằng Edge headless +
mermaid 10.9.1 (cùng cách `gan_ma_sheet_luu_do.py`), cắt nền trắng thừa, chép sang mọi ảnh trong danh sách.
Gọi từ hook PostToolUse (Edit / Write) + UserPromptSubmit (bắt cả Andy sửa tay). Luôn thoát 0 — không chặn phiên.
    python scripts/ve_luu_do_tu_dong.py            # kiểm + vẽ lại ảnh cũ
    python scripts/ve_luu_do_tu_dong.py --ep       # vẽ lại tất cả
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ND = "docs/records/Andy_Note/"
# nguồn .mmd → các ảnh .png sinh từ nó (ảnh đầu = ảnh chính để so thời gian)
CAP = {
    ND + "KIEN_TRUC_DICH_QD319.mmd": [ND + "KIEN_TRUC_DICH_QD319.png", ND + "KIEN_TRUC_DICH_QD319_final.png"],
}
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def ve(mmd: Path, png: Path) -> str:
    src = mmd.read_text(encoding="utf-8").replace("</", "<\\/").replace("`", "'")
    html = mmd.with_name("_ve_tu_dong_tam.html")
    html.write_text(f"""<!doctype html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<style>body{{margin:0;background:#fafafa}}</style></head><body><div class="mermaid" id="m"></div>
<script>document.getElementById('m').textContent = `{src}`;
mermaid.initialize({{startOnLoad:true, maxTextSize:200000, securityLevel:'loose', fontFamily:'Segoe UI, Arial, sans-serif', themeVariables:{{fontFamily:'Segoe UI, Arial, sans-serif'}}, flowchart:{{useMaxWidth:false}}}});</script></body></html>""",
                    encoding="utf-8")
    tam = png.with_name(png.stem + "_tam_ve.png")
    try:
        r = subprocess.run([str(EDGE), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=5000,6200",
                            "--force-device-scale-factor=1.6", "--virtual-time-budget=20000", f"--screenshot={tam}", html.as_uri()],
                           capture_output=True, text=True, timeout=180)
    finally:
        html.unlink(missing_ok=True)
    if r.returncode != 0 or not tam.exists():
        tam.unlink(missing_ok=True)
        return f"lỗi Edge (mã {r.returncode})"
    from PIL import Image
    im = Image.open(tam)
    bb = Image.eval(im.convert("L"), lambda v: 255 if v < 245 else 0).getbbox()
    if not bb or (bb[2] - bb[0]) < 200:                    # ảnh gần như trắng = mermaid lỗi cú pháp / không tải được
        im.close()
        tam.unlink(missing_ok=True)
        return "ảnh trắng — kiểm cú pháp .mmd hoặc mạng (mermaid tải từ cdn.jsdelivr.net); ảnh cũ giữ nguyên"
    im.crop((max(bb[0] - 20, 0), max(bb[1] - 20, 0), bb[2] + 20, bb[3] + 20)).save(png)
    im.close()
    tam.unlink(missing_ok=True)
    return ""


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        if not sys.stdin.isatty():
            sys.stdin.read()                                 # hook gửi JSON — không cần dùng
    except Exception:  # noqa: BLE001
        pass
    ep = "--ep" in argv
    for nguon, anh in CAP.items():
        mmd, chinh = ROOT / nguon, ROOT / anh[0]
        if not mmd.exists():
            continue
        if not ep and chinh.exists() and chinh.stat().st_mtime >= mmd.stat().st_mtime:
            continue
        loi = ve(mmd, chinh)
        if loi:
            print(f"[Lưu đồ tự động] {mmd.name}: {loi}")
            continue
        for a in anh[1:]:
            shutil.copy2(chinh, ROOT / a)
        print(f"[Lưu đồ tự động] đã vẽ lại {', '.join(Path(a).name for a in anh)} từ {mmd.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
