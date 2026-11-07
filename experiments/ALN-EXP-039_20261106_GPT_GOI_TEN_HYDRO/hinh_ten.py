#!/usr/bin/env python3
"""ALN-EXP-039 — hình mọi box GPT có tên trên Hydro, CÙNG KIỂU RPT-026 Phụ lục A (figs/ten/<nhóm>_<trang>.png, có ID)
+ trang so sánh hình dáng LineVue ↔ Hydro theo nhóm tên (figs/so_sanh/<nhóm>.png). 0 USD — chỉ đọc box đã lưu.

  python experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py
Ra: figs/ten/H_A*_NN.png · figs/so_sanh/A*.png · hinh_ten.json"""
import collections
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-039"


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


TG = _mod("ten_gpt", ROOT / "docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/ten_gpt.py")
KS = TG.KS
NHOM = [n for n, _ in TG.NHOM]
CAM, XANH = (255, 140, 0), (0, 90, 255)


def nap_hy():
    TH = _mod("ten_hy", HERE / "ten_hy.py")
    D, _, _ = TH.khung_e1()
    box = json.loads((RUNS / "box.json").read_text(encoding="utf-8"))
    box.sort(key=lambda b: (NHOM.index(b["nhom"]), b["ten"], b["rong"]))
    dem = collections.Counter()
    for b in box:
        dem[b["nhom"]] += 1
        b["id"] = f"H{TG.MA[b['nhom']]}-{dem[b['nhom']]:03d}"
        b["x"], b["y"], b["w"], b["h"] = b["bbox"]
        b["tep"] = str(D["raw"] / D["khung"][b["khung"]]["tep"])
    return box


def nap_lv():
    box, _ = KS.gom()
    co = [b for b in box if b["ten"]]
    for b in co:
        b["chuan"] = KS._chuan(b["ten"])
        b["nhom"] = TG.nhom_ten(b["chuan"])
        b["tep"] = str(KS.KHO / b["anh"])
    co.sort(key=lambda b: (NHOM.index(b["nhom"]), b["chuan"], b["rong"]))
    dem = collections.Counter()
    for b in co:
        dem[b["nhom"]] += 1
        b["id"] = f"{TG.MA[b['nhom']]}-{dem[b['nhom']]:03d}"        # trùng ID RPT-026 Phụ lục A (cùng luật sắp)
    return co


class Anh:
    def __init__(self):
        self.c = {}

    def cat(self, b, o, mau):
        from PIL import Image, ImageDraw
        if b["tep"] not in self.c:
            if len(self.c) > 30:
                self.c.clear()
            self.c[b["tep"]] = Image.open(b["tep"]).convert("RGB")
        im = self.c[b["tep"]]
        W, H = im.size
        cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
        s = max(b["w"], b["h"]) * 1.35 + 30
        x0, y0 = max(0, cx - s / 2), max(0, cy - s / 2)
        cr = im.crop((int(x0), int(y0), int(min(W, x0 + s)), int(min(H, y0 + s)))).copy()
        ImageDraw.Draw(cr).rectangle([b["x"] - x0, b["y"] - y0, b["x"] - x0 + b["w"], b["y"] - y0 + b["h"]], outline=mau,
                                     width=max(2, int(s / 110)))
        return cr.resize((o - 6, o - 6))


def ve_trang(box, n_cot=8, n_hang=6):
    """Như RPT-026 ten_gpt.ve(): mỗi nhóm nhiều trang 8 × 6; dòng chữ 2 = cỡ · hình · lớp chuyên gia trúng."""
    from PIL import Image, ImageDraw, ImageFont
    font, fontb = ImageFont.truetype("arial.ttf", 12), ImageFont.truetype("arialbd.ttf", 14)
    d = HERE / "figs" / "ten"
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("H_*.png"):
        f.unlink()
    o, cao = 170, 170 + 46
    A = Anh()
    trang = {}
    for n in NHOM:
        bs = [b for b in box if b["nhom"] == n]
        per = n_cot * n_hang
        trang[n] = []
        for p in range(0, len(bs), per):
            chunk = bs[p:p + per]
            so = p // per + 1
            tep = f"H_{TG.MA[n]}_{so:02d}.png"
            trang[n].append(tep)
            can = Image.new("RGB", (n_cot * o, 34 + ((len(chunk) - 1) // n_cot + 1) * cao), "white")
            dr = ImageDraw.Draw(can)
            dr.text((6, 8), f"HYDRO · {n} — trang {so} / {(len(bs) - 1) // per + 1} · {len(bs)} box · khung xanh = box GPT · dòng chữ xanh = lớp chuyên gia tại box",
                    fill=(0, 0, 0), font=fontb)
            for j, b in enumerate(chunk):
                X, Y = (j % n_cot) * o, 34 + (j // n_cot) * cao
                can.paste(A.cat(b, o, XANH), (X + 3, Y))
                tr = "không trúng" if b["trung"].startswith("không") else b["trung"]
                dr.text((X + 4, Y + o - 4), f"{b['id']}  {b['ten'][:19]}", fill=(0, 0, 0), font=font)
                dr.text((X + 4, Y + o + 10), f"{round(b['rong'])}×{round(b['dai'])} px · {b['hinh']}", fill=(90, 90, 90), font=font)
                dr.text((X + 4, Y + o + 24), f"chuyên gia: {tr}", fill=(0, 70, 170), font=font)
            can.save(d / tep)
    return trang


def _mau(bs, k):
    """k box đại diện: rải đều theo bề rộng (phân vị) — thấy cả vết nhỏ lẫn to."""
    if len(bs) <= k:
        return bs
    s = sorted(bs, key=lambda b: b["rong"])
    return [s[int(round(i))] for i in np.linspace(0, len(s) - 1, k)]


def ve_so_sanh(lv, hy, k=8):
    """Mỗi nhóm 1 trang: hàng trên LineVue (cam), hàng dưới Hydro (xanh), k box rải theo bề rộng + số thống kê."""
    from PIL import Image, ImageDraw, ImageFont
    font, fontb = ImageFont.truetype("arial.ttf", 12), ImageFont.truetype("arialbd.ttf", 15)
    d = HERE / "figs" / "so_sanh"
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*.png"):
        f.unlink()
    o, cao = 170, 170 + 34
    A = Anh()
    out = {}

    def tk(bs):
        if not bs:
            return "0 box"
        r, dd = [b["rong"] for b in bs], [b["dai"] for b in bs]
        h = collections.Counter(b["hinh"] for b in bs).most_common(1)[0]
        return f"{len(bs)} box · rộng TV {np.median(r):.0f} px · dài TV {np.median(dd):.0f} px · hình nhiều nhất: {h[0]} {100 * h[1] / len(bs):.0f} %"
    for n in NHOM:
        a, b = [x for x in lv if x["nhom"] == n], [x for x in hy if x["nhom"] == n]
        if not a and not b:
            continue
        out[n] = {"lv": tk(a), "hy": tk(b)}
        can = Image.new("RGB", (k * o, 40 + 2 * (24 + cao)), "white")
        dr = ImageDraw.Draw(can)
        dr.text((6, 10), f"{n} — GPT zero-shot: LineVue (trên, khung cam) ↔ Hydro (dưới, khung xanh) · {k} box rải đều theo bề rộng (nhỏ → to)",
                fill=(0, 0, 0), font=fontb)
        for hang, (nhan, bs, mau) in enumerate((("LINEVUE", a, CAM), ("HYDRO", b, XANH))):
            y0 = 40 + hang * (24 + cao)
            dr.text((6, y0 + 2), f"{nhan}: {tk(bs)}", fill=mau if nhan == "HYDRO" else (200, 100, 0), font=fontb)
            if not bs:
                dr.text((10, y0 + 80), "(GPT không dùng tên nhóm này trên bộ này)", fill=(120, 120, 120), font=fontb)
            for j, x in enumerate(_mau(bs, k)):
                X, Y = j * o, y0 + 24
                can.paste(A.cat(x, o, mau), (X + 3, Y))
                ten = x.get("chuan", x.get("ten"))
                dr.text((X + 4, Y + o - 4), f"{x['id']} {ten[:18]}", fill=(0, 0, 0), font=font)
                dr.text((X + 4, Y + o + 10), f"{round(x['rong'])}×{round(x['dai'])} px · {x['hinh']}", fill=(90, 90, 90), font=font)
        can.save(d / f"{TG.MA[n]}.png")
    return out


def main():
    hy, lv = nap_hy(), nap_lv()
    trang = ve_trang(hy)
    ss = ve_so_sanh(lv, hy)
    kq = {"hy_box": len(hy), "lv_box": len(lv), "trang_hydro": trang, "so_sanh": ss,
          "id": [{k: b[k] for k in ("id", "ten", "nhom", "khung", "bbox", "rong", "dai", "hinh", "trung")} for b in hy]}
    (HERE / "hinh_ten.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, v in ss.items():
        print(TG.MA[n], n, "| LV", v["lv"], "| HY", v["hy"])
    print("trang Hydro:", sum(len(v) for v in trang.values()))


if __name__ == "__main__":
    main()
