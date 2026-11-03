"""Hình ALN-EXP-021 (README §4): (1) cột RF-DETR (checkpoint cuối, nhiều cách lấy nháp) vs GPT E1 cùng 15 ảnh kiểm fold 1–3; (2) 4 ảnh top 10."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = ROOT / "runs/ALN-EXP-021"
k = json.loads((RUNS / "ket_qua_T1_f123.json").read_text(encoding="utf-8"))
L, B, G = k["model"]["last"], k["model"]["best"], k["gpt"]
cot = [("GPT v2.2", G["v22"]["iou0.3"]), ("GPT mở", G["mo"]["iou0.3"]), ("GPT v2.3", G["v23"]["iou0.3"]),
       ("RF-DETR\nngưỡng 0,35", L["iou0.3_t0.35"]), ("RF-DETR\ntop 5 / ảnh", L["iou0.3_top5"]), ("RF-DETR\ntop 10 / ảnh", L["iou0.3_top10"]),
       ("RF-DETR top 10\nbest (lạc quan)", B["iou0.3_top10"])]
fig, ax = plt.subplots(figsize=(12, 4.4))
w = 0.2
for j, (nhan, f, mau) in enumerate((("P @ IoU 0,3", lambda h: h["iou"]["p"] or 0, "#7a7a7a"),
                                     ("R @ IoU 0,3", lambda h: h["iou"]["r"] or 0, "#256abf"),
                                     ("R ghép tâm", lambda h: h["tam"]["r"] or 0, "#e07b39"),
                                     ("R vết < 20 px (tâm)", lambda h: h["theo_canh_ngan"]["<20"]["hit_tam"] / h["theo_canh_ngan"]["<20"]["n"], "#2a9d55"))):
    xs = [i + (j - 1.5) * w for i in range(len(cot))]
    vs = [f(h) for _, h in cot]
    ax.bar(xs, vs, w, label=nhan, color=mau)
    for x, v in zip(xs, vs):
        ax.text(x, v + 0.01, f"{v:.2f}", ha="center", fontsize=7)
ax.set_xticks(range(len(cot)))
ax.set_xticklabels([t for t, _ in cot], fontsize=8.5)
for i, (_, h) in enumerate(cot):
    ax.text(i, -0.13, f"{h['box_moi_anh']:.1f} box/ảnh", ha="center", fontsize=7.5, color="#52514e")
ax.set_ylim(-0.17, 0.85)
ax.axhline(0, color="#999", lw=0.6)
ax.set_title("Thử nghiệm A — RF-DETR học ~20 ảnh nhãn chuẩn Hydro (fold 1–3, 15 ảnh kiểm / 43 vết, không chung video) vs GPT zero-shot cùng ảnh", fontsize=9.5)
ax.legend(fontsize=8, frameon=False, ncol=4, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "a_so_gpt.png", dpi=130)

# 4 ảnh: Andy (xanh dương) · RF-DETR top 10 checkpoint cuối (đỏ)
import importlib.util  # noqa: E402
sp = importlib.util.spec_from_file_location("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))
E1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E1)
ds, ref = E1.nap_lv()
pr = {}
for f in (1, 2, 3):
    pr.update(json.loads((RUNS / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
crops = {r["ma"]: r["crop_xyxy"] for r in json.loads((ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
chon = [m for m in sorted(pr) if ref[m]["box"]][:4]
o = []
for ma in chon:
    a = next(x for x in ds if x["ma"] == ma)
    im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in ref[ma]["box"]:
        x, y, w_, h = b["bbox"]
        d.rectangle([x, y, x + w_, y + h], outline=(0, 120, 255), width=4)
    for b in sorted(pr[ma], key=lambda b: -b["score"])[:10]:
        x, y, w_, h = b["box"]
        d.rectangle([x, y, x + w_, y + h], outline=(255, 40, 40), width=3)
    c = crops[ma]
    im = im.crop((max(0, c[0] - 30), 0, min(im.width, c[2] + 30), im.height)).resize((int((c[2] - c[0] + 60) * 540 / 1080), 540))
    o.append((ma, im))
W = sum(i.width for _, i in o) + 10 * (len(o) - 1)
g = Image.new("RGB", (W, 570), "white")
x = 0
dg = ImageDraw.Draw(g)
for ma, i in o:
    g.paste(i, (x, 30))
    dg.text((x + 4, 8), ma, fill=(0, 0, 0))
    x += i.width + 10
g.save(HERE / "a_4_anh_top10.jpg", quality=88)
print("ok", chon)
