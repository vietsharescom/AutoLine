"""Andy Tin #1795: ghi mã sheet Sổ đặc tính V3 (DTnn, configs/ref018_v3/ma_sheet.yaml) lên đúng ô lưu đồ KIEN_TRUC_DICH_QD319.mmd
rồi vẽ lại PNG (Edge headless + mermaid). Chạy lại được: dòng "📗 …" cũ bị xoá trước khi ghi.

    python scripts/gan_ma_sheet_luu_do.py            # sửa .mmd + vẽ .png
    python scripts/gan_ma_sheet_luu_do.py --khong-ve # chỉ sửa .mmd
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MMD = ROOT / "docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.mmd"
PNG = MMD.with_suffix(".png")
MS = ROOT / "configs/ref018_v3/ma_sheet.yaml"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
TAG = "<br/>📗 "


def gan():
    o_ma = {}
    for s in yaml.safe_load(MS.read_text(encoding="utf-8"))["sheet"]:
        if s["ma"].startswith("DT2") or s["ma"] == "DT00":
            continue
        for o in s["o"]:
            o_ma.setdefault(o, []).append(s["ma"])
    t = MMD.read_text(encoding="utf-8")
    t = re.sub(r"<br/>📗 [^\"]*(?=\")", "", t)                            # xoá nhãn cũ
    so = 0
    for o, mas in o_ma.items():
        pat = re.compile(r'(\["' + re.escape(o) + r' · [^"]*)(")')
        nhan = TAG + "Sổ đặc tính: " + " · ".join(sorted(set(mas)))
        t, n = pat.subn(lambda m: m.group(1) + nhan + m.group(2), t, count=1)
        so += n
    t = re.sub(r'(\[\("K0 · TRI THỨC NỀN[^"]*)(")', lambda m: m.group(1) + TAG + "Sổ đặc tính V3: DT00 mục lục · DT21 A Defect · DT25 B Annotation · DT20 C Machine · DT09 D Decision · DT06b E feature_id" + m.group(2), t, count=1)
    if "%% v1.6" not in t:
        t = t.replace("%% v1.5", "%% v1.6 (Andy Tin #1795 / #1796): mã sheet Sổ đặc tính DTnn ghi trên ô (📗) · ô 12 GPT DISCOVERY · ô 16 GPT CLASSIFICATION · ô 17 VERIFICATION (4a máy · 4b GPT) + Decision Policy\n%% v1.5", 1)
    MMD.write_text(t, encoding="utf-8")
    return so, len(o_ma)


def ve():
    src = MMD.read_text(encoding="utf-8").replace("</", "<\\/")
    html = MMD.with_name("_ve_tam.html")
    html.write_text(f"""<!doctype html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<style>body{{margin:0;background:#fafafa}}</style></head><body><div class="mermaid" id="m"></div>
<script>document.getElementById('m').textContent = `{src.replace('`', "'")}`;
mermaid.initialize({{startOnLoad:true, maxTextSize:200000, securityLevel:'loose', fontFamily:'Segoe UI, Arial, sans-serif', themeVariables:{{fontFamily:'Segoe UI, Arial, sans-serif'}}, flowchart:{{useMaxWidth:false}}}});</script></body></html>""", encoding="utf-8")
    r = subprocess.run([str(EDGE), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=4700,5700", "--force-device-scale-factor=1.6",
                        "--virtual-time-budget=20000", f"--screenshot={PNG}", html.as_uri()], capture_output=True, text=True, timeout=180)
    html.unlink(missing_ok=True)
    if r.returncode == 0:                                   # cắt nền trắng thừa
        from PIL import Image
        im = Image.open(PNG)
        bb = Image.eval(im.convert('L'), lambda v: 255 if v < 245 else 0).getbbox()
        if bb:
            im.crop((max(bb[0] - 20, 0), max(bb[1] - 20, 0), bb[2] + 20, bb[3] + 20)).save(PNG)
    return r.returncode


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--khong-ve", action="store_true")
    a = ap.parse_args()
    so, n = gan()
    print(f"ghi mã sheet lên {so} / {n} ô · {MMD.relative_to(ROOT)}")
    if not a.khong_ve:
        print("vẽ PNG:", "ok" if ve() == 0 else "LỖI", PNG.relative_to(ROOT))
    sys.exit(0)
