"""Hình ALN-RPT-017: (1) P–R mọi cách lấy nháp (EXP-021 / 022 / 023 / 024) trên 15 ảnh kiểm; (2) lưới 4 ảnh × 4 nguồn:
Andy · GPT v2.3 · RF-DETR COCO · RF-DETR Hydro 1 lớp (cách lấy nháp mặc định QĐ 104). Đọc runs/ + JSON kết quả trong experiments/, ghi figs/.
dataviz: màu theo nguồn, cố định — GPT xanh #2a78d6 · COCO cam #eb6834 · Hydro 7 lớp aqua #1baf7a · Hydro 1 lớp vàng #eda100 · gộp tím #6250d6;
nhãn trực tiếp, không mã hoá bằng màu một mình."""
import importlib.util
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EXP = ROOT / "experiments"
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)
INK, INK2, NEN = "#0b0b0b", "#52514e", "#fcfcfb"
MAU = {"GPT": "#2a78d6", "COCO": "#eb6834", "Hydro 7 lớp": "#1baf7a", "Hydro 1 lớp": "#eda100", "gộp": "#6250d6"}


def j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


k22 = j(next(EXP.glob("ALN-EXP-022_*/ket_qua_hydro7_hydro1.json")))["ket_qua"]
k24 = j(next(EXP.glob("ALN-EXP-024_*/u5.json")))["ket_qua"]

# (1) P–R
diem = [("GPT v2.3", "GPT", k22["GPT v2.3 (mốc)"]["mac_dinh"]),
        ("COCO", "COCO", k22["coco (EXP-021)"]["mac_dinh"]),
        ("Hydro 7 lớp", "Hydro 7 lớp", k22["hydro7"]["mac_dinh"]),
        ("Hydro 1 lớp", "Hydro 1 lớp", k22["hydro1"]["mac_dinh"]),
        ("COCO + GPT (U2)", "gộp", k22["coco (EXP-021)"]["gop_U2_gpt"]),
        ("Hydro 7 + GPT (U2)", "gộp", k22["hydro7"]["gop_U2_gpt"]),
        ("Hydro 1 + GPT (U2)", "gộp", k22["hydro1"]["gop_U2_gpt"]),
        ("Hydro 1 + GPT + cổng (U5)", "gộp", k24["hydro1"]["U5-0.3"])]
fig, ax = plt.subplots(figsize=(9, 5.2), facecolor=NEN)
ax.set_facecolor(NEN)
lech = {"Hydro 1 + GPT (U2)": (8, -12), "Hydro 1 lớp": (8, 6), "Hydro 7 lớp": (-150, -16), "Hydro 7 + GPT (U2)": (8, 4),
        "Hydro 1 + GPT + cổng (U5)": (8, 2)}
for ten, nhom, h in diem:
    ax.scatter(h["R03"], h["P"], s=40 + 10 * h["box_anh"], color=MAU[nhom], edgecolor=NEN, linewidth=2, zorder=3,
               marker="D" if nhom == "gộp" else "o")
    ax.annotate(f"{ten} · {h['box_anh']:.1f} box/ảnh", (h["R03"], h["P"]), textcoords="offset points",
                xytext=lech.get(ten, (8, 3)), fontsize=8, color=INK2)
ax.set_xlabel("R @ IoU 0,3 (43 vết)", color=INK2)
ax.set_ylabel("P @ IoU 0,3", color=INK2)
ax.set_xlim(0.28, 0.66)
ax.set_title("Mọi cách lấy nháp trên cùng 15 ảnh kiểm — tròn = một nguồn · thoi = gộp với GPT · cỡ = box / ảnh",
             fontsize=9.5, color=INK)
ax.grid(alpha=0.25, color=INK2)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(colors=INK2)
fig.tight_layout()
fig.savefig(FIG / "pr_moi_cach.png", dpi=140, facecolor=NEN)

# (2) lưới ảnh
sp = importlib.util.spec_from_file_location("h", next(EXP.glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)
A, E1 = H.A, H.E1
ds, ref, crops = A.nap()
_, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
nguon = {"COCO": {}, "Hydro 1 lớp": {}}
for f in (1, 2, 3):
    nguon["COCO"].update(j(ROOT / f"runs/ALN-EXP-021/preds/T1_f{f}_last.json"))
    nguon["Hydro 1 lớp"].update(j(ROOT / f"runs/ALN-EXP-022/preds/hydro1_f{f}_last.json"))
CHON = ["P01", "P12", "P13", "P18"]
RGB = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in MAU.items()}
RGB["Andy"] = (11, 11, 11)
try:
    font = ImageFont.truetype("arial.ttf", 18)
except OSError:
    font = ImageFont.load_default()
hang = []
for ma in CHON:
    a = next(x for x in ds if x["ma"] == ma)
    goc = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
    c = crops[ma]
    box_nguon = {"Andy": [tuple(b["bbox"]) for b in ref[ma]["box"]],
                 "GPT": [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{ma}|x1|0"))[0]],
                 "COCO": H.lay_nhap(nguon["COCO"][ma], 0.3, 0.5, 10),
                 "Hydro 1 lớp": H.lay_nhap(nguon["Hydro 1 lớp"][ma], 0.3, 0.5, 10)}
    o = []
    for ten, bx in box_nguon.items():
        im = goc.copy()
        d = ImageDraw.Draw(im)
        for x, y, w, h in bx:
            d.rectangle([x, y, x + w, y + h], outline=RGB[ten], width=6)
        im = im.crop((max(0, c[0] - 30), 0, min(im.width, c[2] + 30), im.height))
        im = im.resize((max(1, int(im.width * 520 / im.height)), 520))
        o.append((f"{ma} · {ten}\n{len(bx)} box", im))
    hang.append(o)
W = max(sum(i.width for _, i in h) + 10 * (len(h) - 1) for h in hang) + 40
g = Image.new("RGB", (W, len(hang) * 590), NEN)
dg = ImageDraw.Draw(g)
for r, h in enumerate(hang):
    x = 0
    for nhan, i in h:
        g.paste(i, (x, r * 590 + 58))
        dg.multiline_text((x + 4, r * 590 + 6), nhan, fill=(11, 11, 11), font=font, spacing=2)
        x += i.width + 10
    x += 30
g.save(FIG / "luoi_4_anh_4_nguon.jpg", quality=88)
print("ok")
