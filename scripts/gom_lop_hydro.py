"""ALN-278 (Andy Tin #1116 / #1122 / #1142) — gom TOÀN BỘ ảnh một lớp Hydro cho Andy review TRƯỚC khi phân tích.
!! Tin #1186: thư mục đầu ra (cABLEhYDRO/<TEN>_HYDRO*, _CAT, _THEO_VET) đã thay bằng Andy1011/KHAO_SAT_DAC_TINH (scripts/gom_khao_sat_8_lop.py);
   module này còn dùng cho hàm doc() / ve(). Không chạy main() nữa trừ khi Andy yêu cầu.

Đầu ra (chép, không di chuyển — gốc data/raw/cableinspect_ad giữ nguyên; Andy1011/ ngoài git):
  Andy1011/cABLEhYDRO/<TEN>_HYDRO/Cable_n/*.png          ảnh gốc mọi khung có box lớp đó
  Andy1011/cABLEhYDRO/<TEN>_HYDRO/chi_muc_<ten>_hydro.csv  cable · file · src · anomaly_id · gradation · bbox · co_mask
  Andy1011/cABLEhYDRO/<TEN>_HYDRO_THEO_VET/<vet>_<muc>.png  1 tấm / vết: phóng to khung đại diện + cả khung + dải MỌI khung của vết
  Andy1011/cABLEhYDRO/<TEN>_HYDRO_THEO_VET/_TONG_<n>_VET_DANH_SO.png + _so_thu_tu.txt
Box đỏ = vết đang xem · viền xanh lơ = mask seg người vẽ (nếu có) · box vàng mảnh = lỗi khác trong khung.
    python scripts/gom_lop_hydro.py "long scratch" SCRATCH
"""
import ast, csv, json, shutil, sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
HY = ROOT / "data/raw/cableinspect_ad"
FONT = ImageFont.truetype("arial.ttf", 22) if Path("C:/Windows/Fonts/arial.ttf").exists() else ImageFont.load_default()
FONT_S = ImageFont.truetype("arial.ttf", 15) if Path("C:/Windows/Fonts/arial.ttf").exists() else ImageFont.load_default()


def _attr(a):
    at = a.get("attributes", {})
    return at if isinstance(at, dict) else ast.literal_eval(at)


def doc(lop):
    from pycocotools import mask as MU
    vet = defaultdict(list)  # (cap, anomaly_id) -> [dict]
    khac = defaultdict(list)  # src -> [box lỗi khác]
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        seg = {}
        p = HY / f"cable_{cap}_seg.json"
        if p.exists():
            s = json.loads(p.read_text(encoding="utf-8"))
            ims = {str(i["id"]): i["file_name"] for i in s["images"]}
            for a in s["annotations"]:
                if cat.get(int(a["category_id"])) != lop:
                    continue
                sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
                r = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
                seg[(ims[str(a["image_id"])], _attr(a).get("anomaly_id"))] = MU.decode(r)
        for a in d["annotations"]:
            at = _attr(a); f = im[a["image_id"]]; box = [float(v) for v in a["bbox"]]
            if cat[a["category_id"]] == lop:
                an = at.get("anomaly_id")
                vet[(cap, an)].append({"cap": cap, "src": f, "an": an, "muc": at.get("gradation"), "box": box, "mask": seg.get((f, an))})
            else:
                khac[f].append(box)
    return vet, khac


def ve(img, r, khac):
    out = img.copy()
    for b in khac:
        x, y, w, h = map(int, b); cv2.rectangle(out, (x, y), (x + w, y + h), (0, 220, 255), 1)
    if r["mask"] is not None:
        cs, _ = cv2.findContours(r["mask"].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(out, cs, -1, (255, 255, 0), 2)
    x, y, w, h = map(int, r["box"]); cv2.rectangle(out, (x, y), (x + w, y + h), (0, 0, 255), 3)
    return out


def cat_vung(img, box, cao, rong):
    x, y, w, h = box; cx, cy = x + w / 2, y + h / 2
    s = max(w, h) * 1.6 + 40
    x0, y0 = int(max(0, cx - s / 2)), int(max(0, cy - s / 2))
    x1, y1 = int(min(img.shape[1], cx + s / 2)), int(min(img.shape[0], cy + s / 2))
    c = img[y0:y1, x0:x1]
    k = min(rong / c.shape[1], cao / c.shape[0])
    return cv2.resize(c, (max(1, int(c.shape[1] * k)), max(1, int(c.shape[0] * k))), interpolation=cv2.INTER_CUBIC)


def tam_vet(ten, rs, khac):
    rs = sorted(rs, key=lambda r: r["src"])
    dd = max(rs, key=lambda r: (r["mask"] is not None, r["box"][2] * r["box"][3]))
    img = cv2.imread(str(HY / dd["src"])); v = ve(img, dd, khac[dd["src"]])
    W = 1600; zoom = cat_vung(v, dd["box"], 780, 780)
    full = cv2.resize(v, (W - 800 - 10, int(v.shape[0] * (W - 810) / v.shape[1])))
    o = 110; n = len(rs); cot = 8; hang = (n + cot - 1) // cot; th = 190
    H = 40 + max(780, full.shape[0]) + 20 + hang * (th + 24)
    can = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(can)
    co_mask = sum(r["mask"] is not None for r in rs)
    dr.text((8, 8), f"{ten} · {n} khung · {co_mask} có mask · đại diện {Path(dd['src']).name}", fill="black", font=FONT)
    can.paste(Image.fromarray(cv2.cvtColor(zoom, cv2.COLOR_BGR2RGB)), (0, 40))
    can.paste(Image.fromarray(cv2.cvtColor(full, cv2.COLOR_BGR2RGB)), (810, 40))
    y0 = 40 + max(780, full.shape[0]) + 20; tw = W // cot
    for i, r in enumerate(rs):
        im2 = cv2.imread(str(HY / r["src"])); c = cat_vung(ve(im2, r, khac[r["src"]]), r["box"], th, tw - 6)
        x, y = (i % cot) * tw, y0 + (i // cot) * (th + 24)
        can.paste(Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)), (x, y + 20))
        dr.text((x + 2, y), Path(r["src"]).stem.replace("_frame_", " f"), fill="black", font=FONT_S)
    return can, dd


def main(lop, ten):
    vet, khac = doc(lop)
    goc = ROOT / "Andy1011/cABLEhYDRO" / f"{ten}_HYDRO"; tv = ROOT / "Andy1011/cABLEhYDRO" / f"{ten}_HYDRO_THEO_VET"
    goc.mkdir(parents=True, exist_ok=True); tv.mkdir(parents=True, exist_ok=True)
    dong, chep = [], set()
    for (cap, an), rs in sorted(vet.items()):
        for r in rs:
            dich = f"Cable_{cap}/{Path(r['src']).name}"
            if dich not in chep:
                (goc / f"Cable_{cap}").mkdir(exist_ok=True)
                if not (goc / dich).exists():
                    shutil.copy2(HY / r["src"], goc / dich)
                chep.add(dich)
            x, y, w, h = r["box"]
            dong.append([cap, dich, r["src"], an, r["muc"], round(x, 1), round(y, 1), round(w, 1), round(h, 1), int(r["mask"] is not None)])
    with open(goc / f"chi_muc_{ten.lower()}_hydro.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["cable", "file", "src", "anomaly_id", "gradation", "x", "y", "w", "h", "co_mask"]); w.writerows(dong)
    # Andy Tin #1146: 1 thư mục theo lớp, MỖI ẢNH 1 LẦN (không trùng), mọi box lớp đó vẽ trên ảnh, CẮT quanh vết, tên giữ mã ảnh gốc
    cat_dir = ROOT / "Andy1011/cABLEhYDRO" / f"{ten}_HYDRO_CAT"; cat_dir.mkdir(parents=True, exist_ok=True)
    theo_anh = defaultdict(list)
    for (cap, an), rs in vet.items():
        for r in rs:
            theo_anh[r["src"]].append(r)
    dong_cat = []
    for src, rs in sorted(theo_anh.items()):
        img = cv2.imread(str(HY / src)); H, W = img.shape[:2]
        for r in rs:
            img = ve(img, r, [])
        for b in khac[src]:
            x, y, w, h = map(int, b); cv2.rectangle(img, (x, y), (x + w, y + h), (0, 220, 255), 1)
        xs = [r["box"][0] for r in rs] + [r["box"][0] + r["box"][2] for r in rs]
        ys = [r["box"][1] for r in rs] + [r["box"][1] + r["box"][3] for r in rs]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        bw, bh = max(max(xs) - min(xs) + 240, 500), max(max(ys) - min(ys) + 240, 380)
        x0, y0 = int(max(0, cx - bw / 2)), int(max(0, cy - bh / 2)); x1, y1 = int(min(W, cx + bw / 2)), int(min(H, cy + bh / 2))
        c = img[y0:y1, x0:x1].copy()
        for r in rs:
            x, y = int(r["box"][0]) - x0, int(r["box"][1]) - y0
            cv2.putText(c, f"C{r['cap']}_{r['an']}",(max(2, x), max(22, y - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        if c.shape[1] < 1000:
            k = 1000 / c.shape[1]; c = cv2.resize(c, (1000, int(c.shape[0] * k)), interpolation=cv2.INTER_CUBIC)
        ids = "+".join(sorted({f"C{r['cap']}_{r['an']}" for r in rs}))
        ten_f = f"{Path(src).stem}__{ids}.jpg"
        cv2.imwrite(str(cat_dir / ten_f), c, [cv2.IMWRITE_JPEG_QUALITY, 95])
        dong_cat.append([ten_f, src, ids, rs[0]["muc"], len(rs), x0, y0, x1, y1])
    with open(cat_dir / f"chi_muc_{ten.lower()}_cat.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["file_cat", "src", "anomaly_ids", "gradation", "n_box", "cat_x0", "cat_y0", "cat_x1", "cat_y1"]); w.writerows(dong_cat)
    print(f"CAT: {len(dong_cat)} ảnh (mỗi ảnh 1 lần) → {cat_dir}")
    if "--chi-cat" in sys.argv:
        return
    # Andy Tin #1145: mỗi vết 1 thư mục → mỗi video 1 thư mục con, ảnh CỠ GỐC có vẽ box / mask (tấm gộp quá nhỏ)
    for i, ((cap, an), rs) in enumerate(sorted(vet.items()), 1):
        d0 = tv / f"{i:02d}_C{cap}_{an}_{rs[0]['muc']}"
        for r in sorted(rs, key=lambda r: r["src"]):
            p = Path(r["src"]); dv = d0 / p.stem.split("_frame")[0]  # vd C01_A03 = 1 lượt quay
            dv.mkdir(parents=True, exist_ok=True)
            img = ve(cv2.imread(str(HY / r["src"])), r, khac[r["src"]])
            cv2.imwrite(str(dv / (p.stem + ".jpg")), img, [cv2.IMWRITE_JPEG_QUALITY, 95])
    tong, stt = [], []
    for i, ((cap, an), rs) in enumerate(sorted(vet.items()), 1):
        muc = rs[0]["muc"]; tenv = f"C{cap}_{an}_{muc}"
        can, dd = tam_vet(tenv, rs, khac); can.save(tv / f"{tenv}.png")
        img = ve(cv2.imread(str(HY / dd["src"])), dd, khac[dd["src"]])
        tong.append((i, cat_vung(img, dd["box"], 300, 300))); stt.append(f"{i}\t{tenv}\t{len(rs)} khung\t{Path(dd['src']).name}")
    cot = 6; hang = (len(tong) + cot - 1) // cot
    T = Image.new("RGB", (cot * 310, hang * 335 + 10), "white"); d2 = ImageDraw.Draw(T)
    for k, (i, c) in enumerate(tong):
        x, y = (k % cot) * 310 + 5, (k // cot) * 335 + 5
        T.paste(Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)), (x, y + 30))
        d2.text((x, y), f"{i}. {stt[k].split(chr(9))[1]}", fill="red", font=FONT)
    T.save(tv / f"_TONG_{len(tong)}_VET_DANH_SO.png")
    (tv / "_so_thu_tu.txt").write_text("\n".join(stt) + "\n", encoding="utf-8")
    mb = sum((goc / p).stat().st_size for p in chep) / 1e6
    print(f"{lop}: {len(vet)} vết · {len(dong)} box · {len(chep)} ảnh chép ({mb:.0f} MB) · có mask {sum(r[-1] for r in dong)} → {goc} · {tv}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
