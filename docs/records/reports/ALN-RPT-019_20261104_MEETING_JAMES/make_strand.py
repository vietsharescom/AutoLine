"""ALN-RPT-019 — conductor / strand size at the SAME pixel scale (560 × 560 px windows, no resize): Hydro vs LineVue D1 / D2 / D3,
with a 100 px scale bar, cable width (from the cable-strip crop, minus 2 × 16 px margin) and 1-strand width where it was measured
(Hydro 36 px: EXP-016 · LineVue D2 73 px: LVL-EXP-046; D1 / D3 strand not measured). Image counts per type from data/raw/linevue.
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_strand.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
S = 560
try:
    FB, FN = ImageFont.truetype("arialbd.ttf", 20), ImageFont.truetype("arial.ttf", 17)
except OSError:
    FB = FN = ImageFont.load_default()

# Hydro: a mid-frame crushed box on cable 1 (expert annotation) → window centred on it
hy = json.loads((ROOT / "data/raw/cableinspect_ad/cable_1.json").read_text(encoding="utf-8"))
cat = {c["id"]: c["name"] for c in hy["categories"]}
img = {i["id"]: i["file_name"] for i in hy["images"]}
an = sorted([a for a in hy["annotations"] if "crushed" in cat[a["category_id"]]], key=lambda a: a["bbox"][2] * a["bbox"][3])
a = an[len(an) // 2]
hp = next((ROOT / "data/raw/cableinspect_ad").rglob(Path(img[a["image_id"]]).name))
x, y, w, h = a["bbox"]
dc = {r["ma"]: r for r in json.loads((ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
ds = {r["ma"]: r for r in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
kho = list((ROOT / "data/raw/linevue").rglob("*.jpg"))
n_d1 = sum("old_old_video_1" in p.name for p in kho)
n_d3 = sum(any(f"old_old_video_{k}" in p.name for k in (2, 3, 4)) for p in kho)
n_q = sum("old_old_defect_folder" in p.name for p in kho)
n_d2 = len(kho) - n_d1 - n_d3 - n_q

panels = [("Hydro-Québec (lab)", Image.open(hp).convert("RGB"), (x + w / 2, y + h / 2), "h", 290, 36, "4,798 frames · 3 cables")]
for ma, ten, nd, strand in (("P11", "LineVue D1", n_d1, None), ("P05", "LineVue D2", n_d2, 73), ("P15", "LineVue D3", n_d3, None)):
    c = dc[ma]["crop_xyxy"]
    panels.append((ten, Image.open(ROOT / "data/raw/linevue" / ds[ma]["path"]).convert("RGB"), ((c[0] + c[2]) / 2, 540), "v",
                   (c[2] - c[0]) - 32, strand, f"{nd:,} images"))

W = len(panels) * (S + 24)
can = Image.new("RGB", (W, S + 170), "white")
d0 = ImageDraw.Draw(can)
for i, (ten, im, (cx, cy), huong, cap, soi, n) in enumerate(panels):
    l = int(min(max(0, cx - S / 2), im.width - S))
    t = int(min(max(0, cy - S / 2), im.height - S))
    o = im.crop((l, t, l + S, t + S))
    d = ImageDraw.Draw(o)
    d.rectangle([20, S - 40, 120, S - 28], fill=(255, 255, 255))                      # 100 px scale bar
    d.text((20, S - 66), "100 px", fill=(255, 255, 255), font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
    if soi:                                                                          # 1-strand bar
        d.rectangle([S - 30 - soi, 24, S - 30, 36], fill=(255, 215, 0))
        d.text((S - 30 - max(soi, 130), 42), f"1 strand ≈ {soi} px", fill=(255, 215, 0), font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
    x0 = i * (S + 24)
    can.paste(o, (x0, 70))
    d0.text((x0 + 4, 6), ten, fill=(0, 0, 0), font=FB)
    d0.text((x0 + 4, 36), n, fill=(90, 90, 90), font=FN)
    dong = [f"cable ≈ {cap} px wide"]
    dong.append(f"strand ≈ {soi} px → ≈ {cap / soi:.0f} strands across" if soi else "strand width: not measured yet")
    for k, tx in enumerate(dong):
        d0.text((x0 + 4, S + 82 + 26 * k), tx, fill=(0, 0, 0), font=FN)
d0.text((4, S + 140), "All windows 560 × 560 px from 1920 × 1080 frames, no resizing. White bar = 100 px · yellow bar = one strand. "
        "LineVue: 3 conductor sizes; D2 strands ≈ 2× Hydro strands in pixels.", fill=(60, 60, 60), font=FN)
can.save(HERE / "figs" / "i4_strand_scale.png")

# ---- i5: how size is measured in pixels, and normalising LineVue to the Hydro strand size
import numpy as np  # noqa: E402

S5 = 420
GOLD, CYAN = (255, 215, 0), (0, 230, 255)


def arrow(d, a, b, col, t):
    d.line([a, b], fill=col, width=4)
    for p in (a, b):
        d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=col)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    d.text((mx + 8, my - 10), t, fill=col, font=FB, stroke_width=2, stroke_fill=(0, 0, 0))


# Hydro window: cable rows = non-green pixels in the window's centre column
him = panels[0][1]
hc = panels[0][2]
l = int(min(max(0, hc[0] - S5 / 2), him.width - S5))
t = int(min(max(0, hc[1] - S5 / 2), him.height - S5))
hw = him.crop((l, t, l + S5, t + S5))
a = np.asarray(hw).astype(int)
col = a[:, S5 // 2]
cab = np.where(~((col[:, 1] > col[:, 0] + 25) & (col[:, 1] > col[:, 2] + 25)))[0]
d = ImageDraw.Draw(hw)
arrow(d, (S5 // 2, cab.min()), (S5 // 2, cab.max()), CYAN, f"cable {cab.max() - cab.min()} px")
d.rectangle([30, 30, 30 + 36, 42], fill=GOLD)
d.text((30, 48), "1 strand = 36 px", fill=GOLD, font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
# LineVue D2 window (P05): cable columns from the SAM 3 cable mask at the window's centre row
from PIL import Image as _I  # noqa: E402
m05 = np.asarray(_I.open(ROOT / "runs/ALN-EXP-019/dai_cap/mask/P05.png")) > 0
lim = panels[2][1]
lc = panels[2][2]
l2 = int(min(max(0, lc[0] - S5 / 2), lim.width - S5))
t2 = int(min(max(0, lc[1] - S5 / 2), lim.height - S5))
lw = lim.crop((l2, t2, l2 + S5, t2 + S5))
row = np.where(m05[t2 + S5 // 2, l2:l2 + S5])[0]
d = ImageDraw.Draw(lw)
arrow(d, (row.min(), S5 // 2), (row.max(), S5 // 2), CYAN, f"cable {row.max() - row.min()} px")
d.rectangle([30, 30, 30 + 73, 42], fill=GOLD)
d.text((30, 48), "1 strand = 73 px", fill=GOLD, font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
# normalised: scale LineVue by 36 / 73 so one strand = 36 px (like Hydro); same 420 px window
k = 36 / 73
small = lim.resize((int(lim.width * k), int(lim.height * k)))
cx, cy = lc[0] * k, lc[1] * k
l3 = int(min(max(0, cx - S5 / 2), small.width - S5))
t3 = int(min(max(0, cy - S5 / 2), small.height - S5))
nw = small.crop((l3, t3, l3 + S5, t3 + S5))
d = ImageDraw.Draw(nw)
d.rectangle([30, 30, 30 + 36, 42], fill=GOLD)
d.text((30, 48), "1 strand = 36 px", fill=GOLD, font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
c0 = (row.min() + l2) * k - l3
c1 = (row.max() + l2) * k - l3
arrow(d, (c0, S5 // 2), (c1, S5 // 2), CYAN, f"cable {int(c1 - c0)} px")
for im_ in (hw, lw, nw):
    ImageDraw.Draw(im_).rectangle([20, S5 - 34, 120, S5 - 24], fill=(255, 255, 255))
    ImageDraw.Draw(im_).text((20, S5 - 58), "100 px", fill=(255, 255, 255), font=FB, stroke_width=2, stroke_fill=(0, 0, 0))
tt = [("1  Hydro: measure in pixels", "strand ≈ 12 % of cable width"), ("2  LineVue D2: same pixel scale", "strand ≈ 2× Hydro"),
      (f"3  LineVue D2 normalised (× {k:.2f})", "1 strand = Hydro strand size")]
can5 = Image.new("RGB", (3 * (S5 + 40) + 20, S5 + 130), "white")
d5 = ImageDraw.Draw(can5)
for j, (im_, (a1, a2)) in enumerate(zip((hw, lw, nw), tt)):
    x0 = 10 + j * (S5 + 40)
    can5.paste(im_, (x0, 64))
    d5.text((x0, 6), a1, fill=(0, 0, 0), font=FB)
    d5.text((x0, 34), a2, fill=(90, 90, 90), font=FN)
    if j < 2:
        d5.text((x0 + S5 + 8, 64 + S5 // 2 - 12), "→", fill=(0, 0, 0), font=FB)
d5.multiline_text((10, S5 + 72), "Normalising: measure the strand width in pixels, then resize every image so one strand has the same number of pixels.\n"
                  "Tried for the Hydro model on LineVue (EXP-020): matching the scale alone did not give a signal.", fill=(60, 60, 60), font=FN)
can5.save(HERE / "figs" / "i5_strand_normalise.png")
print("i5 ok", cab.max() - cab.min(), row.max() - row.min())
print("ok", {"D1": n_d1, "D2": n_d2, "D3": n_d3, "quarantine": n_q}, [p[4] for p in panels])
