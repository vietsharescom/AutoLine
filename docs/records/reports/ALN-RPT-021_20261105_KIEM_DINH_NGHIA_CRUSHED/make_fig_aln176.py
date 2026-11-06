"""ALN-176 hình: 20 box Andy GIỮ crushed (hàng trên) + 20 box đổi sang long scratch chọn ngẫu nhiên (hàng dưới) — sau khi xem CVAT task 55.
    python docs/records/reports/ALN-RPT-021_20261105_KIEM_DINH_NGHIA_CRUSHED/make_fig_aln176.py
Đọc runs/ALN-176/ket_qua.json + danh sách ảnh theo data_sources.yaml (cvat_crushed.doc_bo — gold E3 ghi sổ chung, không chấm)."""
import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))
import cvat_crushed as K  # noqa: E402

kq = json.loads((ROOT / "runs/ALN-176/ket_qua.json").read_text(encoding="utf-8"))["box"]
bo_nhan = K.doc_bo("ALN-176 hình báo cáo RPT-021 v1.1 (không chấm)")
cu = {bo: json.loads((ROOT / d["tep"]).read_text(encoding="utf-8")) for bo, d in bo_nhan.items()}   # nhãn mới; hình lấy theo box_id
path = {(bo, a["ma"]): a["path"] for bo, d in bo_nhan.items() for a in d["anh"]}
try:
    fo = ImageFont.truetype("arial.ttf", 14)
except OSError:
    fo = ImageFont.load_default()
giu = sorted(k for k, v in kq.items() if not v["doi"])
doi = random.Random(20261105).sample(sorted(k for k, v in kq.items() if v["doi"]), len(giu))
o, cot = 170, 10
hang = [giu[:cot], giu[cot:], doi[:cot], doi[cot:]]
out = Image.new("RGB", (o * cot, (o + 22) * len(hang) + 30), "white")
d0 = ImageDraw.Draw(out)
d0.text((4, 4), "Hàng 1–2: Andy GIỮ crushed (20 / 139)   ·   Hàng 3–4: 20 box đổi sang long scratch (ngẫu nhiên, seed 20261105)", fill="black", font=fo)
for i, h in enumerate(hang):
    for j, bid in enumerate(h):
        bo, ma, n = bid.split("|")
        b = cu[bo]["anh"][ma]["box"][int(n)]
        im = Image.open(K.KHO / path[(bo, ma)]).convert("RGB")
        dr = ImageDraw.Draw(im)
        x, y, w, hh = b["bbox"]
        if b.get("obb"):
            dr.polygon([tuple(p) for p in b["obb"]], outline=(255, 220, 0), width=2)
        else:
            dr.rectangle([x, y, x + w, y + hh], outline=(255, 220, 0), width=2)
        pad = max(30, 0.6 * max(w, hh))
        c = im.crop((max(0, int(x - pad)), max(0, int(y - pad)), min(im.width, int(x + w + pad)), min(im.height, int(y + hh + pad))))
        s = min((o - 6) / c.width, (o - 6) / c.height)
        c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
        y0 = 30 + i * (o + 22)
        out.paste(c, (j * o + 3, y0))
        d0.text((j * o + 4, y0 + o), f"{K.TEN[bo]} {ma} · {b.get('muc', '')}", fill="#333", font=fo)
out.save(HERE / "figs" / "aln176_giu_vs_doi.jpg", quality=88)
print("ok", len(giu), len(doi))
