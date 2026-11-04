"""ALN-RPT-019 — mold (old LVL phase, QĐ 128; old Andy standard incl. mold — not comparable):
(m1) 3 GT3 v1.3 images with the most mold: labeller boxes (mold purple · other classes green) + RF-DETR R1-tile top-10 drafts
(model trained on the old labels incl. mold; LVL-EXP-056, last checkpoint) coloured by what they hit; (m2) score with vs without mold
(LVL-EXP-056 fig1, GT3 row). Read-only from D:\\LineVue_Label; images from data/raw/linevue.
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_mold.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = HERE / "figs"
LVL = Path(r"D:\LineVue_Label")
gt3 = json.loads((LVL / "projects/linevue/data/labels/gt3_v1_3.json").read_text(encoding="utf-8"))["gt3"]
pr = json.loads((LVL / "runs/LVL-EXP-056/chinh_thuc/preds_R1-tile_last_gt3.json").read_text(encoding="utf-8"))["preds"]
anh = {p.stem: p for p in (ROOT / "data/raw/linevue").rglob("*.jpg")}
PURPLE, GREEN, RED, ORANGE, GREY = (170, 0, 220), (0, 220, 0), (230, 0, 0), (255, 140, 0), (150, 150, 150)
try:
    FN = ImageFont.truetype("arial.ttf", 18)
except OSError:
    FN = ImageFont.load_default()


def tam_trong(b, g):
    cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
    return g[0] <= cx <= g[0] + g[2] and g[1] <= cy <= g[1] + g[3]


# share of top-10 drafts whose centre falls in a mold box (all 24 GT3 images)
tong = trong_mold = tren_loi_khac = 0
for k, v in pr.items():
    top = sorted(v, key=lambda b: -b["score"])[:10]
    for b in top:
        tong += 1
        if any(tam_trong(b["box"], g["bbox"]) for g in gt3.get(k, []) if g["lop"] == "mold"):
            trong_mold += 1
        elif any(tam_trong(b["box"], g["bbox"]) for g in gt3.get(k, []) if g["lop"] not in ("mold", "bong_ram")):
            tren_loi_khac += 1
thong_ke = {"draft_boxes_top10": tong, "centre_in_mold_box": trong_mold, "centre_in_other_defect": tren_loi_khac,
            "mold_boxes": sum(b["lop"] == "mold" for v in gt3.values() for b in v), "all_boxes": sum(len(v) for v in gt3.values())}
(HERE / "mold_stats.json").write_text(json.dumps(thong_ke, indent=1), encoding="utf-8")
print(thong_ke)

chon = sorted(gt3, key=lambda k: -sum(b["lop"] == "mold" for b in gt3[k]))[:3]
H, tiles = 820, []
for k in chon:
    im = Image.open(anh[k]).convert("RGB")
    bx = [b["bbox"] for b in gt3[k]]
    x0 = max(0, min(b[0] for b in bx) - 120)
    x1 = min(im.width, max(b[0] + b[2] for b in bx) + 120)
    o = im.crop((int(x0), 0, int(x1), im.height))
    s = H / o.height
    o = o.resize((int(o.width * s), H))
    d = ImageDraw.Draw(o)

    def r(b, col, w):
        d.rectangle([(b[0] - x0) * s, b[1] * s, (b[0] + b[2] - x0) * s, (b[1] + b[3]) * s], outline=col, width=w)
    for g in gt3[k]:
        if g["lop"] != "bong_ram":
            r(g["bbox"], PURPLE if g["lop"] == "mold" else GREEN, 6)
    for b in sorted(pr.get(k, []), key=lambda b: -b["score"])[:10]:
        if any(tam_trong(b["box"], g["bbox"]) for g in gt3[k] if g["lop"] == "mold"):
            col = ORANGE
        elif any(tam_trong(b["box"], g["bbox"]) for g in gt3[k] if g["lop"] not in ("mold", "bong_ram")):
            col = RED
        else:
            col = GREY
        r(b["box"], col, 3)
    tiles.append((k, o))
W = sum(o.width for _, o in tiles) + 30 * len(tiles) + 420
can = Image.new("RGB", (W, H + 40), "white")
d0 = ImageDraw.Draw(can)
x = 0
for i, (k, o) in enumerate(tiles):
    n = sum(b["lop"] == "mold" for b in gt3[k])
    d0.text((x + 4, 8), f"image {i + 1}: {n} mold boxes", fill=(0, 0, 0), font=FN)
    can.paste(o, (x, 40))
    x += o.width + 30
for i, (col, t) in enumerate(((PURPLE, "labeller: mold (old standard)"), (GREEN, "labeller: other defect"),
                              (ORANGE, "draft lands on mold"), (RED, "draft lands on other defect"), (GREY, "draft on nothing labelled"))):
    d0.rectangle([x, 60 + 34 * i, x + 26, 78 + 34 * i], outline=col, width=5)
    d0.text((x + 36, 58 + 34 * i), t, fill=(0, 0, 0), font=FN)
can.save(F / "m1_mold_detect.png")

# m2 — LVL-EXP-056 fig1 GT3 row (Recall@10 / Precision 1–1, last checkpoint, K = 10)
fig, axs = plt.subplots(1, 2, figsize=(9, 3.4))
for ax, (t, a, b) in zip(axs, (("Recall@10", [0.52, 0.45], [0.61, 0.56]), ("Precision (1-to-1)", [0.55, 0.47], [0.48, 0.42]))):
    xx = np.arange(2)
    ax.bar(xx - 0.18, a, 0.34, color="#2a78d6", label="mold counted as defect")
    ax.bar(xx + 0.18, b, 0.34, color="#eb6834", label="mold + discoloration removed")
    for i in range(2):
        ax.text(i - 0.18, a[i] + 0.01, f"{a[i]:.2f}", ha="center", fontsize=9)
        ax.text(i + 0.18, b[i] + 0.01, f"{b[i]:.2f}", ha="center", fontsize=9)
    ax.set_xticks(xx, ["RF-DETR full image", "RF-DETR strip tiles"])
    ax.set_ylim(0, 0.75)
    ax.set_title(t, fontsize=10, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
axs[0].legend(frameon=False, fontsize=8, loc="upper left")
fig.suptitle("Old phase: whether mold counts changes the score by ~0.1 (blind key GT3, 24 images)", x=0.01, ha="left", fontsize=11.5,
             fontweight="bold")
fig.tight_layout()
fig.savefig(F / "m2_mold_score.png", dpi=150, facecolor="white")
shutil = __import__("shutil")
shutil.copyfile(LVL / "docs/records/reports/LVL-RPT-030_20261025_MEETING_ISSUES_LINEVUE/figs/fig5_class_examples.png", F / "l5_lvl_class_examples.png")
print("ok", chon)
