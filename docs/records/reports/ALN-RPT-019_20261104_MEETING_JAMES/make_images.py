"""ALN-RPT-019 — real-image figures (English): (a) LineVue defect examples per class (labeller boxes, Hydro rules: pilot b3 + Q4),
(b) pipeline steps on one pilot image, (c) detection results on pilot images (merged draft, RF-DETR cross-validation seed 0 — the image is
not in the training fold) vs labeller boxes. No gold E3 read. Uses the same loaders as EXP-032 (tp.py).
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_images.py
"""
import importlib.util
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = HERE / "figs"
sp = importlib.util.spec_from_file_location("tp", next((ROOT / "experiments").glob("ALN-EXP-032_*/tp.py")))
TP = importlib.util.module_from_spec(sp)
sp.loader.exec_module(TP)
E1, S0 = TP.E1, TP.S0
RAW = ROOT / S0.E1_CFG["lv"]["anh"]
try:
    FB = ImageFont.truetype("arialbd.ttf", 22)
    FN = ImageFont.truetype("arial.ttf", 18)
except OSError:
    FB = FN = ImageFont.load_default()
GREEN, RED, ORANGE, BLUE, GREY = (0, 220, 0), (230, 0, 0), (255, 140, 0), (40, 120, 230), (150, 150, 150)

ds, ref, crops, G, R = TP.nap_pilot()                   # 23 pilot images (P17 / P19 removed), GPT v2.3, RF-DETR CV seed 0, EXP-027 settings
U = S0.gop_u2(G, R)
path = {a["ma"]: RAW / a["path"] for a in ds}


def rect(d, b, ox, oy, k, col, w=4):
    x, y, bw, bh = b
    d.rectangle([(x - ox) * k, (y - oy) * k, (x + bw - ox) * k, (y + bh - oy) * k], outline=col, width=w)


def label(d, xy, t, col=(0, 0, 0), f=None):
    f = f or FN
    x, y = xy
    bb = d.textbbox((x, y), t, font=f)
    d.rectangle([bb[0] - 3, bb[1] - 2, bb[2] + 3, bb[3] + 2], fill=(255, 255, 255))
    d.text((x, y), t, fill=col, font=f)


# ---------------- (a) defect examples per class (pilot b3 + Q4 labels — labeller, Hydro 7-class rules)
q4ds, q4ref = TP.nap_q4()
q4path = {a["ma"]: RAW / a["path"] for a in q4ds}
pool = [(path[m], b) for m in ref if m in path for b in ref[m]["box"]] + [(q4path[m], b) for m in q4ref for b in q4ref[m]["box"]]
O, COT = 300, 4
lop = ["long scratch", "crushed", "deposit", "welded strand"]
rng = np.random.default_rng(20261104)
can = Image.new("RGB", (COT * O + 200, len(lop) * (O + 8)), "white")
d0 = ImageDraw.Draw(can)
for i, c in enumerate(lop):
    xs = [p for p in pool if p[1]["lop"] == c and max(p[1]["bbox"][2], p[1]["bbox"][3]) < 500]
    pick = [xs[j] for j in rng.choice(len(xs), min(COT, len(xs)), replace=False)] if xs else []
    d0.text((8, i * (O + 8) + O / 2 - 14), c, fill=(0, 0, 0), font=FB)
    n = sum(p[1]["lop"] == c for p in pool)
    d0.text((8, i * (O + 8) + O / 2 + 14), f"{n} box{'es' if n != 1 else ''} (pilot + Q4)", fill=(90, 90, 90), font=FN)
    for j, (p, b) in enumerate(pick):
        im = Image.open(p).convert("RGB")
        x, y, w, h = b["bbox"]
        s = max(w, h) * 0.8 + 60
        cx, cy = x + w / 2, y + h / 2
        cbox = (max(0, cx - s), max(0, cy - s), min(im.width, cx + s), min(im.height, cy + s))
        o = im.crop(tuple(int(v) for v in cbox))
        k = O / max(o.width, o.height)
        o = o.resize((int(o.width * k), int(o.height * k)))
        rect(ImageDraw.Draw(o), b["bbox"], cbox[0], cbox[1], k, GREEN, 3)
        can.paste(o, (200 + j * O, i * (O + 8)))
can.save(F / "i1_linevue_classes.png")

# ---------------- (b) pipeline steps on one pilot image
m = max(ds, key=lambda a: len(ref[a["ma"]]["box"]))["ma"]
im = Image.open(path[m]).convert("RGB")
mask = np.asarray(Image.open(ROOT / "runs/ALN-EXP-019/dai_cap/mask" / f"{m}.png")) > 0
c = crops[m]
H = 700
k0 = H / im.height
p1 = im.resize((int(im.width * k0), H))
ov = np.asarray(im).copy()
ov[mask] = (0.55 * ov[mask] + 0.45 * np.array([0, 200, 255])).astype(np.uint8)
p2 = Image.fromarray(ov)
d = ImageDraw.Draw(p2)
d.rectangle(c, outline=(255, 255, 0), width=6)
p2 = p2.resize(p1.size)
full = im.crop(tuple(c))
k3 = H / full.height
p3 = full.resize((int(full.width * k3), H))
d = ImageDraw.Draw(p3)
for t in TP.A.square_tiles(c, im.width, im.height, TP.A.C["tile"]["size"], TP.A.C["tile"]["overlap"]):
    d.rectangle([(t[0] - c[0]) * k3, (t[1] - c[1]) * k3, (t[2] - c[0]) * k3, (t[3] - c[1]) * k3], outline=(255, 255, 0), width=3)
z = (c[0], c[1], c[2], c[1] + (c[3] - c[1]) // 2)               # zoom: upper half of the strip
k = H / (z[3] - z[1])
p4 = im.crop(z).resize((int((z[2] - z[0]) * k), H))
d = ImageDraw.Draw(p4)
for b in ref[m]["box"]:
    rect(d, b["bbox"], z[0], z[1], k, GREEN, 6)
for b in G[m]:
    rect(d, b, z[0], z[1], k, BLUE, 4)
for b in R[m]:
    rect(d, b, z[0], z[1], k, ORANGE, 4)
panels = [(p1, "1  camera frame"), (p2, "2  cable found (Qwen → SAM 3)"), (p3, "3  strip, 512 px tiles"), (p4, "4  drafts (upper half, zoom)")]
W = sum(p.width for p, _ in panels) + 30 * len(panels)
can = Image.new("RGB", (W, H + 110), "white")
d0 = ImageDraw.Draw(can)
x0 = 0
for p, t in panels:
    can.paste(p, (x0, 40))
    d0.text((x0 + 4, 8), t, fill=(0, 0, 0), font=FN)
    x0 += p.width + 30
lx = W - p4.width - 30 - 420
for i, (col, t) in enumerate(((GREEN, "labeller"), (BLUE, "GPT v2.3"), (ORANGE, "RF-DETR"))):
    d0.rectangle([lx + 150 * i, H + 62, lx + 150 * i + 26, H + 80], outline=col, width=5)
    d0.text((lx + 150 * i + 34, H + 60), t, fill=(0, 0, 0), font=FN)
can.save(F / "i2_pipeline_steps.png")

# ---------------- (c) detection results on 3 pilot images: merged draft coloured by outcome
CF = E1.CFG["cham"]


def ket(b, gold):
    if any(TP.score.iou(b, g) >= 0.5 for g in gold):
        return RED
    if any(TP.tv.tam_trong(b, g, CF["tam_no_px"], CF["tam_no_ti_le"]) for g in gold):
        return ORANGE
    return GREY


diem = {a["ma"]: sum(ket(b, [x["bbox"] for x in ref[a["ma"]]["box"]]) == RED for b in U[a["ma"]]) for a in ds}
chon = [a["ma"] for a in sorted(ds, key=lambda a: -diem[a["ma"]])[:3]]
tiles = []
for m in chon:
    im = Image.open(path[m]).convert("RGB")
    c = crops[m]
    strip = im.crop(tuple(c))
    k = 820 / strip.height
    o = strip.resize((int(strip.width * k), 820))
    d = ImageDraw.Draw(o)
    gold = [x["bbox"] for x in ref[m]["box"]]
    for g in gold:
        rect(d, g, c[0], c[1], k, GREEN, 6)
    for b in U[m]:
        rect(d, b, c[0], c[1], k, ket(b, gold), 3)
    tiles.append((m, o, len(gold), len(U[m])))
W = sum(o.width for _, o, _, _ in tiles) + 30 * len(tiles) + 380
can = Image.new("RGB", (W, 820 + 40), "white")
d0 = ImageDraw.Draw(can)
x0 = 0
for m, o, ng, nu in tiles:
    d0.text((x0 + 4, 6), f"{m}: {ng} defects · {nu} draft boxes", fill=(0, 0, 0), font=FN)
    can.paste(o, (x0, 40))
    x0 += o.width + 30
for i, (col, t) in enumerate(((GREEN, "labeller's defect box"), (RED, "draft matches (IoU ≥ 0.5)"), (ORANGE, "draft on the defect, shape differs"),
                              (GREY, "draft on no defect → delete"))):
    d0.rectangle([x0, 60 + 34 * i, x0 + 26, 78 + 34 * i], outline=col, width=5)
    d0.text((x0 + 36, 58 + 34 * i), t, fill=(0, 0, 0), font=FN)
can.save(F / "i3_detection_results.png")
print("ok", m, chon)
