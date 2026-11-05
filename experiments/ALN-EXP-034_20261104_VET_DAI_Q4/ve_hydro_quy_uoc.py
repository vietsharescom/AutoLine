"""ALN-173 (bổ sung EXP-034): quy ước vẽ box của chuyên gia Hydro vs Andy — số đo + lưới ảnh Hydro thật. Chỉ đọc nhãn Hydro
(data/raw/cableinspect_ad, QĐ 89) + bộ Andy được phép (pilot T11 · E2 · Q4 · L01). KHÔNG đọc gold E3. Không chấm, không train.
    python experiments/ALN-EXP-034_20261104_VET_DAI_Q4/ve_hydro_quy_uoc.py
"""
import json
import math
import random
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HY = ROOT / "data" / "raw" / "cableinspect_ad"


def goc(r):
    r = abs(r) % 180
    return min(r, 180 - r)


def poly(x, y, w, h, rot):
    cx, cy = x + w / 2, y + h / 2
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + dx * c - dy * s, cy + dx * s + dy * c) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]


def aabb(p):
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    return min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)


def iomin(a, b):
    iw = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    ih = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return 0.0 if iw <= 0 or ih <= 0 else iw * ih / max(1e-9, min(a[2] * a[3], b[2] * b[3]))


# ---------------- Hydro
img, khung = {}, defaultdict(list)
for cap in (1, 2, 3):
    d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
    cat = {c["id"]: c["name"] for c in d["categories"]}
    for i in d["images"]:
        img[(cap, i["id"])] = i["file_name"]
    for a in d["annotations"]:
        x, y, w, h = a["bbox"]
        r = float(a["attributes"].get("rotation") or 0)
        p = poly(x, y, w, h, r)
        khung[(cap, a["image_id"])].append({"lop": cat[a["category_id"]], "w": w, "h": h, "goc": goc(r), "poly": p, "aabb": aabb(p),
                                            "vet": a["attributes"].get("anomaly_id")})
so = {"hydro": {}}
bx = [b for v in khung.values() for b in v]
for lop in sorted({b["lop"] for b in bx}):
    L = [b for b in bx if b["lop"] == lop]
    vk = Counter((k, b["vet"]) for k, v in khung.items() for b in v if b["lop"] == lop)
    so["hydro"][lop] = {"box": len(L), "xoay_gt_5do": sum(b["goc"] > 5 for b in L) / len(L),
                        "ti_le_canh_trung_vi": st.median(max(b["w"], b["h"]) / max(1e-6, min(b["w"], b["h"])) for b in L),
                        "nhieu_box_1_vet_1_khung": sum(n > 1 for n in vk.values()) / len(vk)}
mau = defaultdict(list)
for k, v in khung.items():
    by = defaultdict(list)
    for b in v:
        by[b["vet"]].append(b)
    for vet, L in by.items():
        if L[0]["lop"] == "long scratch" and len(L) == 1:
            mau["A. long scratch — 1 box / vết" + (" (xoay > 5°)" if L[0]["goc"] > 5 else "")].append((k, [L[0]]))
        if len(L) >= 2 and not any(iomin(a["aabb"], b["aabb"]) >= 0.8 for a in L for b in L if a is not b):
            mau[f"B. {L[0]['lop']} — {len(L)} box rời cho 1 vết"].append((k, L))
        if len(L) >= 2 and any(iomin(a["aabb"], b["aabb"]) >= 0.8 for a in L for b in L if a is not b):
            mau["C. box lồng box (cùng vết)"].append((k, L))
rd = random.Random(20261105)
chon = []
for nhom in ("A. long scratch — 1 box / vết", "A. long scratch — 1 box / vết (xoay > 5°)"):
    chon += [(nhom, *x) for x in rd.sample(mau[nhom], 2)]
for nhom in sorted(k for k in mau if k.startswith("B.") and ("broken" in k or "welded" in k or "long" in k))[:2]:
    chon += [(nhom, *rd.choice(mau[nhom]))]
chon += [("C. box lồng box (cùng vết)", *x) for x in rd.sample(mau["C. box lồng box (cùng vết)"], 2)]
try:
    fo = ImageFont.truetype("arial.ttf", 17)
except OSError:
    fo = ImageFont.load_default()
o = 330
out = Image.new("RGB", (o * len(chon), o + 70), "white")
dr0 = ImageDraw.Draw(out)
for j, (nhom, k, L) in enumerate(chon):
    im = Image.open(HY / img[k]).convert("RGB")
    dr = ImageDraw.Draw(im)
    for b in L:
        dr.polygon(b["poly"], outline=(0, 170, 0), width=3)
    xs = [q[0] for b in L for q in b["poly"]]
    ys = [q[1] for b in L for q in b["poly"]]
    pad = max(40, 0.3 * max(max(xs) - min(xs), max(ys) - min(ys)))
    c = im.crop((max(0, int(min(xs) - pad)), max(0, int(min(ys) - pad)), min(im.width, int(max(xs) + pad)), min(im.height, int(max(ys) + pad))))
    s = min((o - 10) / c.width, (o - 10) / c.height)
    c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
    out.paste(c, (j * o + 5, 5))
    dr0.text((j * o + 5, o + 4), nhom.split(" — ")[0] + " " + (nhom.split(" — ")[1] if " — " in nhom else ""), fill="black", font=fo)
    dr0.text((j * o + 5, o + 28), f"{Path(img[k]).stem} · vết {L[0]['vet']}", fill="#555", font=fo)
(HERE / "figs").mkdir(exist_ok=True)
out.save(HERE / "figs" / "f3_hydro_quy_uoc.jpg", quality=88)
(HERE / "hydro_quy_uoc.json").write_text(json.dumps(so, ensure_ascii=False, indent=1), encoding="utf-8")
for lop, v in so["hydro"].items():
    print(f"{lop:15s} box {v['box']:5d} · xoay > 5° {v['xoay_gt_5do']:.0%} · tỉ lệ cạnh {v['ti_le_canh_trung_vi']:.1f} · "
          f"(khung, vết) > 1 box {v['nhieu_box_1_vet_1_khung']:.0%}")
print("nhóm mẫu:", {k: len(v) for k, v in mau.items()})
