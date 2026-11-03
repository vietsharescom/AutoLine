"""Chi doc: ve 4 khung H20 co spaced strand — xanh la = box chuyen gia (spaced dam), xanh nhat = lop khac, do = GPT A-box."""
import runpy
import sys

ns = runpy.run_path(sys.argv[1] if len(sys.argv) > 1 else __file__.replace("h20_spaced_hinh.py", "h20_theo_lop.py"),
                    run_name="khong_chay")
A = ns["A"]
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

inv = {v: k for k, v in A.ctx().class_map.items()}
P = A.gpt_preds(A.gpt_rows(), ns["S"], "A-box")
frames = ["C01_A03_frame_000011", "C02_A01_frame_000305", "C02_A02_frame_000120", "C03_A03_frame_000123"]
tiles = []
font = ImageFont.truetype("arial.ttf", 34)
for f in frames:
    im = Image.open(A.ctx().path(f)).convert("RGB")
    d = ImageDraw.Draw(im)
    for g in A.golds_of(f):
        x, y, w, h = g["bbox"]
        sp = "spaced" in inv.get(g["class_id"], "")
        d.rectangle([x, y, x + w, y + h], outline=(0, 230, 0) if sp else (120, 200, 255), width=8 if sp else 5)
    for p in P.get(f, []):
        if p["box"]:
            x, y, w, h = p["box"]
            d.rectangle([x, y, x + w, y + h], outline=(255, 0, 0), width=6)
    lab = f"{f} | chuyen gia: " + ", ".join(inv.get(g["class_id"], "?") for g in A.golds_of(f)) + \
          " | GPT: " + (", ".join(p["label"] for p in P.get(f, [])) or "khong co box")
    im = im.resize((im.width // 2, im.height // 2))
    canvas = Image.new("RGB", (im.width, im.height + 50), "white")
    canvas.paste(im, (0, 50))
    ImageDraw.Draw(canvas).text((8, 8), lab, fill="black", font=ImageFont.truetype("arial.ttf", 22))
    tiles.append(canvas)
W = max(t.width for t in tiles)
out = Image.new("RGB", (W * 2, sum(t.height for t in tiles[::2])), "white")
y = 0
for i in range(0, 4, 2):
    out.paste(tiles[i], (0, y))
    out.paste(tiles[i + 1], (W, y))
    y += tiles[i].height
p = __file__.replace(".py", ".jpg")
out.save(p, quality=85)
print(p)
