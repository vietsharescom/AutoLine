"""ALN-RPT-019 §6 — latest detection results as images: GPT alone vs RF-DETR alone vs merged (U2), on the newest batch Q4
(30 unseen images, labelled blind by Andy, EXP-032 step 4; RF-DETR p23_hydro1 seed 0 = trained on the 23 pilot images only).
Boxes coloured by box overlap only (IoU, as in the charts). Loads with the same code as the scoring (EXP-032 tp.py q4_cham). No gold E3 read.
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_combine.py
"""
import importlib.util
import json
from pathlib import Path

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
GREEN, RED, ORANGE, GREY = (0, 220, 0), (230, 0, 0), (255, 140, 0), (150, 150, 150)

ds, ref = TP.nap_q4()
TP._va_e1_q4(ds, ref)
crops = {r["ma"]: r["crop_xyxy"] for r in TP._r(TP.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
rs = {}
for x in (TP.Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
    if x.strip():
        r = json.loads(x)
        if r["key"] not in rs or not r.get("error"):
            rs[r["key"]] = r
G = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds}   # GPT v2.3, run 0
raw = TP._r(TP.Q4 / "preds" / "p23_hydro1_s0.json")
R = {a["ma"]: S0.lay_nhap(raw[a["ma"]], gate=TP.DIEM["gate"], iom=0.5, top_k=10) for a in ds}            # RF-DETR seed 0, EXP-027 settings
U = TP.gop(G, R)                                                                                           # merged draft U2
path = {a["ma"]: RAW / a["path"] for a in ds}


def best(b, gold):
    return max((TP.score.iou(b, g) for g in gold), default=0.0)


def mau(b, gold):
    v = best(b, gold)
    return RED if v >= 0.5 else ORANGE if v >= 0.3 else GREY


def tim(boxes, gold, t):
    return sum(any(TP.score.iou(b, g) >= t for b in boxes) for g in gold)


gold = {m: [x["bbox"] for x in ref[m]["box"]] for m in ref}
# neutral pick (not chosen by which source wins): the 3 images with the most defects
chon = sorted((m for m in gold if gold[m]), key=lambda m: (-len(gold[m]), m))[:3]

H = 760
rows = []
for m in chon:
    im = Image.open(path[m]).convert("RGB")
    c = crops[m]
    strip = im.crop(tuple(c))
    k = H / strip.height
    cols = []
    for ten, bx in (("GPT alone", G[m]), ("RF-DETR alone", R[m]), ("GPT + RF-DETR merged", U[m])):
        o = strip.resize((int(strip.width * k), H))
        d = ImageDraw.Draw(o)
        for g in gold[m]:
            x, y, w, h = g
            d.rectangle([(x - c[0]) * k, (y - c[1]) * k, (x + w - c[0]) * k, (y + h - c[1]) * k], outline=GREEN, width=6)
        for b in bx:
            x, y, w, h = b
            d.rectangle([(x - c[0]) * k, (y - c[1]) * k, (x + w - c[0]) * k, (y + h - c[1]) * k], outline=mau(b, gold[m]), width=3)
        n = len(gold[m])
        t = f"{ten}\nfound: {tim(bx, gold[m], 0.5)} / {n} (IoU 0.5) · {tim(bx, gold[m], 0.3)} / {n} (IoU 0.3)\n" \
            f"{len(bx)} boxes · {sum(best(b, gold[m]) < 0.3 for b in bx)} to delete"
        cols.append((o, t))
    rows.append((m, cols))

GAP, HEAD, CW = 30, 100, 400                      # CW = minimum column width so the 3 text lines do not overlap
W = max(sum(max(o.width, CW) for o, _ in cols) + GAP * 3 for _, cols in rows)
can = Image.new("RGB", (W + 360, len(rows) * (H + HEAD + 30) + 20), "white")
d0 = ImageDraw.Draw(can)
y0 = 10
for m, cols in rows:
    x0 = 0
    d0.text((x0, y0), f"Q4 image {m} — {len(gold[m])} defects", fill=(0, 0, 0), font=FB)
    for o, t in cols:
        d0.multiline_text((x0, y0 + 34), t, fill=(0, 0, 0), font=FN, spacing=3)
        can.paste(o, (x0, y0 + HEAD))
        x0 += max(o.width, CW) + GAP
    y0 += H + HEAD + 30
lx = W + 10
for i, (col, t) in enumerate(((GREEN, "labeller's defect box"), (RED, "draft, IoU ≥ 0.5"), (ORANGE, "draft, IoU 0.3–0.5"),
                              (GREY, "draft, IoU < 0.3 → delete"))):
    d0.rectangle([lx, 60 + 34 * i, lx + 26, 78 + 34 * i], outline=col, width=5)
    d0.text((lx + 36, 58 + 34 * i), t, fill=(0, 0, 0), font=FN)
can.save(F / "i4_combine_q4.png")
tong = {ten: {"iou05": sum(tim(v[m], gold[m], 0.5) for m in gold), "iou03": sum(tim(v[m], gold[m], 0.3) for m in gold),
              "boxes": sum(len(v[m]) for m in gold), "delete": sum(best(b, gold[m]) < 0.3 for m in gold for b in v[m])}
        for ten, v in (("GPT", G), ("RF-DETR", R), ("merged", U))}
print("ok", chon, "defects", sum(map(len, gold.values())), json.dumps(tong))
