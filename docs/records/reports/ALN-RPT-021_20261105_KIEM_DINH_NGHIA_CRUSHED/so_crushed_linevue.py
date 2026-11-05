"""So mẫu: vết Andy gán crushed / long scratch trên pilot LineVue (bộ train, QĐ 138 kiểm định nghĩa). Chỉ đọc nhãn pilot b3 + ảnh.
    python docs/records/reports/ALN-RPT-021_20261105_KIEM_DINH_NGHIA_CRUSHED/so_crushed_linevue.py"""
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
NHAN = ROOT / "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json"
DS = ROOT / "runs/ALN-044/pilot/danh_sach.json"
KHO = ROOT / "data/raw/linevue"
A = json.loads(NHAN.read_text(encoding="utf-8"))["anh"]
path = {a["ma"]: a["path"] for a in json.loads(DS.read_text(encoding="utf-8"))["anh"]}
try:
    fo = ImageFont.truetype("arial.ttf", 16)
except OSError:
    fo = ImageFont.load_default()
rd = random.Random(20261105)
o, cot = 220, 8
hang = []
for lop in ("crushed", "long scratch"):
    bx = [(m, b) for m, v in A.items() for b in v["box"] if b["lop"] == lop]
    hang.append((lop, rd.sample(bx, min(cot, len(bx)))))
out = Image.new("RGB", (o * cot, (o + 30) * len(hang)), "white")
dr0 = ImageDraw.Draw(out)
for i, (lop, bx) in enumerate(hang):
    for j, (m, b) in enumerate(bx):
        im = Image.open(KHO / path[m]).convert("RGB")
        dr = ImageDraw.Draw(im)
        x, y, w, h = b["bbox"]
        if b.get("obb"):
            dr.polygon([tuple(p) for p in b["obb"]], outline=(255, 220, 0), width=2)
        else:
            dr.rectangle([x, y, x + w, y + h], outline=(255, 220, 0), width=2)
        pad = max(30, 0.6 * max(w, h))
        c = im.crop((max(0, int(x - pad)), max(0, int(y - pad)), min(im.width, int(x + w + pad)), min(im.height, int(y + h + pad))))
        s = min((o - 6) / c.width, (o - 6) / c.height)
        c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
        out.paste(c, (j * o + 3, i * (o + 30) + 3))
        dr0.text((j * o + 4, i * (o + 30) + o + 4), f"{m} · {b.get('muc', '')}", fill="#333", font=fo)
out.save(HERE / "figs" / "linevue_crushed_vs_long_scratch.jpg", quality=88)
print("ok", [len(b) for _, b in hang])
