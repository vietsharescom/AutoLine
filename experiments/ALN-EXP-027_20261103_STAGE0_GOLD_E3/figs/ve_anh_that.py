"""Hình ALN-EXP-027: box trên ẢNH THẬT gold E3 — GPT v2.3 · RF-DETR Hydro 1 lớp (seed 0) · gộp U2 (seed 0), điểm làm việc đã chốt (diem_lam_viec.json).
Xanh lá = vết Andy vẽ (gold, box xoay vẽ đúng obb) · xanh dương = nháp khớp vết (IoU ≥ 0,3, hộp thẳng) · đỏ = nháp không khớp · vàng = bất định (ignore).
Chỉ dựng hình từ dự đoán / lượt GPT đã lưu (runs/ALN-EXP-027), không train, không gọi GPT. Cắt theo dải cáp.
  python experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/figs/ve_anh_that.py"""
import importlib.util
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("s0", HERE.parent / "s0.py")
S = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S)
SEED = 0
CHON = ["E3-01", "E3-05", "E3-03", "E3-17", "E3-18", "E3-16"]   # nhiều vết · vệt to · welded · cáp to (2) · ảnh sạch thật


def iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax2, bx2) - max(a[0], b[0])), max(0, min(ay2, by2) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def ve_hop(d, b, mau, w):
    if isinstance(b[0], (list, tuple)):
        d.polygon([tuple(p) for p in b], outline=mau, width=w)
    else:
        d.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=mau, width=w)


def main():
    d = S.nap()
    e3, ref = d["e3"], d["ref_e3"]
    anh = {a["ma"]: a for a in e3}
    crops = S._crops()
    cf = S._r(S.RUNS / "diem_lam_viec.json")["chon"]
    rf = {m: S.lay_nhap(v, **cf) for m, v in S._r(S.RUNS / "preds" / f"p23_hydro1_s{SEED}.json").items()}
    rs = {}
    for x in (S.RUNS / S.C["gpt"]["jsonl"]).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    gb = {a["ma"]: [tuple(b) for _, b in S.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in e3}
    nhanh = [("GPT v2.3", gb), (f"RF-DETR Hydro 1 · seed {SEED}", rf), (f"Gộp U2 · seed {SEED}", S.gop_u2(gb, rf))]
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    o_w, o_h = 430, 760
    out = Image.new("RGB", (o_w * len(nhanh) + 150, o_h * len(CHON) + 60), "white")
    dr0 = ImageDraw.Draw(out)
    for j, (ten, _) in enumerate(nhanh):
        dr0.text((150 + j * o_w + 10, 15), ten, fill="black", font=font)
    for i, ma in enumerate(CHON):
        im = Image.open(S.RAW / anh[ma]["path"]).convert("RGB")
        x0, y0, x1, y1 = [int(round(v)) for v in crops[ma]]
        gt = [b["bbox"] for b in ref[ma]["box"]]
        gt_ve = [b.get("obb") or b["bbox"] for b in ref[ma]["box"]]
        bd = [b.get("obb") or b["bbox"] for b in ref[ma]["bat_dinh"]]
        dr0.text((10, 60 + i * o_h + o_h // 2), f"{ma}\n{len(gt)} vết\n{len(bd)} bất định", fill="black", font=font)
        for j, (_, nb) in enumerate(nhanh):
            c = im.copy()
            dr = ImageDraw.Draw(c)
            for b in bd:
                ve_hop(dr, b, (230, 180, 0), 3)
            for b in gt_ve:
                ve_hop(dr, b, (0, 170, 0), 4)
            for b in nb.get(ma, []):
                ok = any(iou(b, g) >= 0.3 for g in gt)
                ve_hop(dr, b, (30, 90, 230) if ok else (220, 30, 30), 3)
            c = c.crop((x0, y0, x1, y1))
            c.thumbnail((o_w - 20, o_h - 20))
            out.paste(c, (150 + j * o_w + 10, 50 + i * o_h + 10))
    out.save(HERE / "anh_that_e3.jpg", quality=88)
    print(HERE / "anh_that_e3.jpg")


if __name__ == "__main__":
    main()
