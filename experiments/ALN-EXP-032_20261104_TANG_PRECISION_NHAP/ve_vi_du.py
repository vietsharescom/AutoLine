"""Hình ví dụ cho báo cáo EXP-032: (1) lưới ví dụ từng nhóm box (box nháp đỏ · vết Andy xanh lá · bất định vàng);
(2) 3 ảnh pilot nguyên khung dải cáp với mọi box U2 tô màu theo nhóm. Đọc runs/ALN-EXP-032/audit_tu_dong.json + nhan_mat_claude.json.
    python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/ve_vi_du.py
"""
import importlib.util
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-032"
sp = importlib.util.spec_from_file_location("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))
E1 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(E1)
ds, ref = E1.nap_lv()
PATH = {a["ma"]: ROOT / E1.CFG["lv"]["anh"] / a["path"] for a in ds}
CROP = {r["ma"]: r["crop_xyxy"] for r in json.loads((ROOT / "runs/ALN-EXP-019/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]}
AU = json.loads((RUNS / "audit_tu_dong.json").read_text(encoding="utf-8"))
MAT = json.loads((RUNS / "nhan_mat_claude.json").read_text(encoding="utf-8"))
for x in AU["box"]:
    if x["nhom"] == "can_xem":
        x["nhom"] = MAT["nhan"][x["ma_xem"]]
        x["nghi"] = MAT["ghi_chu"].get(x["ma_xem"]) == "nghi"
TEN = {"TP": "đúng (IoU ≥ 0,5)", "trung": "trùng trên vết đã khớp → xoá", "lech_hinh": "lệch hình → kéo sửa", "anh_sach": "ảnh không vết → xoá",
       "ngoai_cap": "ngoài sợi cáp → xoá", "ket_cau_soi": "kết cấu / khe sợi → xoá", "nen": "nền thân cáp → xoá",
       "bong_phan_xa": "bóng / phản xạ → xoá", "duong_toi_manh": "đường tối mảnh → xoá", "khac": "khác (nghi vết nhỏ chưa vẽ)"}
MAU = {"TP": (42, 157, 85), "trung": (244, 162, 97), "lech_hinh": (233, 196, 106), "anh_sach": (214, 40, 40), "ngoai_cap": (123, 44, 191),
       "ket_cau_soi": (144, 190, 109), "nen": (108, 117, 125), "bong_phan_xa": (72, 149, 239), "duong_toi_manh": (52, 58, 64), "khac": (201, 200, 194)}
try:
    F = ImageFont.truetype("arial.ttf", 15)
    FS = ImageFont.truetype("arial.ttf", 13)
except OSError:
    F = FS = ImageFont.load_default()


def ve_gold(d, m, dx, dy, k):
    for b in ref[m]["box"]:
        x, y, w, h = b["bbox"]
        d.rectangle([(x - dx) * k, (y - dy) * k, (x + w - dx) * k, (y + h - dy) * k], outline=(0, 230, 0), width=2)
    for b in ref[m]["bat_dinh"]:
        x, y, w, h = b["bbox"]
        d.rectangle([(x - dx) * k, (y - dy) * k, (x + w - dx) * k, (y + h - dy) * k], outline=(255, 215, 0), width=2)


def luoi_vi_du():
    rd = random.Random(20261104)
    O, COT = 260, 4
    nhom = list(TEN)
    can = Image.new("RGB", (COT * O + 250, len(nhom) * (O + 6)), "white")
    d0 = ImageDraw.Draw(can)
    for i, g in enumerate(nhom):
        xs = [x for x in AU["box"] if x["nhom"] == g]
        d0.text((6, i * (O + 6) + O / 2 - 20), TEN[g], fill=MAU[g] if g != "khac" else (90, 90, 90), font=F)
        d0.text((6, i * (O + 6) + O / 2 + 2), f"{len(xs)} box", fill=(80, 80, 80), font=FS)
        for j, x in enumerate(rd.sample(xs, min(COT, len(xs)))):
            im = Image.open(PATH[x["ma"]]).convert("RGB")
            bx, by, bw, bh = x["box"]
            s = max(bw, bh) * 1.0 + 50
            cx, cy = bx + bw / 2, by + bh / 2
            c = (max(0, cx - s), max(0, cy - s), min(im.width, cx + s), min(im.height, cy + s))
            o = im.crop(tuple(int(v) for v in c))
            k = O / max(o.width, o.height)
            o = o.resize((int(o.width * k), int(o.height * k)))
            d = ImageDraw.Draw(o)
            ve_gold(d, x["ma"], c[0], c[1], k)
            d.rectangle([(bx - c[0]) * k, (by - c[1]) * k, (bx + bw - c[0]) * k, (by + bh - c[1]) * k], outline=(255, 0, 0), width=3)
            can.paste(o, (250 + j * O, i * (O + 6)))
            d0.text((250 + j * O + 4, i * (O + 6) + 2), x["ma"], fill=(255, 255, 0), font=FS)
    can.save(HERE / "figs" / "vi_du_nhom_box.png")


def anh_nguyen(mas):
    O = 900
    tiles = []
    for m in mas:
        im = Image.open(PATH[m]).convert("RGB")
        c = CROP[m]
        o = im.crop(tuple(c))
        k = O / o.height
        o = o.resize((int(o.width * k), O))
        d = ImageDraw.Draw(o)
        ve_gold(d, m, c[0], c[1], k)
        for x in AU["box"]:
            if x["ma"] != m or x["nhom"] == "trong_bat_dinh":
                continue
            bx, by, bw, bh = x["box"]
            d.rectangle([(bx - c[0]) * k, (by - c[1]) * k, (bx + bw - c[0]) * k, (by + bh - c[1]) * k], outline=MAU[x["nhom"]], width=4)
        tiles.append((m, o))
    W = sum(o.width for _, o in tiles) + 20 * len(tiles) + 300
    can = Image.new("RGB", (W, O + 30), "white")
    d0 = ImageDraw.Draw(can)
    x0 = 0
    for m, o in tiles:
        n = sum(1 for x in AU["box"] if x["ma"] == m)
        d0.text((x0 + 4, 4), f"{m} · {n} box nháp · {len(ref[m]['box'])} vết Andy", fill=(0, 0, 0), font=F)
        can.paste(o, (x0, 26))
        x0 += o.width + 20
    y = 40
    for g in TEN:
        d0.rectangle([x0, y, x0 + 22, y + 14], outline=MAU[g], width=4)
        d0.text((x0 + 30, y - 1), TEN[g], fill=(0, 0, 0), font=FS)
        y += 26
    d0.rectangle([x0, y, x0 + 22, y + 14], outline=(0, 230, 0), width=3)
    d0.text((x0 + 30, y - 1), "vết Andy vẽ (gold pilot)", fill=(0, 0, 0), font=FS)
    d0.rectangle([x0, y + 26, x0 + 22, y + 40], outline=(255, 215, 0), width=3)
    d0.text((x0 + 30, y + 25), "vùng bất định", fill=(0, 0, 0), font=FS)
    can.save(HERE / "figs" / "vi_du_anh_nguyen.png")


luoi_vi_du()
dem = {}
for x in AU["box"]:
    dem.setdefault(x["ma"], set()).add(x["nhom"])
chon = sorted(dem, key=lambda m: -len(dem[m]))[:3]
anh_nguyen(chon)
print("ok", chon)
