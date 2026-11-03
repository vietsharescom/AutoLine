"""Hình E1-LV (README §4): 25 ảnh dải cáp ×1 — box Andy b3 (xanh dương = xoay, trắng = thẳng) vs box GPT (đỏ); + cột P / R ×1 / ×2 có KTC."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
E = HERE.parent
kq = json.loads((E / "ket_qua_lv.json").read_text(encoding="utf-8"))
ds = json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]
ref = json.loads((ROOT / "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json").read_text(encoding="utf-8"))["anh"]
rs = {}
for x in (ROOT / "runs/ALN-EXP-019/goi_lv.jsonl").read_text(encoding="utf-8").splitlines():
    if x.strip():
        r = json.loads(x)
        rs[r["key"]] = r
font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 26)
o = []
for a in ds:
    r = rs[f"lv|{a['ma']}|x1|0"]
    x1, y1, x2, y2 = r["crop_xyxy"]
    im = Image.open(ROOT / "data/raw/linevue" / a["path"]).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in ref[a["ma"]]["box"]:
        if b.get("obb"):
            d.polygon([tuple(p) for p in b["obb"]], outline=(0, 200, 255), width=3)
        else:
            x, y, w, h = b["bbox"]
            d.rectangle([x, y, x + w, y + h], outline=(255, 255, 255), width=3)
    W, H = r["wh_gui"]
    for bb in (r.get("parsed") or {}).get("boxes", []):
        p = bb["bbox_2d"]
        d.rectangle([x1 + p[0] * W / 1000, y1 + p[1] * H / 1000, x1 + p[2] * W / 1000, y1 + p[3] * H / 1000], outline=(255, 40, 40), width=4)
    t = im.crop((x1, y1, x2, y2))
    t = t.resize((int(t.width * 540 / t.height), 540), Image.LANCZOS)
    k = Image.new("RGB", (t.width, 580), "white")
    k.paste(t, (0, 40))
    th = next(z for z in kq["cau_hinh"]["x1"]["theo_anh"] if z["ma"] == a["ma"])
    ImageDraw.Draw(k).text((4, 4), f"{a['ma']} A{th['ref']} G{th['gpt']} TP{th['tp']}", fill="black", font=font)
    o.append(k)
G = Image.new("RGB", (sum(t.width for t in o) // 2 + 300, 1170), (230, 230, 230))
x = y = 0
for i, t in enumerate(o):
    if i == 13:
        x, y = 0, 590
    G.paste(t, (x, y))
    x += t.width + 4
G.save(HERE / "lv_25_anh_x1.png")

fig, ax = plt.subplots(figsize=(6, 3.4), dpi=130)
for j, (ten, mau) in enumerate((("p", "#4c78a8"), ("r", "#e45756"))):
    for i, z in enumerate((1, 2)):
        h = kq["cau_hinh"][f"x{z}"]
        v, (lo, hi) = h["iou"][ten], h["iou_ktc"][ten]
        ax.bar(i * 3 + j, v, color=mau, label=ten.upper() if i == 0 else None)
        ax.errorbar(i * 3 + j, v, yerr=[[v - lo], [hi - v]], color="black", capsize=4)
ax.axhline(0.5, color="#4c78a8", ls="--", lw=1)
ax.axhline(0.2, color="#e45756", ls="--", lw=1)
ax.set_xticks([0.5, 3.5], [f"×1 · D6 {kq['cau_hinh']['x1']['d6']['trang_thai']}", f"×2 · D6 {kq['cau_hinh']['x2']['d6']['trang_thai']}"])
ax.set_ylim(0, 1)
ax.set_title("E1-LV: P / R @ IoU 0,5 (KTC 95 % theo video) — sàn D6: P 0,5 · R 0,2", fontsize=9)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "lv_p_r_d6.png")
print("ok")
