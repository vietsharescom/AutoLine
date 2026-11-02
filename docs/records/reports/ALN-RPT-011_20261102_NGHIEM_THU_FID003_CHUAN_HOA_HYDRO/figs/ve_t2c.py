"""ALN-RPT-011 T2c: bảng xem tận mắt mọi box giữ < 50 % — mỗi ô = vùng box + lề 40 px: trái ảnh GỐC (khung vàng = box chuyên gia), phải ảnh ĐÃ TÔ NỀN.
  python docs/records/reports/ALN-RPT-011_20261102_NGHIEM_THU_FID003_CHUAN_HOA_HYDRO/figs/ve_t2c.py"""
import csv
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "src"))
from autoline import data  # noqa: E402

DER = ROOT / "data" / "derived" / "cableinspect_ad_nen_v1_xam128"
LE, O = 40, 200
rows = {r["gt_id"]: r for r in csv.DictReader(open(HERE.parent / "box_keep.csv", encoding="utf-8"))}
mau = json.loads((HERE.parent / "mau_xem.json").read_text(encoding="utf-8"))["T2c_duoi_50"]
ds = data.load_hydro(ROOT / "data" / "raw" / "cableinspect_ad", ROOT / "projects" / "autoline" / "split", verify="manifest")
frames = {Path(f.filename).stem: f for f in (ds.frames.values() if isinstance(ds.frames, dict) else ds.frames)}
gts = {g.gt_id: g for g in (ds.gts.values() if isinstance(ds.gts, dict) else ds.gts)}
man = {r["parent_image_id"]: r for r in json.loads((DER / "manifest.json").read_text(encoding="utf-8"))["records"]}
cot = 6
sheet = Image.new("RGB", (cot * 2 * O + cot * 6, ((len(mau) + cot - 1) // cot) * (O + 22)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for i, gid in enumerate(mau):
    g, r = gts[gid], rows[gid]
    st = r["anh"]
    x, y, w, h = g.box
    box = (max(0, int(x - LE)), max(0, int(y - LE)), int(x + w + LE), int(y + h + LE))
    goc = Image.open(ROOT / frames[st].path).convert("RGB").crop(box)
    ImageDraw.Draw(goc).rectangle((x - box[0], y - box[1], x - box[0] + w, y - box[1] + h), outline=(255, 210, 0), width=2)
    nen = Image.open(DER / man[st]["output_file"]).convert("RGB").crop(box)
    cx, cy = (i % cot) * (2 * O + 6), (i // cot) * (O + 22)
    sheet.paste(goc.resize((O, O)), (cx, cy))
    sheet.paste(nen.resize((O, O)), (cx + O, cy))
    d.text((cx + 2, cy + O + 4), f"{i + 1}. {st[:7]} giu {float(r['keep']):.2f} tam {'giu' if r['center_kept'] == 'True' else 'TO'}", fill=(0, 0, 0))
sheet.save(HERE / "t2c_box_giu_duoi_50.jpg", quality=88)
print(sheet.size, len(mau))
