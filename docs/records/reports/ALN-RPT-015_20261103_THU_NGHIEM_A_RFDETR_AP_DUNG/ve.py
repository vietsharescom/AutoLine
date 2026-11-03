"""Hình ALN-RPT-015: (1) R ghép tâm / R @ IoU 0,3 theo số nháp mỗi ảnh — RF-DETR (EXP-021) vs điểm GPT E1 + RF-DETR Hydro (EXP-020);
(2) lưới 15 ảnh kiểm fold 1–3: Andy (xanh dương) · RF-DETR top 10 (đỏ) · GPT v2.2 (xanh lá). Đọc runs/ (ngoài git), ghi figs/."""
import importlib.util
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
R21 = ROOT / "runs/ALN-EXP-021"
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)
k = json.loads((R21 / "ket_qua_T1_f123.json").read_text(encoding="utf-8"))
L, G = k["model"]["last"], k["gpt"]

# (1) đường theo top-K
K = [1, 3, 5, 10]
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
for ax, (ten, f) in zip(axs, (("R ghép tâm", lambda h: h["tam"]["r"]), ("R @ IoU 0,3", lambda h: h["iou"]["r"]))):
    ax.plot(K, [f(L[f"iou0.3_top{x}"]) for x in K], "-o", color="#d62828", label="RF-DETR học ~20 ảnh (EXP-021, cuối)")
    for x in K:
        ax.annotate(f"P {L[f'iou0.3_top{x}']['iou']['p']:.2f}", (x, f(L[f"iou0.3_top{x}"])), textcoords="offset points", xytext=(4, -12), fontsize=7, color="#d62828")
    for nh, mau, mk in (("v22", "#2a9d55", "s"), ("mo", "#8ab17d", "^"), ("v23", "#1d6f42", "D")):
        h = G[nh]["iou0.3"]
        ax.scatter([h["box_moi_anh"]], [f(h)], color=mau, marker=mk, s=60, label=f"GPT {nh} (P {h['iou']['p']:.2f})", zorder=3)
    ax.set_xlabel("số nháp / ảnh")
    ax.set_ylabel(ten)
    ax.set_ylim(0, 0.75)
    ax.set_xticks([1, 3, 5, 10])
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].legend(fontsize=7.5, frameon=False, loc="upper left")
fig.suptitle("Recall theo số nháp mỗi ảnh — 15 ảnh kiểm / 43 vết (fold 1–3, không chung video)", fontsize=10)
fig.tight_layout()
fig.savefig(FIG / "r_theo_so_nhap.png", dpi=130)

# (2) lưới 15 ảnh
sp = importlib.util.spec_from_file_location("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))
E1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E1)
ds, ref = E1.nap_lv()
_, _, rs = E1._du_lieu_lv("goi_lv.jsonl")
pr = {}
for f in (1, 2, 3):
    pr.update(json.loads((R21 / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
crops = {r["ma"]: r["crop_xyxy"] for r in json.loads((ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
o = []
for ma in sorted(pr):
    a = next(x for x in ds if x["ma"] == ma)
    im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in ref[ma]["box"]:
        x, y, w, h = b["bbox"]
        d.rectangle([x, y, x + w, y + h], outline=(0, 120, 255), width=5)
    for _, (x, y, w, h) in E1._anh_lv(a, ref, rs.get(f"lv|{ma}|x1|0"))[0]:
        d.rectangle([x - 4, y - 4, x + w + 4, y + h + 4], outline=(40, 200, 60), width=4)
    for b in sorted(pr[ma], key=lambda b: -b["score"])[:10]:
        x, y, w, h = b["box"]
        d.rectangle([x, y, x + w, y + h], outline=(255, 40, 40), width=3)
    c = crops[ma]
    im = im.crop((max(0, c[0] - 30), 0, min(im.width, c[2] + 30), im.height))
    im = im.resize((max(1, int(im.width * 420 / im.height)), 420))
    o.append((f"{ma} · Andy {len(ref[ma]['box'])}", im))
cot = 8
hang = [o[i:i + cot] for i in range(0, len(o), cot)]
Wg = max(sum(i.width for _, i in h) + 8 * (len(h) - 1) for h in hang)
g = Image.new("RGB", (Wg, len(hang) * 450), "white")
dg = ImageDraw.Draw(g)
for r, h in enumerate(hang):
    x = 0
    for nhan, i in h:
        g.paste(i, (x, r * 450 + 26))
        dg.text((x + 3, r * 450 + 6), nhan, fill=(0, 0, 0))
        x += i.width + 8
g.save(FIG / "luoi_15_anh_kiem.jpg", quality=86)
print("ok", len(o))
