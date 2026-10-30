import json, ast, collections, sys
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
    B[fn[str(a["image_id"])].split("/")[-1]].append((at["anomaly_id"], cat[str(a["category_id"])], at["gradation"], [float(x) for x in bb]))
COL = {"000_02": "#00b4ff", "001_00": "#ff3b30", "001_01": "#ffcc00", "001_04": "#34c759"}
F = [("C01_A02_frame_000027.png", "LƯỢT 2 (A02) — frame 27"), ("C01_A03_frame_000018.png", "LƯỢT 3 (A03) — frame 18")]
fig, axs = plt.subplots(1, 2, figsize=(17, 5.2))
for ax, (f, t) in zip(axs, F):
    ax.imshow(Image.open(f"{ROOT}/Cable_1/images/{f.split('_')[1][1:]}/{f}").convert("RGB")); ax.set_axis_off(); ax.set_title(t + "  ·  " + f, fontsize=10)
    for v, lop, muc, (x, y, w, h) in B[f]:
        c = COL.get(v, "white")
        ax.add_patch(pa.Rectangle((x, y), w, h, fill=False, ec=c, lw=2, ls="--" if "welded" in lop else "-"))
        ax.text(x, y + h + 30 if "welded" in lop else y - 8, f"{v} {lop}/{muc}", color=c, fontsize=7, weight="bold", bbox=dict(fc="black", alpha=.6, pad=1))
fig.suptitle("H3b — CÙNG chỗ welded của C1:001_00 chụp ở 2 lượt quay khác nhau (khác ảnh, cùng vết). Chia ngẫu nhiên: 1 ảnh vào train, 1 ảnh vào chấm → rò", fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[1] + "/H3b_cung_vet_khac_luot.png", dpi=105)
for f, _ in F: print(f, [(v, l, m, round(b[0])) for v, l, m, b in B[f]])
