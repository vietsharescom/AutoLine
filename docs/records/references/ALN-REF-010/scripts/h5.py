import json, ast, collections, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patches as pa
from PIL import Image
ROOT = "D:/AutoLine/data/raw/cableinspect_ad"
d = json.load(open(f"{ROOT}/cable_1.json", encoding="utf-8"))
cat = {str(c["id"]): c["name"] for c in d["categories"]}
fn = {str(im["id"]): im["file_name"] for im in d["images"]}
vf = collections.defaultdict(lambda: collections.defaultdict(list))
for a in d["annotations"]:
    at = a["attributes"]; at = ast.literal_eval(at) if isinstance(at, str) else at
    bb = a["bbox"]; bb = ast.literal_eval(bb) if isinstance(bb, str) else bb
    f = fn[str(a["image_id"])]; vf[at["anomaly_id"]][f.split("/")[2]].append((f, cat[str(a["category_id"])], at["gradation"], [float(x) for x in bb]))
v = next(k for k in sorted(vf) if len(vf[k]) >= 3 and "crushed" in {x[1] for p in vf[k].values() for x in p}) if any(len(vf[k])>=3 for k in vf) else None
print("vet 3 luot:", v, {p: len(l) for p, l in vf[v].items()}, "so vet C1 co >=3 luot:", sum(len(vf[k])>=3 for k in vf), "/", len(vf))
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
for ax, (p, lst) in zip(axs, sorted(vf[v].items())[:3]):
    f, lop, muc, (x, y, w, h) = lst[len(lst)//2]
    im = Image.open(f"{ROOT}/{f}").convert("RGB")
    cx, cy = x + w/2, y + h/2; L = max(w, h) * 3 + 120
    box = (int(max(0, cx-L)), int(max(0, cy-L/2)), int(min(im.width, cx+L)), int(min(im.height, cy+L/2)))
    ax.imshow(im.crop(box)); ax.add_patch(pa.Rectangle((x-box[0], y-box[1]), w, h, fill=False, ec="red", lw=2))
    ax.set_title(f"C1:{v} — lượt {p}\n{f.split('/')[-1]} · {lop} / {muc}", fontsize=9); ax.set_axis_off()
fig.suptitle(f"H5 — Cùng MỘT vết C1:{v} quay lại ở 3 lượt quay của mặt B (B01 / B02 / B03), ảnh cắt quanh box", fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[1] + "/H5_mot_vet_ba_luot.png", dpi=110)
