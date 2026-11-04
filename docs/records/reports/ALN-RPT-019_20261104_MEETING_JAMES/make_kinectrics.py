"""ALN-RPT-019 §8 — evidence for Kinectrics on data collection (English):
(k1) why per-class results need ≥ 30 defects: 95 % confidence interval of a recall of 0.7 vs number of defects (Wilson), Hydro class counts marked;
(k2) LineVue consecutive frames of one recording are near-duplicates (frame cluster, dHash distance) — not gold E3 / sealed recordings;
(k3) LineVue customer folder 'good' / 'normal' is mixed: Q4 batch (blind, Hydro rules) — 9 of 18 'good' images contain defects.
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_kinectrics.py
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402

F = HERE / "figs"
KHO = ROOT / "data/raw/linevue"
try:
    FB, FN = ImageFont.truetype("arialbd.ttf", 20), ImageFont.truetype("arial.ttf", 17)
except OSError:
    FB = FN = ImageFont.load_default()

# ---- k1: Wilson 95 % half-width for p = 0.7
def wilson(p, n, z=1.96):
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


ns = np.arange(5, 121)
lo, hi = zip(*[wilson(0.7, n) for n in ns])
fig, ax = plt.subplots(figsize=(8.5, 3.8))
ax.fill_between(ns, lo, hi, color="#2a78d6", alpha=0.18)
ax.axhline(0.7, color="#2a78d6", lw=1.5)
ax.axvline(30, color="#d62828", ls="--", lw=1)
ax.text(31, 0.32, "30 defects", color="#d62828", fontsize=9)
for name, n in (("bent", 15), ("welded", 17), ("long scratch", 24), ("crushed", 29), ("deposit", 39), ("spaced", 81)):
    a, b = wilson(0.7, n)
    ax.plot([n, n], [a, b], color="#0b0b0b", lw=2)
    ax.text(n, b + 0.02, name, ha="center", fontsize=8, rotation=90, va="bottom")
for name, n in (("LineVue gold E3: welded 3 · deposit 7", 5),):
    pass
ax.set_xlabel("number of independent defects in the class")
ax.set_ylabel("range where the true recall may lie")
ax.set_ylim(0.3, 1.05)
ax.set_xlim(5, 120)
ax.spines[["top", "right"]].set_visible(False)
a15, b15 = wilson(0.7, 15)
a81, b81 = wilson(0.7, 81)
ax.set_title(f"A measured recall of 0.70 could really be {a15:.2f}–{b15:.2f} with 15 defects, {a81:.2f}–{b81:.2f} with 81", loc="left", fontsize=11.5,
             fontweight="bold")
fig.tight_layout()
fig.savefig(F / "k1_ci_vs_defects.png", dpi=150, facecolor="white")
plt.close(fig)


# ---- k2: consecutive frames of one LineVue recording (one frame cluster) — near-duplicates
def dhash(im, n=16):
    a = np.asarray(im.convert("L").resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


cl = G.lv_clusters(KHO / "manifest_sha256.json")
gold = {Path(a["path"]).stem for a in json.loads((ROOT / "runs/ALN-135/e2_e3_danh_sach.json").read_text(encoding="utf-8"))["e3"]}
cam = {"new_inspection_09", "new_inspection_14"}
cum_gold = {cl[s]["linevue_cluster_id"] for s in gold if s in cl}
by = {}
for s, r in cl.items():
    if r["linevue_cluster_id"] in cum_gold or any(v in s for v in cam) or "anomaly" not in s:
        continue
    by.setdefault(r["linevue_cluster_id"], []).append((r["frame"], s))
cid = max(sorted(by), key=lambda c: (len(by[c]) >= 5, -np.std(np.diff(sorted(f for f, _ in by[c]))) if len(by[c]) > 2 else 0))
fr = sorted(by[cid])[:5]
ims = [Image.open(next(KHO.rglob(s + ".jpg"))).convert("RGB") for _, s in fr]
h0 = dhash(ims[0])
W = 330
H = int(ims[0].height * W / 760)
can = Image.new("RGB", (len(ims) * (W + 10) + 10, H + 110), "white")
d0 = ImageDraw.Draw(can)
d0.text((8, 6), f"LineVue: 5 consecutive images of one recording (frame cluster {cid}) — almost the same view of the same defects",
        fill=(0, 0, 0), font=FB)
for j, ((f, s), im) in enumerate(zip(fr, ims)):
    o = im.crop((im.width // 2 - 380, 0, im.width // 2 + 380, im.height)).resize((W, int(im.height * W / 760)))
    o = o.crop((0, 0, W, H))
    can.paste(o, (10 + j * (W + 10), 70))
    dist = int((dhash(im) != h0).sum())
    d0.text((12 + j * (W + 10), 40), f"frame {f}" + ("" if j == 0 else f" · Δ {f - fr[0][0]} · diff {dist}/256"), fill=(60, 60, 60), font=FN)
d0.text((8, H + 78), "diff = image hash distance to the first image (0 = identical; unrelated images ≈ 60–90). "
        "Putting these frames on both sides of a train / test split = testing on what was trained.", fill=(60, 60, 60), font=FN)
can.save(F / "k2_linevue_near_duplicates.png")

# ---- k3: 'good' folder images with defects (Q4, labeller blind, Hydro rules)
nh = json.loads((ROOT / "runs/ALN-135/cvat/q4_khoa_20261104.json").read_text(encoding="utf-8"))["anh"]
ds = {a["ma"]: a for a in json.loads((ROOT / "runs/ALN-EXP-032/lo_quyet_dinh.json").read_text(encoding="utf-8"))["anh"]}
good = [m for m in sorted(nh) if ds[m]["thu_muc"] == "good"]
co = [m for m in good if nh[m]["box"]]
pick = sorted(co, key=lambda m: -len(nh[m]["box"]))[:4]
W, H = 300, 620
can = Image.new("RGB", (len(pick) * (W + 12) + 12, H + 80), "white")
d0 = ImageDraw.Draw(can)
d0.text((8, 6), f"Customer folder 'good / normal': {len(co)} of {len(good)} images in batch Q4 contain defects (labelled blind, Hydro rules)",
        fill=(0, 0, 0), font=FB)
for j, m in enumerate(pick):
    im = Image.open(KHO / ds[m]["path"]).convert("RGB")
    xs = [b["bbox"] for b in nh[m]["box"]]
    cx = np.mean([b[0] + b[2] / 2 for b in xs])
    x0 = int(max(0, min(im.width - 400, cx - 200)))
    o = im.crop((x0, 0, x0 + 400, im.height))
    k = W / 400
    o = o.resize((W, int(im.height * k)))
    d = ImageDraw.Draw(o)
    for x, y, w, h in xs:
        d.rectangle([(x - x0) * k, y * k, (x + w - x0) * k, (y + h) * k], outline=(0, 220, 0), width=3)
    can.paste(o.crop((0, 0, W, H)), (12 + j * (W + 12), 46))
    d0.text((14 + j * (W + 12), 50 + H - 4), f"{m}: {len(xs)} defects", fill=(0, 0, 0), font=FN)
can.save(F / "k3_good_folder_with_defects.png")
print("ok", cid, [f for f, _ in fr], len(co), len(good))
