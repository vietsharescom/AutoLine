"""Hình bước 4 (EXP-032): (1) 3 ảnh Q4 có box Andy dài nhất — box Andy (xanh lá) vs nháp cấu hình khoá QĐ 125 seed 0 (đỏ = khớp IoU 0,5 ·
cam = trúng tâm nhưng IoU < 0,5 · xám = không chạm vết); (2) cỡ box Andy vẽ: pilot / E3 / Q4. Đọc runs/ALN-EXP-032/q4 + nhãn khoá.
    python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/ve_q4.py
"""
import importlib.util
import json
import sys
from pathlib import Path

EN = "--en" in sys.argv                                 # bản tiếng Anh cho báo cáo James (ALN-RPT-019)

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("tp", HERE / "tp.py")
TP = importlib.util.module_from_spec(sp)
sp.loader.exec_module(TP)
ds, ref = TP.nap_q4()
TP._va_e1_q4(ds, ref)
Q4 = TP.Q4
crops = {r["ma"]: r["crop_xyxy"] for r in json.loads((Q4 / "dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
rs = {}
for x in (Q4 / "goi_q4_v23_3luot.jsonl").read_text(encoding="utf-8").splitlines():
    if x.strip():
        r = json.loads(x)
        rs[r["key"]] = r
GL = {a["ma"]: [[tuple(b) for _, b in TP.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|{l}"))[0]] for l in (0, 1, 2)] for a in ds}
G = {m: v[0] for m, v in GL.items()}
lap = {m: [b for b in G[m] if TP._ho_tro(b, GL[m]) >= 2] for m in G}
raw = json.loads((Q4 / "preds/p23_hydro1_s0.json").read_text(encoding="utf-8"))
R7 = {a["ma"]: TP.S0.lay_nhap(raw[a["ma"]], gate=0.3, iom=0.5, top_k=7) for a in ds}
U = TP.gop(lap, R7)
try:
    F = ImageFont.truetype("arial.ttf", 15)
except OSError:
    F = ImageFont.load_default()
dai = {a["ma"]: max((max(b["bbox"][2], b["bbox"][3]) for b in ref[a["ma"]]["box"]), default=0) for a in ds}
chon = sorted(dai, key=lambda m: -dai[m])[:3]
O, tiles = 900, []
for m in chon:
    a = next(x for x in ds if x["ma"] == m)
    im = Image.open(ROOT / TP.S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
    c = crops[m]
    o = im.crop(tuple(c))
    k = O / o.height
    o = o.resize((int(o.width * k), O))
    d = ImageDraw.Draw(o)
    gold = [tuple(b["bbox"]) for b in ref[m]["box"]]
    for x, y, w, h in gold:
        d.rectangle([(x - c[0]) * k, (y - c[1]) * k, (x + w - c[0]) * k, (y + h - c[1]) * k], outline=(0, 220, 0), width=4)
    for b in U[m]:
        iou = max((TP.score.iou(b, g) for g in gold), default=0)
        tam = any(TP.tv.tam_trong(b, g, 0, 0) for g in gold)
        mau = (220, 0, 0) if iou >= 0.5 else (255, 140, 0) if tam else (130, 130, 130)
        x, y, w, h = b
        d.rectangle([(x - c[0]) * k, (y - c[1]) * k, (x + w - c[0]) * k, (y + h - c[1]) * k], outline=mau, width=3)
    tiles.append((m, o))
W = sum(o.width for _, o in tiles) + 20 * len(tiles) + 330
can = Image.new("RGB", (W, O + 30), "white")
d0 = ImageDraw.Draw(can)
x0 = 0
for m, o in tiles:
    d0.text((x0 + 4, 4), f"{m} · {len(ref[m]['box'])} {'labelled defects' if EN else 'vết Andy'} · {len(U[m])} {'draft boxes' if EN else 'box nháp'}",
            fill=(0, 0, 0), font=F)
    can.paste(o, (x0, 26))
    x0 += o.width + 20
CHU = (("labeller's box (Q4)", "draft matches, IoU ≥ 0.5", "draft hits the centre, IoU < 0.5", "draft misses all defects") if EN else
       ("vết Andy vẽ (Q4)", "nháp khớp IoU ≥ 0,5", "nháp trúng tâm, IoU < 0,5", "nháp không chạm vết"))
for i, (mau, t) in enumerate(zip(((0, 220, 0), (220, 0, 0), (255, 140, 0), (130, 130, 130)), CHU)):
    d0.rectangle([x0, 40 + 28 * i, x0 + 22, 54 + 28 * i], outline=mau, width=4)
    d0.text((x0 + 30, 39 + 28 * i), t, fill=(0, 0, 0), font=F)
can.save(HERE / "figs" / ("q4_example_en.png" if EN else "q4_vi_du.png"))
if EN:
    print("ok en", chon)
    sys.exit(0)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
fig, ax = plt.subplots(figsize=(7.5, 3.6))
for i, (ten, p) in enumerate((("pilot (82)", "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json"), ("E3 (60)", "runs/ALN-135/cvat/e3_khoa_20261103.json"),
                              ("Q4 (55)", "runs/ALN-135/cvat/q4_khoa_20261104.json"))):
    dd = json.loads((ROOT / p).read_text(encoding="utf-8"))["anh"]
    v = [max(b["bbox"][2], b["bbox"][3]) for x in dd.values() for b in x["box"]]
    ax.boxplot([v], positions=[i], widths=0.5, vert=False)
    ax.text(np.median(v), i + 0.33, f"TV {np.median(v):.0f} px · >400 px {np.mean(np.array(v) > 400):.0%}", ha="center", fontsize=8.5)
ax.set_yticks([0, 1, 2], ["pilot (82)", "E3 (60)", "Q4 (55)"])
ax.set_xlabel("cạnh dài box Andy vẽ (px, ảnh gốc 1.920 × 1.080)")
ax.set_title("Q4: Andy vẽ box dài hơn hẳn pilot / E3 → nháp nhiều đoạn không đạt IoU 0,5", fontsize=9.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "figs" / "q4_co_box.png", dpi=130)
print("ok", chon)
