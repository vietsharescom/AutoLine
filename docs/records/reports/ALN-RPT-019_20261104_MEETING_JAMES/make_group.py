"""ALN-RPT-019 §3 — class vs group in pictures: (g1) one Hydro physical defect seen in many frames / passes = many expert boxes;
(g2) why splitting by box leaks and splitting by group does not (schematic, real counts of one defect); (g3) boxes vs physical defects per class.
Hydro expert labels: data/raw/cableinspect_ad/cable_{1,2,3}.json (anomaly_id = physical defect id within a cable).
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_group.py
"""
import collections
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
HY = ROOT / "data/raw/cableinspect_ad"
F = HERE / "figs"
try:
    FB, FN = ImageFont.truetype("arialbd.ttf", 20), ImageFont.truetype("arial.ttf", 16)
except OSError:
    FB = FN = ImageFont.load_default()

ann, img = [], {}
for c in (1, 2, 3):
    d = json.loads((HY / f"cable_{c}.json").read_text(encoding="utf-8"))
    cat = {k["id"]: k["name"] for k in d["categories"]}
    img.update({(c, i["id"]): i["file_name"] for i in d["images"]})
    for a in d["annotations"]:
        ann.append({"cable": c, "img": (c, a["image_id"]), "lop": cat[a["category_id"]], "aid": (a.get("attributes") or {}).get("anomaly_id"),
                    "bbox": a["bbox"]})

# ---- g1: one representative defect per cable (3 cables): box count closest to the cable median, frames from every pass it appears in
# Video code in the file name: side A / B of the cable × pass 01 / 02 / 03 (cable turned between passes; EXP-010 §4 S3)
g = collections.defaultdict(list)
for a in ann:
    g[(a["cable"], a["aid"], a["lop"])].append(a)
O, COT = 250, 6
can = Image.new("RGB", (COT * (O + 8) + 330, 3 * (O + 40) + 60), "white")
d0 = ImageDraw.Draw(can)
d0.text((6, 6), "Hydro: the camera moves along the cable and each defect stays in view for several frames; each side (A, B) is filmed "
               "in 3 passes, the cable turned between passes → ONE defect = many boxes", fill=(0, 0, 0), font=FN)
tom = []
for r, cab in enumerate((1, 2, 3)):
    ks = [k for k in g if k[0] == cab and min(min(a["bbox"][2], a["bbox"][3]) for a in g[k]) > 15]
    med = np.median([len(g[k]) for k in ks])
    key = min(ks, key=lambda k: (abs(len(g[k]) - med), k[1]))
    boxes = sorted(g[key], key=lambda a: img[a["img"]])
    vid = collections.Counter(Path(img[a["img"]]).stem.split("_")[1] for a in boxes)
    per = []
    for v in sorted(vid):                                 # spread the picks over the passes
        xs = [a for a in boxes if Path(img[a["img"]]).stem.split("_")[1] == v]
        per += [xs[i] for i in np.linspace(0, len(xs) - 1, max(1, round(COT * len(xs) / len(boxes)))).astype(int)]
    per = per[:COT]
    y0 = 40 + r * (O + 40)
    d0.text((6, y0 + O / 2 - 34), f"cable {cab}", fill=(0, 0, 0), font=FB)
    d0.text((6, y0 + O / 2 - 6), f"{key[2]}, defect {key[1]}", fill=(60, 60, 60), font=FN)
    d0.text((6, y0 + O / 2 + 18), f"= {len(boxes)} boxes", fill=(0, 0, 0), font=FB)
    d0.text((6, y0 + O / 2 + 46), " · ".join(f"{v}: {n}" for v, n in sorted(vid.items())), fill=(60, 60, 60), font=FN)
    tom.append({"cable": cab, "defect": key[1], "class": key[2], "boxes": len(boxes), "per_video": dict(sorted(vid.items())), "cable_median": med})
    for j, a in enumerate(per):
        im = Image.open(next(HY.rglob(Path(img[a["img"]]).name))).convert("RGB")
        x, y, w, h = a["bbox"]
        s = max(w, h) * 0.8 + 80
        cx, cy = x + w / 2, y + h / 2
        cb = (max(0, cx - s), max(0, cy - s * 0.6), min(im.width, cx + s), min(im.height, cy + s * 0.6))
        o = im.crop(tuple(int(v) for v in cb))
        k = O / max(o.width, o.height)
        o = o.resize((int(o.width * k), int(o.height * k)))
        ImageDraw.Draw(o).rectangle([(x - cb[0]) * k, (y - cb[1]) * k, (x + w - cb[0]) * k, (y + h - cb[1]) * k], outline=(255, 215, 0), width=3)
        px = 330 + j * (O + 8)
        can.paste(o, (px, y0 + 22))
        st = Path(img[a["img"]]).stem.split("_")
        d0.text((px + 2, y0), f"side {st[1][0]} pass {st[1][1:]} · frame {int(st[-1])}", fill=(60, 60, 60), font=FN)
can.save(F / "g1_one_defect_many_boxes.png")
(HERE / "group_examples.json").write_text(json.dumps(tom, indent=1), encoding="utf-8")
key = (tom[1]["cable"], tom[1]["defect"])                # g2 uses the cable-2 example
boxes = sorted(next(v for k, v in g.items() if k[:2] == key), key=lambda a: img[a["img"]])
pas = sorted(tom[1]["per_video"])

# ---- g2: schematic — same defect's frames split by box (random) vs by group
rng = np.random.default_rng(3)
n = len(boxes)
fig, axs = plt.subplots(2, 1, figsize=(10, 3.4))
for ax, (t, side) in zip(axs, ((f"Split by BOX (random): frames of the SAME defect land in train AND test → test score inflated", rng.random(n) < 0.2),
                               ("Split by GROUP / cluster: all frames of a defect stay on one side → honest test", np.zeros(n, bool)))):
    for i in range(n):
        ax.add_patch(plt.Rectangle((i, 0), 0.9, 1, color="#eb6834" if side[i] else "#2a78d6"))
    ax.set_xlim(-0.5, n + 0.5)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_title(t, fontsize=10, loc="left")
    for s in ax.spines.values():
        s.set_visible(False)
axs[1].text(n + 0.6, 0.35, "", fontsize=9)
handles = [plt.Rectangle((0, 0), 1, 1, color="#2a78d6"), plt.Rectangle((0, 0), 1, 1, color="#eb6834")]
fig.legend(handles, ["train", "test"], loc="lower right", frameon=False, ncol=2)
fig.suptitle(f"One defect = {n} boxes (one square = one frame)", x=0.01, ha="left", fontsize=11.5, fontweight="bold")
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig(F / "g2_split_leak.png", dpi=150, facecolor="white")
plt.close(fig)

# ---- g3: boxes vs physical defects per class
box = collections.Counter(a["lop"] for a in ann)
dv = {l: len({(k[0], k[1]) for k in g if k[2] == l}) for l in box}
order = sorted(box, key=lambda l: -box[l])
fig, ax = plt.subplots(figsize=(9, 3.8))
y = np.arange(len(order))[::-1]
ax.barh(y, [dv[l] for l in order], color=["#2a78d6" if dv[l] >= 30 else "#eb6834" for l in order])
for yy, l in zip(y, order):
    ax.text(dv[l] + 1, yy, f"{dv[l]} defects  ·  {box[l]:,} boxes ({box[l] / dv[l]:.0f} per defect)", va="center", fontsize=9)
ax.axvline(30, color="#d62828", ls="--", lw=1)
ax.text(30.5, len(order) - 0.45, "30 = minimum to judge a class", color="#d62828", fontsize=8.5)
ax.set_yticks(y, order)
ax.set_xlim(0, 125)
ax.set_xlabel("physical defects (independent samples)")
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Count defects, not boxes: 4 of 7 classes have fewer than 30 defects", loc="left", fontsize=11.5, fontweight="bold")
fig.tight_layout()
fig.savefig(F / "g3_boxes_vs_defects.png", dpi=150, facecolor="white")
print("ok", key, len(boxes), pas)
