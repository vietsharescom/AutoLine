"""ALN-EXP-030 — kiểm nhanh mask SAM 3 trên vết LineVue (README §3). Không train, không gọi API.
  python scripts/run_exp.py ALN-EXP-030 -- python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/m3.py --buoc thu    # 4 box PILOT (thử khô, không gold)
  … --buoc mask   # 60 box gold E3 + box nháp gộp U2 seed 0 khớp vết → mask + OBB (chỉ sau README APPROVED)
  … --buoc luoi   # lưới ảnh cho Andy xem (Đ / S / H)
  … --buoc cham   # cần runs/ALN-EXP-030/andy_xem.json → ket_qua.json
Dữ liệu gold / dải cáp / nháp đọc qua EXP-027 `s0.py` (sha kiểm ở `nap()`); SAM 3 = `autoline.dai_cap.Sam3Box` (cùng cách dải cáp)."""
import argparse
import importlib.util
import json
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-030"
sp = importlib.util.spec_from_file_location("s0", next((ROOT / "experiments").glob("ALN-EXP-027_*/s0.py")))
S = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S)
SEED = 0
CO = {"mat_vet": 0.05, "to_ca_hop": 0.90, "tran_ngoai_box": 0.20}      # cờ máy README §3


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _xyxy(b):
    return [b[0], b[1], b[0] + b[2], b[1] + b[3]]


def _obb(mask):
    import cv2
    ys, xs = np.nonzero(mask)
    if len(xs) < 3:
        return None
    r = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))
    return cv2.boxPoints(r).round(1).tolist()


def _do(mask, b):
    """Số đo hình học 1 mask so với box prompt (xywh)."""
    x0, y0, x1, y1 = [int(round(v)) for v in _xyxy(b)]
    a_box = max(1, (x1 - x0) * (y1 - y0))
    tong = int(mask.sum())
    trong = int(mask[max(0, y0):y1, max(0, x0):x1].sum())
    f_box = trong / a_box
    ngoai = (tong - trong) / tong if tong else 0.0
    co = (["mat_vet"] if f_box < CO["mat_vet"] else []) + (["to_ca_hop"] if f_box > CO["to_ca_hop"] else []) \
        + (["tran_ngoai_box"] if ngoai > CO["tran_ngoai_box"] else [])
    return {"mask_px": tong, "phu_box": round(f_box, 4), "ngoai_box": round(ngoai, 4), "co_may": co}


def _chay(sam, items, img_path, out_dir):
    """items: [{id, ma, path, box, lop}] → mask (.npy nén theo id) + số đo."""
    out_dir.mkdir(parents=True, exist_ok=True)
    kq, cache = [], {}
    for it in items:
        if it["path"] not in cache:
            cache = {it["path"]: Image.open(img_path / it["path"]).convert("RGB")}
        m, sc = sam.segment(cache[it["path"]], _xyxy(it["box"]))
        np.savez_compressed(out_dir / f"{it['id'].replace(':', '_')}.npz", m=m)
        kq.append({**{k: it[k] for k in ("id", "ma", "lop", "box")}, "sam3_iou": round(sc, 4), "obb": _obb(m), **_do(m, it["box"])})
    return kq


def buoc_thu():
    ds, ref, _ = S.A.nap()                                            # pilot T11 (không phải gold)
    items = []
    for a in ds[:2]:
        for i, b in enumerate(ref[a["ma"]]["box"][:2]):
            items.append({"id": f"{a['ma']}:b{i}", "ma": a["ma"], "path": a["path"], "box": b["bbox"], "lop": b["lop"]})
    from autoline.dai_cap import Sam3Box
    sam = Sam3Box(ROOT / "models" / "sam3")
    t = time.time()
    kq = _chay(sam, items, S.RAW, RUNS / "thu" / "mask")
    _w(RUNS / "thu" / "thu.json", {"items": kq, "giay": round(time.time() - t, 1), "vram_mb": sam.vram_mb()})
    sam.close()
    for r in kq:
        print(r["id"], r["lop"], "iou", r["sam3_iou"], "phu_box", r["phu_box"], "ngoai", r["ngoai_box"], r["co_may"], flush=True)
    luoi(kq, {a["ma"]: a for a in ds}, RUNS / "thu" / "mask", RUNS / "thu" / "luoi_thu.jpg")


def _nhap_u2(d):
    e3, ref = d["e3"], d["ref_e3"]
    cf = S._r(S.RUNS / "diem_lam_viec.json")["chon"]
    rf = {m: S.lay_nhap(v, **cf) for m, v in S._r(S.RUNS / "preds" / f"p23_hydro1_s{SEED}.json").items()}
    rs = {}
    for x in (S.RUNS / S.C["gpt"]["jsonl"]).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    gb = {a["ma"]: [tuple(b) for _, b in S.E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in e3}
    return S.gop_u2(gb, rf)


def _iou_box(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax2, bx2) - max(a[0], b[0])), max(0, min(ay2, by2) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def buoc_mask():
    d = S.nap()
    e3, ref = d["e3"], d["ref_e3"]
    with open(RUNS / "so_doc_gold.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "mask", "gold_sha256": S.C["gold"]["sha256"],
                            "muc_dich": "hình học box gold → mask (không chấm nháp)"}) + "\n")
    anh = {a["ma"]: a for a in e3}
    gold = [{"id": f"{m}:b{i}", "ma": m, "path": anh[m]["path"], "box": b["bbox"], "lop": b["lop"]}
            for m in sorted(ref) for i, b in enumerate(ref[m]["box"])]
    u2 = _nhap_u2(d)
    nhap = []
    for g in gold:                                                    # box nháp khớp vết gold tốt nhất (IoU ≥ 0,3)
        c = max(u2.get(g["ma"], []), key=lambda b: _iou_box(b, g["box"]), default=None)
        if c is not None and _iou_box(c, g["box"]) >= 0.3:
            nhap.append({"id": g["id"] + ":nhap", "ma": g["ma"], "path": g["path"], "box": list(c), "lop": g["lop"], "iou_box": _iou_box(c, g["box"])})
    from autoline.dai_cap import Sam3Box
    sam = Sam3Box(ROOT / "models" / "sam3")
    t = time.time()
    kg = _chay(sam, gold, S.RAW, RUNS / "mask")
    kn = _chay(sam, nhap, S.RAW, RUNS / "mask")
    for r, it in zip(kn, nhap):
        r["iou_box"] = round(it["iou_box"], 4)
        mg = np.load(RUNS / "mask" / f"{it['id'][:-5].replace(':', '_')}.npz")["m"]
        mn = np.load(RUNS / "mask" / f"{it['id'].replace(':', '_')}.npz")["m"]
        u = (mg | mn).sum()
        r["mask_iou_vs_gold"] = round(float((mg & mn).sum() / u), 4) if u else None
    _w(RUNS / "mask.json", {"gold": kg, "nhap_u2": kn, "giay": round(time.time() - t, 1), "vram_mb": sam.vram_mb()})
    sam.close()
    print(f"xong {len(kg)} mask gold · {len(kn)} mask nháp khớp", flush=True)


def luoi(kq, anh, mask_dir, out, cot=6, o=300):
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    hang = (len(kq) + cot - 1) // cot
    img = Image.new("RGB", (cot * o, hang * (o + 24)), "white")
    dr0 = ImageDraw.Draw(img)
    for k, r in enumerate(kq):
        a = anh[r["ma"]]
        im = Image.open(S.RAW / a["path"]).convert("RGB")
        m = np.load(mask_dir / f"{r['id'].replace(':', '_')}.npz")["m"]
        lop = np.zeros((*m.shape, 4), np.uint8)
        lop[m] = (255, 0, 255, 110)
        im = Image.alpha_composite(im.convert("RGBA"), Image.fromarray(lop)).convert("RGB")
        dr = ImageDraw.Draw(im)
        x0, y0, x1, y1 = _xyxy(r["box"])
        dr.rectangle([x0, y0, x1, y1], outline=(0, 200, 0), width=3)
        if r["obb"]:
            dr.polygon([tuple(p) for p in r["obb"]], outline=(255, 160, 0), width=2)
        pad = max(24, int(0.25 * max(x1 - x0, y1 - y0)))
        c = im.crop((max(0, int(x0) - pad), max(0, int(y0) - pad), min(im.width, int(x1) + pad), min(im.height, int(y1) + pad)))
        c.thumbnail((o - 6, o - 6))
        X, Y = (k % cot) * o, (k // cot) * (o + 24)
        img.paste(c, (X + 3, Y + 24))
        dr0.text((X + 4, Y + 3), f"{k + 1}. {r['id']} · {r['lop']}" + (" ⚑" if r["co_may"] else ""), fill="black", font=font)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=88)
    print(out, flush=True)


def buoc_luoi():
    d = S.nap()
    kq = S._r(RUNS / "mask.json")["gold"]
    luoi(kq, {a["ma"]: a for a in d["e3"]}, RUNS / "mask", HERE / "figs" / "luoi_mask_gold.jpg")


def buoc_cham():
    kq = S._r(RUNS / "mask.json")
    xem = S._r(RUNS / "andy_xem.json")                             # {"S": [số ô], "H": [số ô]} — mặc định Đ
    S_, H_ = set(xem.get("S", [])), set(xem.get("H", []))
    lop = {}
    for k, r in enumerate(kq["gold"], 1):
        r["andy"] = "H" if k in H_ else "S" if k in S_ else "D"
        v = lop.setdefault(r["lop"], {"n": 0, "D": 0, "S": 0, "H": 0, "co_may": 0})
        v["n"] += 1
        v[r["andy"]] += 1
        v["co_may"] += bool(r["co_may"])
    for v in lop.values():
        f = v["D"] / v["n"]
        v["ti_le_D"] = round(f, 3)
        v["ket_luan"] = "GIAO MASK" if f >= 0.70 else "GIAO MASK + CỜ" if f >= 0.40 else "CHỈ GIAO BOX"
    mi = [r["mask_iou_vs_gold"] for r in kq["nhap_u2"] if r.get("mask_iou_vs_gold") is not None]
    _w(HERE / "ket_qua.json", {"theo_lop": lop, "q2": {"n": len(mi), "mask_iou_trung_vi": round(float(np.median(mi)), 3) if mi else None},
                               "gold": kq["gold"], "nhap_u2": kq["nhap_u2"]})
    print(json.dumps({"theo_lop": lop, "q2_trung_vi": round(float(np.median(mi)), 3) if mi else None}, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["thu", "mask", "luoi", "cham"])
    a = ap.parse_args()
    {"thu": buoc_thu, "mask": buoc_mask, "luoi": buoc_luoi, "cham": buoc_cham}[a.buoc]()


if __name__ == "__main__":
    main()
