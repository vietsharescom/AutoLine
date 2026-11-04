"""Hình ALN-EXP-026: box trên ẢNH THẬT — 3 nhánh khởi tạo (COCO / Hydro 7 / Hydro 1), seed 1, nháp mặc định (cổng 0,3 · IoMin 0,5 · top 10).
Xanh lá = vết Andy vẽ (b3; box xoay vẽ đúng obb) · xanh dương = nháp khớp vết (IoU ≥ 0,3, hộp thẳng) · đỏ = nháp không khớp (FP) · vàng = bất định (ignore).
Chỉ dựng hình từ dự đoán đã lưu (runs/ALN-EXP-026/preds), không train. Cắt theo dải cáp để dễ nhìn.
  python experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/figs/ve_anh_that.py"""
import importlib.util
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sp = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)
A, E1 = H.A, H.E1
NHANH = [("coco", "COCO"), ("hydro7", "Hydro 7 lớp"), ("hydro1", "Hydro 1 lớp")]
SEED = 1
CHON = ["P03", "P10", "P12", "P02", "P11", "P09"]          # ảnh có box xoay nhiều nhất (Andy vẽ xiên theo vết) — P03 4 · P10 4 · P12 3 · P02 2 · P11 2 · P09 1


def iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax2, bx2) - max(a[0], b[0])), max(0, min(ay2, by2) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def ve_hop(d, b, mau, w):
    """b = obb [[x, y] × 4] (box xoay) hoặc bbox [x, y, w, h]."""
    if isinstance(b[0], (list, tuple)):
        d.polygon([tuple(p) for p in b], outline=mau, width=w)
    else:
        d.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=mau, width=w)


def main():
    ds, ref, crops = A.nap()
    du = json.loads((ROOT / "runs/ALN-EXP-021/du_lieu.json").read_text(encoding="utf-8"))
    fold = {a["ma"]: du["fold_video"][a["video"]] for a in ds}
    anh = {a["ma"]: a for a in ds}
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    o_w, o_h = 520, 760
    out = Image.new("RGB", (o_w * len(NHANH) + 150, o_h * len(CHON) + 60), "white")
    dr0 = ImageDraw.Draw(out)
    for j, (_, ten) in enumerate(NHANH):
        dr0.text((150 + j * o_w + 10, 15), f"{ten} · seed {SEED}", fill="black", font=font)
    for i, ma in enumerate(CHON):
        f = fold[ma]
        raw = {nh: json.loads((ROOT / "runs/ALN-EXP-026/preds" / f"{nh}_s{SEED}_f{f}_last.json").read_text(encoding="utf-8")) for nh, _ in NHANH}
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / anh[ma]["path"]).convert("RGB")
        x0, y0, x1, y1 = [int(round(v)) for v in crops[ma]]
        gt = [b["bbox"] for b in ref[ma]["box"]]
        gt_ve = [b.get("obb") or b["bbox"] for b in ref[ma]["box"]]           # vẽ đúng box xoay Andy vẽ (obb 4 đỉnh) nếu có
        bd = [b.get("obb") or b["bbox"] for b in ref[ma].get("bat_dinh", [])]
        dr0.text((10, 60 + i * o_h + o_h // 2), f"{ma}\nfold {f}\n{len(gt)} vết", fill="black", font=font)
        for j, (nh, _) in enumerate(NHANH):
            pr = [list(b) for b in H.lay_nhap(raw[nh].get(ma, []), 0.3, 0.5, 10)]
            c = im.copy()
            d = ImageDraw.Draw(c)
            for b in gt_ve:
                ve_hop(d, b, (0, 200, 0), 6)
            for b in bd:
                ve_hop(d, b, (240, 200, 0), 4)
            tp = fp = 0
            for b in pr:
                ok = any(iou(b, g) >= 0.3 for g in gt)
                tp += ok
                fp += not ok
                d.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=(30, 90, 255) if ok else (230, 20, 20), width=4)
            c = c.crop((x0, y0, x1, y1))
            c.thumbnail((o_w - 10, o_h - 40))
            out.paste(c, (150 + j * o_w, 60 + i * o_h))
            ImageDraw.Draw(out).text((150 + j * o_w, 60 + i * o_h + c.size[1] + 2), f"{len(pr)} nháp · khớp {tp} · FP {fp}", fill="black", font=font)
    p = HERE / "anh_that_seed1_xoay.jpg"
    out.save(p, quality=88)
    print(p)


if __name__ == "__main__":
    main()
