"""ALN-EXP-094 v0.3 — tấm kiểm 24 điểm Andy: điểm (đỏ) + khối máy chọn (xanh) để Andy xác nhận máy chọn đúng mảng deposit cạnh điểm."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
K = json.loads((ROOT / "runs/ALN-EXP-094/v03/ket_qua.json").read_text(encoding="utf-8"))
rng = np.random.default_rng(20261112)
V = [o for o in K["vung"]]
pick = [V[i] for i in rng.permutation(len(V))[:24]]
tiles = []
for n, o in enumerate(pick, 1):
    im = Image.open(o["anh"]).convert("RGB"); d = ImageDraw.Draw(im)
    x, y, w, h = o["x"]; cx, cy = o["diem"][0]
    d.rectangle([x, y, x + w, y + h], outline=(0, 230, 0), width=3)
    for px, py in o["diem"]: d.ellipse([px - 7, py - 7, px + 7, py + 7], outline=(255, 0, 0), width=3)
    m = 120; X0, Y0 = max(0, int(min(x, cx) - m)), max(0, int(min(y, cy) - m)); X1, Y1 = min(im.width, int(max(x + w, cx) + m)), min(im.height, int(max(y + h, cy) + m))
    c = im.crop((X0, Y0, X1, Y1)); s = 260 / max(c.width, c.height); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    t = Image.new("RGB", (260, 285), (255, 255, 255)); t.paste(c, (0, 25))
    ImageDraw.Draw(t).text((4, 4), f"{n}. {o['nhom']} {o['rong_soi']:.2f}x{o['dai_soi']:.2f} soi", fill=(0, 0, 0)); tiles.append(t)
g = Image.new("RGB", (6 * 262, 4 * 287), (230, 230, 230))
for i, t in enumerate(tiles): g.paste(t, ((i % 6) * 262, (i // 6) * 287))
g.save(HERE / "figs" / "tam_kiem_v03.png"); print("ok", len(tiles))