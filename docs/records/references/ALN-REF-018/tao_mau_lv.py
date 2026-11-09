"""ALN-REF-018 — cắt ảnh mẫu LineVue CÓ BOX cho từng lớp từ nhãn HỌC (pilot T11 trừ P17 / P19 + lô L01, nhãn khoá QĐ 138).
Không dùng E3 / Q4 / E2 / _09 / _14 (thước / niêm phong). Không đổi nhãn. Chạy lại ra cùng kết quả (seed cố định).

    python docs/records/references/ALN-REF-018/tao_mau_lv.py
"""
import json
import random
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent / "hinh"
KHO = ROOT / "data" / "raw" / "linevue"
NGUON = [("pilot", ROOT / "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json", ROOT / "runs/ALN-044/pilot/danh_sach.json"),
         ("L01", ROOT / "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json", ROOT / "runs/STAGE1/lo_L01/danh_sach.json")]
LOAI = {"P17", "P19"}            # cùng cụm gold E3 (QĐ 114)
SO_MAU, CAO, SEED = 4, 300, 20261109


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    theo_lop, dem = defaultdict(list), defaultdict(lambda: defaultdict(int))
    for ten, f_nhan, f_ds in NGUON:
        path = {a["ma"]: a["path"] for a in _r(f_ds)["anh"]}
        for ma, v in _r(f_nhan)["anh"].items():
            if ma in LOAI:
                continue
            for b in v["box"]:
                theo_lop[b["lop"]].append((ten, ma, path[ma], b["bbox"], b.get("muc", "")))
                dem[b["lop"]][ten] += 1
    rd = random.Random(SEED)
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    ket = {}
    for lop, ds in sorted(theo_lop.items()):
        rd.shuffle(ds)
        chon, da = [], set()
        for x in ds:                                     # mỗi ảnh tối đa 1 mẫu → đa dạng
            if x[1] not in da:
                chon.append(x)
                da.add(x[1])
            if len(chon) == SO_MAU:
                break
        o = []
        for ten, ma, p, (x, y, w, h), muc in chon:
            im = Image.open(KHO / p).convert("RGB")
            pad = max(60, 0.6 * max(w, h))
            x0, y0 = max(0, x - pad), max(0, y - pad)
            x1, y1 = min(im.width, x + w + pad), min(im.height, y + h + pad)
            c = im.crop((int(x0), int(y0), int(x1), int(y1)))
            dr = ImageDraw.Draw(c)
            dr.rectangle([x - x0, y - y0, x - x0 + w, y - y0 + h], outline=(255, 215, 0), width=3)
            k = CAO / c.height
            c = c.resize((max(1, int(c.width * k)), CAO))
            nhan = Image.new("RGB", (max(c.width, 170), CAO + 24), "white")
            nhan.paste(c, (0, 24))
            ImageDraw.Draw(nhan).text((4, 3), f"{ma} · {int(w)}×{int(h)} px · {muc}", fill="black", font=font)
            o.append(nhan)
        W = sum(i.width for i in o) + 10 * (len(o) - 1)
        tam = Image.new("RGB", (W, CAO + 24), "white")
        xx = 0
        for i in o:
            tam.paste(i, (xx, 0))
            xx += i.width + 10
        f = OUT / f"lv_{lop.replace(' ', '_')}.png"
        tam.save(f)
        ket[lop] = {"so_box_hoc": dict(dem[lop]), "tong": sum(dem[lop].values()), "mau": [f"{t}:{m}" for t, m, *_ in chon], "tep": f.name}
    (OUT / "lv_mau.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: {"tong": v["tong"], "so_box_hoc": v["so_box_hoc"]} for k, v in ket.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
