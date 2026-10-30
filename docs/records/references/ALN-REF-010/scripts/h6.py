import json, ast, collections, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patches as pa
from PIL import Image
ROOT = "D:/AutoLine/data/raw/cableinspect_ad"
d = json.load(open(f"{ROOT}/cable_1.json", encoding="utf-8"))
cat = {str(c["id"]): c["name"] for c in d["categories"]}
fn = {str(im["id"]): im["file_name"] for im in d["images"]}
B = collections.defaultdict(list)
for a in d["annotations"]:
    at = a["attributes"]; at = ast.literal_eval(at) if isinstance(at, str) else at
    bb = a["bbox"]; bb = ast.literal_eval(bb) if isinstance(bb, str) else bb
    B[fn[str(a["image_id"])].split("/")[-1]].append((at["anomaly_id"], cat[str(a["category_id"])], at["gradation"], [round(float(x)) for x in bb]))
F = ["C01_A02_frame_000015.png", "C01_A02_frame_000018.png", "C01_A02_frame_000021.png", "C01_A03_frame_000018.png"]
for f in F: print(f, sorted(B[f]))
# A03: cac khung co 001_00 welded
print("A03 khung co 001_00:", sorted(f for f in B if f.startswith("C01_A03") and any(v == "001_00" for v, *_ in B[f])))
COL = {"000_02": "#00b4ff", "001_00": "#ff3b30", "001_01": "#ffcc00", "001_04": "#34c759"}
def load(f):
    sub = f.split("_")[1][1:]
    return Image.open(f"{ROOT}/Cable_1/images/{sub}/{f}").convert("RGB")
fig, axs = plt.subplots(2, 2, figsize=(16, 9.5))
for ax, f in zip(axs.flat, F):
    ax.imshow(load(f)); ax.set_axis_off(); ax.set_title(f, fontsize=10)
    for v, lop, muc, (x, y, w, h) in B[f]:
        c = COL.get(v, "white")
        ax.add_patch(pa.Rectangle((x, y), w, h, fill=False, ec=c, lw=2, ls="--" if "welded" in lop else "-"))
        ax.text(x, y + h + 28 if "welded" in lop else y - 8, f"{v} {lop}/{muc}", color=c, fontsize=7, weight="bold", bbox=dict(fc="black", alpha=.6, pad=1))
fig.suptitle("H6 — C1:001_00 theo thời gian (A02 15→18→21) và ở lượt khác (A03 18). Nét liền = spaced, nét đứt = welded", fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[1] + "/H6_A02_vs_A03.png", dpi=105)
# do giong nhau: tuong quan sau khi thu nho, dai cap
def g(f): return np.asarray(load(f).convert("L").resize((480, 270)), dtype=float)
def ncc(a, b): a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
for f in F[:3]: print("NCC A03_18 vs", f, round(ncc(g(F[3]), g(f)), 3))
print("NCC A02_15 vs A02_18", round(ncc(g(F[0]), g(F[1])), 3))
