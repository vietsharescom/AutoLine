"""ALN-REF-018 — khảo sát các bộ dữ liệu cáp NGOÀI Hydro / LineVue (DS-004…009): lớp nhãn · số box · cỡ ảnh / box · licence ·
ảnh mẫu có box mỗi lớp. CHỈ ĐỌC — không đổi dữ liệu, không train, 0 USD.

    python docs/records/references/ALN-REF-018/khao_sat_data_ngoai.py
→ ALN-REF-018/khao_sat_data_ngoai.json + hinh/ngoai_<bo>_<lop>.png
"""
import json
import random
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"
OUT = Path(__file__).resolve().parent
HINH = OUT / "hinh"
BO = {"DS-004": "ds005_transmission_line", "DS-005": "ds006_high_voltage_lines", "DS-007": "wire_rope", "DS-008": "araz",
      "DS-009": "kinectrics_general_sector2"}
SO_MAU, CAO, SEED = 4, 220, 20261109


def _pct(v):
    v = np.asarray(v, float)
    return {"n": int(len(v)), "p10": round(float(np.percentile(v, 10)), 1), "trung_vi": round(float(np.median(v)), 1),
            "p90": round(float(np.percentile(v, 90)), 1)} if len(v) else {"n": 0}


def _licence(d):
    out = []
    for f in d.rglob("README.dataset.txt"):
        t = f.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"License:\s*(.+)", t)
        out.append(m.group(1).strip() if m else "?")
    return sorted(set(out)) or ["không ghi"]


def doc_coco(d):
    """→ list (anh_path, W, H, lop, [x, y, w, h], tap_con)."""
    rows = []
    for f in d.rglob("_annotations.coco.json"):
        j = json.loads(f.read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in j["categories"]}
        im = {i["id"]: i for i in j["images"]}
        co_box = set()
        for a in j["annotations"]:
            i = im[a["image_id"]]
            co_box.add(a["image_id"])
            rows.append((f.parent / i["file_name"], i["width"], i["height"], cat[a["category_id"]], a["bbox"], str(f.parent.relative_to(d))))
        for iid, i in im.items():
            if iid not in co_box:
                rows.append((f.parent / i["file_name"], i["width"], i["height"], None, None, str(f.parent.relative_to(d))))
    return rows


def doc_yolo(d):
    y = next(d.rglob("data.yaml"), None)
    names = yaml.safe_load(y.read_text(encoding="utf-8"))["names"] if y else {}
    if isinstance(names, list):
        names = dict(enumerate(names))
    rows = []
    for lab in d.rglob("labels/*.txt"):
        img = next((lab.parent.parent / "images").glob(lab.stem + ".*"), None)
        if img is None:
            continue
        W, H = Image.open(img).size
        ls = [x.split() for x in lab.read_text(encoding="utf-8").splitlines() if x.strip()]
        if not ls:
            rows.append((img, W, H, None, None, "train"))
        for p in ls:
            c, cx, cy, w, h = int(p[0]), *map(float, p[1:5])
            rows.append((img, W, H, names.get(c, str(c)), [(cx - w / 2) * W, (cy - h / 2) * H, w * W, h * H], "train"))
    return rows


def mau(bo, lop, rows, font):
    rd = random.Random(SEED)
    rs = [r for r in rows if r[3] == lop]
    rd.shuffle(rs)
    o, da = [], set()
    for p, W, H, _, (x, y, w, h), _ in rs:
        if str(p) in da:
            continue
        da.add(str(p))
        im = Image.open(p).convert("RGB")
        pad = max(40, 0.5 * max(w, h))
        x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
        c = im.crop((int(x0), int(y0), int(x1), int(y1)))
        ImageDraw.Draw(c).rectangle([x - x0, y - y0, x - x0 + w, y - y0 + h], outline=(255, 215, 0), width=3)
        k = CAO / max(1, c.height)
        c = c.resize((max(1, int(c.width * k)), CAO))
        t = Image.new("RGB", (max(c.width, 150), CAO + 22), "white")
        t.paste(c, (0, 22))
        ImageDraw.Draw(t).text((3, 3), f"{int(w)}x{int(h)} px / anh {W}x{H}", fill="black", font=font)
        o.append(t)
        if len(o) == SO_MAU:
            break
    if not o:
        return None
    tam = Image.new("RGB", (sum(i.width for i in o) + 8 * (len(o) - 1), CAO + 22), "white")
    xx = 0
    for i in o:
        tam.paste(i, (xx, 0))
        xx += i.width + 8
    ten = f"ngoai_{bo}_{re.sub(r'[^A-Za-z0-9]+', '_', lop)}.png"
    tam.save(HINH / ten)
    return ten


def main():
    HINH.mkdir(parents=True, exist_ok=True)
    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = ImageFont.load_default()
    ket = {}
    for ma, ten in BO.items():
        d = RAW / ten
        rows = doc_yolo(d) if ma == "DS-008" else doc_coco(d)
        anh = {}
        for p, W, H, *_ in rows:
            anh[str(p)] = (W, H)
        theo = defaultdict(list)
        for p, W, H, lop, b, _ in rows:
            if lop is not None:
                theo[lop].append((b, W, H))
        so_box_anh = defaultdict(int)
        for p, _, _, lop, _, _ in rows:
            if lop is not None:
                so_box_anh[str(p)] += 1
        ket[ma] = {"thu_muc": ten, "licence": _licence(d), "so_anh": len(anh), "anh_khong_box": len(anh) - len(so_box_anh),
                   "co_anh_px": {"rong": _pct([w for w, h in anh.values()]), "cao": _pct([h for w, h in anh.values()])},
                   "box_moi_anh": _pct(list(so_box_anh.values())),
                   "lop": {l: {"so_box": len(v), "canh_ngan_px": _pct([min(b[2], b[3]) for b, _, _ in v]),
                               "canh_dai_px": _pct([max(b[2], b[3]) for b, _, _ in v]),
                               "ti_le_dien_tich_anh": _pct([100 * b[2] * b[3] / (W * H) for b, W, H in v]),
                               "anh_mau": mau(ma, l, rows, font)} for l, v in sorted(theo.items(), key=lambda x: -len(x[1]))}}
        print(ma, ten, ket[ma]["so_anh"], "anh ·", {l: v["so_box"] for l, v in ket[ma]["lop"].items()}, ket[ma]["licence"], flush=True)
    (OUT / "khao_sat_data_ngoai.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
