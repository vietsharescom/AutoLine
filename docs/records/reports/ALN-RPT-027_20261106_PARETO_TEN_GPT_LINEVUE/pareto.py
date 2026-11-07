#!/usr/bin/env python3
"""ALN-RPT-027 — Pareto tên GPT zero-shot tự đặt trên LineVue × nhóm kích thước × đối chiếu 7 lớp Hydro (chỉ đọc log, 0 USD).
Dùng lại bộ gom box của ALN-RPT-026 (`khao_sat.gom`) — 438 box có tên.

  python docs/records/reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE/pareto.py
Ra: ket_qua.json · figs/p1_pareto.png · figs/p2_ten_x_be_rong.png · figs/p3_lop_hydro.png · figs/p4_dai_dien_80.png"""
import collections
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R26 = HERE.parent / "ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE"
sp = importlib.util.spec_from_file_location("ks", R26 / "khao_sat.py")
KS = importlib.util.module_from_spec(sp)
sp.loader.exec_module(KS)

BE_RONG = (("< 20 px", 0, 20), ("20–40 px", 20, 40), ("> 40 px", 40, 1e9))         # Andy phiên 25 đề xuất
CHIEU_DAI = (("< 60 px", 0, 60), ("60–200 px", 60, 200), ("> 200 px", 200, 1e9))
TU_DO = ("LVL-EXP-037", "LVL-EXP-038", "LVL-EXP-053 N1-P0")

# Đối chiếu tên GPT → lớp Hydro THEO NHẬN XÉT ANDY v1.2 (phiên 25, nguyên văn): "Scratch / Abrasion chính là long scratch hydro" ·
# "Gouge / Gouging thì nặng hơn nhưng nó cũng là dạng scratch" · "Crushed thì biến dạng cục bộ dập bẹp". Kiểm trên Hydro: Phụ lục B (kiem_hydro.py).
# Claude thêm cùng nghĩa: scrape / scraping (GPT dùng cho long scratch Hydro 57 %) · scoring · nick (khía nhỏ) → long scratch. Còn lại Claude đối chiếu theo REF-015 (V3).
# v1.1 (thay thế): scratch → long scratch · gouge + abrasion + scraping → crushed.
import re as _re
LUAT = ((r"scratch|abras|goug", "long scratch", "Andy"), (r"scrap|scor|nick", "long scratch", "Claude thêm"),
        (r"dent|crush", "crushed", "Andy"),
        (r"broken|crack", "broken strand", "Claude"), (r"strand damage", "broken strand ?", "Claude"), (r"separat", "spaced strand", "Claude"),
        (r"foreign", "deposit", "Claude"), (r"stain|dirt", "deposit ?", "Claude"), (r"corros|oxid", "ngoài 7 lớp (deposit ?)", "Claude"),
        (r"tape", "ngoài 7 lớp (vật lạ)", "Claude"), (r"pitting|peeling", "ngoài 7 lớp", "Claude"), (r".", "không rõ", "Claude"))
KHOP_TEN = {"long scratch", "crushed strand", "broken strand"}


def hydro(t):
    lop, nguon = next((l, n) for rx, l, n in LUAT if _re.search(rx, t))
    return lop, ("khớp tên" if t in KHOP_TEN else "theo Andy" if nguon == "Andy" else "Claude đối chiếu"), nguon

def _bin(v, bins):
    return next(t for t, lo, hi in bins if lo <= v < hi)


def main():
    box, _ = KS.gom()
    bs = [b for b in box if b["ten"]]
    for b in bs:
        b["chuan"] = KS._chuan(b["ten"])
        b["rong_nhom"], b["dai_nhom"] = _bin(b["rong"], BE_RONG), _bin(b["dai"], CHIEU_DAI)
        b["tu_do"] = b["nguon"] in TU_DO
        b["hydro"], b["khop"], _ = hydro(b["chuan"])
    n = len(bs)
    dem = collections.Counter(b["chuan"] for b in bs).most_common()
    bang, cong = [], 0
    for t, c in dem:
        cong += c
        x = [b for b in bs if b["chuan"] == t]
        bang.append({"ten": t, "so": c, "pt": round(100 * c / n, 1), "cong_don": round(100 * cong / n, 1),
                     "rong": {k: sum(b["rong_nhom"] == k for b in x) for k, _, _ in BE_RONG},
                     "dai": {k: sum(b["dai_nhom"] == k for b in x) for k, _, _ in CHIEU_DAI},
                     "rong_tv": round(float(np.median([b["rong"] for b in x]))), "dai_tv": round(float(np.median([b["dai"] for b in x]))),
                     "tu_do": sum(b["tu_do"] for b in x), "good": sum(b["thu_muc"] == "good" for b in x),
                     "hydro": hydro(t)[0], "khop": hydro(t)[1], "luat": hydro(t)[2]})
    top80 = []
    for r in bang:
        top80.append(r["ten"])
        if r["cong_don"] >= 80:
            break
    tong_rong = {k: sum(b["rong_nhom"] == k for b in bs) for k, _, _ in BE_RONG}
    tong_dai = {k: sum(b["dai_nhom"] == k for b in bs) for k, _, _ in CHIEU_DAI}
    luoi = {f"{a} | {d}": sum(1 for b in bs if b["rong_nhom"] == a and b["dai_nhom"] == d) for a, _, _ in BE_RONG for d, _, _ in CHIEU_DAI}
    lop = {}
    for b in bs:
        lop.setdefault(b["hydro"], []).append(b)
    theo_lop = sorted(({"lop": k, "so": len(v), "pt": round(100 * len(v) / n, 1), "rong": {r: sum(b["rong_nhom"] == r for b in v) for r, _, _ in BE_RONG},
                        "ten": collections.Counter(b["chuan"] for b in v).most_common()} for k, v in lop.items()), key=lambda x: -x["so"])
    khop = {}
    for k in ("khớp tên", "theo Andy", "Claude đối chiếu"):
        x = [b for b in bs if b["khop"] == k]
        khop[k] = {"so": len(x), "pt": round(100 * len(x) / n, 1), "tu_do": sum(b["tu_do"] for b in x), "goi_y": sum(not b["tu_do"] for b in x)}
    kq = {"n_box": n, "n_ten": len(dem), "n_tu_do": sum(b["tu_do"] for b in bs), "bang": bang, "top80": top80, "tong_rong": tong_rong,
          "tong_dai": tong_dai, "luoi_rong_dai": luoi, "theo_lop_hydro": theo_lop, "khop_hydro": khop,
          "lop_hydro_khong_co": [c for c in ("bent strand", "welded strand") if not any(c in b["hydro"] for b in bs)]}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(bs, kq)
    print(json.dumps({k: kq[k] for k in ("n_box", "n_ten", "n_tu_do", "top80", "tong_rong", "tong_dai", "luoi_rong_dai", "khop_hydro", "lop_hydro_khong_co")},
                     ensure_ascii=False, indent=1))
    for r in bang:
        print(r)
    for x in theo_lop:
        print(x)


def ve(bs, kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figs = HERE / "figs"
    figs.mkdir(exist_ok=True)
    for f in figs.glob("p[1-4]_*.png"):                  # p5 của kiem_hydro.py giữ nguyên
        f.unlink()
    bang = kq["bang"]
    # p1 Pareto
    fig, ax = plt.subplots(figsize=(13, 5))
    x = np.arange(len(bang))
    mau = ["#d95f02" if r["ten"] in kq["top80"] else "#bbbbbb" for r in bang]
    ax.bar(x, [r["so"] for r in bang], color=mau)
    ax.set_xticks(x, [r["ten"] for r in bang], rotation=70, ha="right", fontsize=8)
    ax.set_ylabel("số box")
    ax2 = ax.twinx()
    ax2.plot(x, [r["cong_don"] for r in bang], "k.-", lw=1)
    ax2.axhline(80, color="red", ls="--", lw=1)
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("% cộng dồn")
    ax.set_title(f"Pareto {kq['n_ten']} tên GPT tự đặt trên LineVue ({kq['n_box']} box) — cam = {len(kq['top80'])} tên đủ 80 %", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "p1_pareto.png", dpi=130)
    plt.close(fig)
    # p2 tên × bề rộng (tên ≥ 3 box)
    rows = [r for r in bang if r["so"] >= 3]
    m = np.array([[r["rong"][k] / r["so"] for k, _, _ in BE_RONG] for r in rows])
    fig, ax = plt.subplots(figsize=(7, 0.32 * len(rows) + 1.5))
    ax.imshow(m, cmap="Oranges", vmin=0, vmax=1, aspect="auto")
    for i, r in enumerate(rows):
        for j, (k, _, _) in enumerate(BE_RONG):
            ax.text(j, i, f"{r['rong'][k]} ({m[i, j]:.0%})", ha="center", va="center", fontsize=8)
    ax.set_xticks(range(3), [f"rộng {k}" for k, _, _ in BE_RONG])
    ax.set_yticks(range(len(rows)), [f"{r['ten']} ({r['so']})" for r in rows], fontsize=8)
    ax.set_title("Tên GPT × bề rộng box (cạnh ngắn) — số box (% theo dòng)", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "p2_ten_x_be_rong.png", dpi=130)
    plt.close(fig)
    # p3 theo lớp Hydro đối chiếu × bề rộng
    tl = kq["theo_lop_hydro"]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    y = np.arange(len(tl))
    trai = np.zeros(len(tl))
    for k, c in zip([k for k, _, _ in BE_RONG], ("#fdd0a2", "#fd8d3c", "#a63603")):
        v = np.array([t["rong"][k] for t in tl])
        ax.barh(y, v, left=trai, color=c, label=f"rộng {k}")
        trai += v
    ax.set_yticks(y, [f"{t['lop']} ({t['so']}, {t['pt']} %)" for t in tl], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("số box")
    ax.legend(fontsize=8)
    ax.set_title("Tên GPT gom về lớp Hydro (nhận xét Andy v1.2) × bề rộng", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "p3_lop_hydro.png", dpi=130)
    plt.close(fig)
    dai_dien(bs, kq, figs)


def dai_dien(bs, kq, figs):
    """p4 — mỗi tên trong nhóm 80 % × 3 nhóm bề rộng: 4 box ngẫu nhiên (seed cố định)."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("arial.ttf", 12)
    fontb = ImageFont.truetype("arialbd.ttf", 13)
    rng = np.random.default_rng(20261106)
    o, k = 120, 4
    ten = kq["top80"]
    rong_cot = 150
    W_ = rong_cot + 3 * (k * o + 12)
    canvas = Image.new("RGB", (W_, 40 + len(ten) * (o + 22)), "white")
    dr = ImageDraw.Draw(canvas)
    for j, (bn, _, _) in enumerate(BE_RONG):
        dr.text((rong_cot + j * (k * o + 12) + 4, 12), f"bề rộng {bn}", fill=(0, 0, 0), font=fontb)
    for i, t in enumerate(ten):
        y0 = 40 + i * (o + 22)
        r = next(x for x in kq["bang"] if x["ten"] == t)
        dr.text((4, y0 + 30), t, fill=(0, 0, 0), font=fontb)
        dr.text((4, y0 + 50), f"{r['so']} box · {r['pt']} %", fill=(80, 80, 80), font=font)
        dr.text((4, y0 + 68), f"→ {r['hydro']}", fill=(150, 60, 0), font=font)
        for j, (bn, _, _) in enumerate(BE_RONG):
            x = [b for b in bs if b["chuan"] == t and b["rong_nhom"] == bn]
            pick = [x[q] for q in rng.choice(len(x), min(k, len(x)), replace=False)] if x else []
            for q, b in enumerate(pick):
                im = Image.open(KS.KHO / b["anh"]).convert("RGB")
                cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
                s = max(b["w"], b["h"]) * 1.35 + 30
                x0, y1 = max(0, cx - s / 2), max(0, cy - s / 2)
                cr = im.crop((int(x0), int(y1), int(min(KS.W, x0 + s)), int(min(KS.H, y1 + s))))
                ImageDraw.Draw(cr).rectangle([b["x"] - x0, b["y"] - y1, b["x"] - x0 + b["w"], b["y"] - y1 + b["h"]], outline=(255, 140, 0),
                                             width=max(2, int(s / 100)))
                X = rong_cot + j * (k * o + 12) + q * o
                canvas.paste(cr.resize((o - 4, o - 4)), (X, y0))
                dr.text((X + 2, y0 + o - 2), f"{round(b['rong'])}×{round(b['dai'])}", fill=(60, 60, 60), font=font)
            if not pick:
                dr.text((rong_cot + j * (k * o + 12) + 10, y0 + 50), "— không có box —", fill=(160, 160, 160), font=font)
    canvas.save(figs / "p4_dai_dien_80.png")


if __name__ == "__main__":
    main()
