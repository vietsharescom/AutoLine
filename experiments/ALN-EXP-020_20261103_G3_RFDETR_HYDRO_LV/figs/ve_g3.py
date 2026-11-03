"""Hình ALN-EXP-020 (README §4): (1) cột P / R / R tâm — GPT 3 prompt vs RF-DETR R0 / R1 / R2; (2) 6 ảnh: Andy · RF-DETR R2 · GPT v2.2."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = ROOT / "runs/ALN-EXP-020"
k = json.loads((RUNS / "ket_qua.json").read_text(encoding="utf-8"))

# (1) cột
ten = [("GPT v2.2", k["gpt"]["v22"]), ("GPT mở", k["gpt"]["mo"]), ("GPT v2.3", k["gpt"]["v23"]),
       ("RF-DETR R0\nkhung nguyên", k["cau_hinh"]["R0"]), ("RF-DETR R1\ndải xoay", k["cau_hinh"]["R1"]),
       ("RF-DETR R2\nxoay + ×0,5", k["cau_hinh"]["R2"])]
fig, ax = plt.subplots(figsize=(11, 4.2))
w = 0.26
for j, (nhan, key, mau) in enumerate((("P @ IoU 0,5", lambda h: h["iou"]["p"] or 0, "#7a7a7a"),
                                       ("R @ IoU 0,5", lambda h: h["iou"]["r"] or 0, "#256abf"),
                                       ("R ghép tâm", lambda h: h["tam"]["r"] or 0, "#e07b39"))):
    xs = [i + (j - 1) * w for i in range(len(ten))]
    vs = [key(h) for _, h in ten]
    ax.bar(xs, vs, w, label=nhan, color=mau)
    for x, v in zip(xs, vs):
        ax.text(x, v + 0.01, f"{v:.2f}", ha="center", fontsize=8)
ax.axhline(0.10, color="#b42318", lw=0.8, ls="--")
ax.text(3.0, 0.13, "ngưỡng KHÔNG TÍN HIỆU: R tâm < 0,10", color="#b42318", fontsize=8, ha="center")
ax.set_xticks(range(len(ten)))
ax.set_xticklabels([t for t, _ in ten], fontsize=9)
ax.set_ylim(0, 0.62)
ax.set_title("25 ảnh pilot LineVue · 82 vết Andy · cùng thước E1 — RF-DETR Hydro 7 lớp (LVL-EXP-010, ngưỡng 0,35) vs GPT", fontsize=10)
ax.legend(fontsize=8, frameon=False, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "g3_so_gpt.png", dpi=130)

# (2) 6 ảnh
pr = json.loads((RUNS / "preds_cham.json").read_text(encoding="utf-8"))
e1 = next((ROOT / "experiments").glob("ALN-EXP-019_*"))
import importlib.util  # noqa: E402
sp = importlib.util.spec_from_file_location("e1", e1 / "e1.py")
E1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E1)
ds, ref = E1.nap_lv()
crops = {r["ma"]: r["crop_xyxy"] for r in json.loads((ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
chon = ["P01", "P03", "P09", "P11", "P19", "P22"]
o = []
for ma in chon:
    a = next(x for x in ds if x["ma"] == ma)
    im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in ref[ma]["box"]:
        x, y, w_, h = b["bbox"]
        d.rectangle([x, y, x + w_, y + h], outline=(0, 120, 255), width=4)
    for _, (x, y, w_, h), _ in pr["gpt_v22"].get(ma, []):
        d.rectangle([x, y, x + w_, y + h], outline=(40, 200, 60), width=4)
    for _, (x, y, w_, h), lop in pr["R2"].get(ma, []):
        d.rectangle([x + 3, y + 3, x + w_ - 3, y + h - 3], outline=(255, 40, 40), width=5)
        d.text((x + 8, y + 8), lop, fill=(255, 40, 40))
    c = crops[ma]
    im = im.crop((max(0, c[0] - 40), 0, min(im.width, c[2] + 40), im.height))
    im = im.resize((int(im.width * 540 / im.height), 540))
    o.append((ma, im))
W = sum(i.width for _, i in o) + 10 * (len(o) - 1)
g = Image.new("RGB", (W, 570), "white")
x = 0
dg = ImageDraw.Draw(g)
for ma, i in o:
    g.paste(i, (x, 30))
    dg.text((x + 4, 8), ma, fill=(0, 0, 0))
    x += i.width + 10
g.save(HERE / "g3_6_anh_r2.jpg", quality=88)
print("ok")
