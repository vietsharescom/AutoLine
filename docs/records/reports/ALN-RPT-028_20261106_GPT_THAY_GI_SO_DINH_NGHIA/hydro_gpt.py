#!/usr/bin/env python3
"""ALN-RPT-028 Phụ lục H — mọi box GPT zero-shot (`gpt-6.1-sol`) đã vẽ trên ảnh HYDRO: thấy gì · cỡ · tên · trúng lớp chuyên gia nào
(cùng kiểu RPT-026 / 027 cho LineVue; chỉ đọc log, 0 USD).

Nguồn: ALN-EXP-019 E1 Hydro (prompt v2.2, dải cáp ×1 / ×2, 258 khung — chỉ box) · LVL-EXP-037 H20 (20 khung DEV20, cả ảnh):
A-box / A-point = prompt mở + tên tự đặt · J-box = hỏi từng lớp (7 lớp × 20 khung) · Jd-box = hỏi từng lớp + định nghĩa ·
ALN-EXP-017 M1 = gọi tên trên box chuyên gia (theo cỡ box). Đáp án: box + lớp chuyên gia Hydro (`x16.nap`).
"Trúng" = tâm box GPT (hoặc điểm GPT) nằm trong box chuyên gia nới max(5 px, 0,25 × cạnh ngắn) — luật ghép tâm E1.

  python docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA/hydro_gpt.py"""
import collections
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
import stage1_lo as SL  # noqa: E402
from autoline import tim_vung as tv  # noqa: E402

LVL = Path("D:/LineVue_Label/runs")
W, H = 1920, 1080
LOP = ("long scratch", "crushed", "broken strand", "deposit", "welded strand", "spaced strand", "bent strand")
BR = (("< 20 px", 0, 20), ("20–40 px", 20, 40), ("> 40 px", 40, 1e9))
HINH = ("dài mảnh", "ngắn nhỏ", "gọn / vừa", "to dày")
KHONG = "không trúng vết nào"


def _jl(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def hinh(r, d):
    if d / max(r, 1) >= 4 and r < 40:
        return "dài mảnh"
    if d < 60:
        return "ngắn nhỏ"
    if r >= 60:
        return "to dày"
    return "gọn / vừa"


def _bin(v):
    return next(t for t, lo, hi in BR if lo <= v < hi)


def _chuan(t):
    t = re.sub(r"\s+", " ", (t or "").strip().lower())
    if t.endswith(("ches", "shes", "xes")):
        return t[:-2]
    return t[:-1] if t.endswith("s") and not t.endswith(("ss", "us")) else t


def nap():
    S0 = SL._s0()
    E1 = S0.E1
    x16, D, khung, theo, cum, nhom = E1.nap_hy()
    return E1, D, theo


def trung(pt_or_box, ex):
    """→ lớp chuyên gia của box gần nhất chứa tâm / điểm (luật E1), không có → KHONG."""
    if len(pt_or_box) == 2:
        x, y = pt_or_box
        g = (x - 1, y - 1, 2, 2)
    else:
        g = pt_or_box
    cx, cy = g[0] + g[2] / 2, g[1] + g[3] / 2
    hit = [e for e in ex if tv.tam_trong(g, tuple(e["bbox"]), 5, 0.25)]
    if not hit:
        return KHONG
    return min(hit, key=lambda e: (e["bbox"][0] + e["bbox"][2] / 2 - cx) ** 2 + (e["bbox"][1] + e["bbox"][3] / 2 - cy) ** 2)["lop"]


def gom(E1, D, theo):
    box, luot = [], []

    def them(nguon, prompt, khung, items, hoi=None):
        ex = theo.get(khung, [])
        luot.append({"nguon": nguon, "prompt": prompt, "khung": khung, "sach": D["khung"][khung].get("sach", False) or not ex,
                     "n": len(items), "hoi": hoi, "lop_co": sorted({e["lop"] for e in ex})})
        for it in items:
            b = it.get("xywh")
            g = b if b else it["pt"]
            rec = {"nguon": nguon, "prompt": prompt, "khung": khung, "ten": it.get("ten"), "hoi": hoi, "trung": trung(g, ex),
                   "sach": not ex}
            if b:
                rec.update(x=b[0], y=b[1], w=b[2], h=b[3], rong=min(b[2], b[3]), dai=max(b[2], b[3]), hinh=hinh(min(b[2], b[3]), max(b[2], b[3])),
                           nhom_rong=_bin(min(b[2], b[3])))
            else:
                rec.update(pt=it["pt"])
            box.append(rec)
    rs = {}
    for r in _jl(ROOT / "runs/ALN-EXP-019/goi_hy.jsonl"):
        if r["key"] not in rs or not r.get("error"):
            rs[r["key"]] = r
    for r in rs.values():
        if r.get("error") or r["khung"] not in D["khung"]:
            continue
        items = [{"xywh": q} for bb in (r.get("parsed") or {}).get("boxes", [])
                 if (q := E1.quy_ve_goc(bb.get("bbox_2d"), r["crop_xyxy"], r["wh_gui"][0], r["wh_gui"][1], r["zoom"])) is not None]
        them("ALN-EXP-019 E1 Hydro", f"v2.2 ×{r['zoom']} (không hỏi tên)", r["khung"], items)
    for r in _jl(LVL / "LVL-EXP-037/gpt.jsonl"):
        if r["ds"] != "H20" or r["image_id"] not in D["khung"]:
            continue
        try:
            its = json.loads(r["raw"] or "[]")
        except json.JSONDecodeError:
            continue
        its = its if isinstance(its, list) else []
        items = []
        for it in its:
            if (b := it.get("bbox_2d")) and len(b) == 4:
                items.append({"xywh": (b[0] / 1000 * W, b[1] / 1000 * H, (b[2] - b[0]) / 1000 * W, (b[3] - b[1]) / 1000 * H), "ten": it.get("label")})
            elif (p := it.get("point_2d")) and len(p) == 2:
                items.append({"pt": (p[0] / 1000 * W, p[1] / 1000 * H), "ten": it.get("label")})
        ten_arm = {"A-box": "mở + tên tự đặt (box)", "A-point": "mở + tên tự đặt (điểm)", "J-box": "hỏi từng lớp (box)",
                   "J-point": "hỏi từng lớp (điểm)", "Jd-box": "hỏi từng lớp + định nghĩa (box)", "Jd-point": "hỏi từng lớp + định nghĩa (điểm)"}[r["arm"]]
        them("LVL-EXP-037 H20", ten_arm, r["image_id"], items, hoi=r.get("cls"))
    return box, luot


def ten_goi_tren_box_chuyen_gia(D):
    """ALN-EXP-017 M1: tỉ lệ gọi đúng lớp theo bề rộng box chuyên gia."""
    R = ROOT / "runs/ALN-EXP-017/chinh"
    dv = {u["id"]: u for u in _jl(R / "don_vi.jsonl")}
    c = collections.defaultdict(lambda: [0, 0])
    for x in _jl(R / "goi_ten.jsonl"):
        u = dv.get(x["don_vi"])
        if x["nhanh"] != "M1" or not u or not x.get("parsed"):
            continue
        k = (u["lop"], _bin(min(u["bbox"][2], u["bbox"][3])))
        c[k][1] += 1
        c[k][0] += x["parsed"].get("label") == u["lop"]
    return {f"{a} | {b}": {"dung": v[0], "n": v[1]} for (a, b), v in sorted(c.items())}


def main():
    E1, D, theo = nap()
    box, luot = gom(E1, D, theo)
    bx = [b for b in box if "rong" in b]
    kq = {}
    # 1. danh mục
    nh = collections.defaultdict(lambda: {"luot": 0, "khung": set(), "box": 0, "co_box": 0, "sach_luot": 0, "sach_co_box": 0})
    for l in luot:
        v = nh[(l["nguon"], l["prompt"])]
        v["luot"] += 1
        v["khung"].add(l["khung"])
        v["box"] += l["n"]
        v["co_box"] += l["n"] > 0
        v["sach_luot"] += l["sach"]
        v["sach_co_box"] += l["sach"] and l["n"] > 0
    kq["danh_muc"] = [{"nguon": n, "prompt": p, "luot": v["luot"], "khung": len(v["khung"]), "box": v["box"], "box_moi_luot": round(v["box"] / v["luot"], 2),
                       "luot_co_box": v["co_box"], "khung_sach_luot": v["sach_luot"], "khung_sach_co_box": v["sach_co_box"]} for (n, p), v in sorted(nh.items())]
    # 2. hình / cỡ (box, mọi lượt có box)
    def pb(bs):
        return {"n": len(bs), "rong_tv": round(float(np.median([b["rong"] for b in bs]))) if bs else None,
                "dai_tv": round(float(np.median([b["dai"] for b in bs]))) if bs else None,
                "hinh": {h: sum(b["hinh"] == h for b in bs) for h in HINH}, "rong": {t: sum(b["nhom_rong"] == t for b in bs) for t, _, _ in BR}}
    kq["hinh_tat_ca"] = pb(bx)
    kq["hinh_theo_prompt"] = {p: pb([b for b in bx if b["prompt"] == p]) for p in sorted({b["prompt"] for b in bx})}
    # 3. box mở (E1 + A-box) trúng lớp nào × bề rộng
    mo = [b for b in bx if b["hoi"] is None]
    kq["mo_trung_x_rong"] = {t: dict(collections.Counter(b["trung"] for b in mo if b["nhom_rong"] == t).most_common()) for t, _, _ in BR}
    kq["mo_trung_x_hinh"] = {h: dict(collections.Counter(b["trung"] for b in mo if b["hinh"] == h).most_common()) for h in HINH}
    kq["mo_trung"] = dict(collections.Counter(b["trung"] for b in mo).most_common())
    # 4. tên tự đặt (A-box + A-point)
    ten = [b for b in box if b["prompt"].startswith("mở + tên") and b["ten"]]
    for b in ten:
        b["chuan"] = _chuan(b["ten"])
    dem = collections.Counter(b["chuan"] for b in ten).most_common()
    cong, bang = 0, []
    for t, c in dem:
        cong += c
        x = [b for b in ten if b["chuan"] == t]
        bang.append({"ten": t, "so": c, "pt": round(100 * c / len(ten), 1), "cong_don": round(100 * cong / len(ten), 1),
                     "rong": {k: sum(b.get("nhom_rong") == k for b in x) for k, _, _ in BR}, "diem": sum("pt" in b for b in x),
                     "trung": dict(collections.Counter(b["trung"] for b in x).most_common())})
    kq["ten"] = {"n": len(ten), "n_ten": len(dem), "bang": bang}
    # 5. hỏi từng lớp (J-box / Jd-box)
    hoi = {}
    for arm in ("hỏi từng lớp (box)", "hỏi từng lớp + định nghĩa (box)"):
        hoi[arm] = {}
        for c in LOP:
            ls = [l for l in luot if l["prompt"] == arm and l["hoi"] == c]
            bs = [b for b in bx if b["prompt"] == arm and b["hoi"] == c]
            hoi[arm][c] = {"khung": len(ls), "khung_co_lop": sum(c in l["lop_co"] for l in ls),
                           "bao_co_khi_co_lop": sum(l["n"] > 0 for l in ls if c in l["lop_co"]),
                           "bao_co_khi_khong_co_lop": sum(l["n"] > 0 for l in ls if c not in l["lop_co"]),
                           "khung_khong_co_lop": sum(c not in l["lop_co"] for l in ls),
                           "box": len(bs), "box_trung_dung_lop": sum(b["trung"] == c for b in bs), "box_trung_lop_khac": sum(b["trung"] not in (c, KHONG) for b in bs),
                           "box_khong_trung": sum(b["trung"] == KHONG for b in bs)}
    kq["hoi_tung_lop"] = hoi
    # 6. gọi tên trên box chuyên gia theo cỡ (EXP-017 M1)
    kq["goi_ten_theo_co"] = ten_goi_tren_box_chuyen_gia(D)
    # cỡ thật của vết chuyên gia trong 226 khung E1 (để so)
    khung_e1 = {l["khung"] for l in luot if l["nguon"].startswith("ALN-EXP-019")}
    ex = [e for k in khung_e1 for e in theo.get(k, [])]
    kq["co_vet_chuyen_gia"] = {c: {t: sum(_bin(min(e["bbox"][2], e["bbox"][3])) == t for e in ex if e["lop"] == c) for t, _, _ in BR} for c in LOP}
    (HERE / "hydro_gpt.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(box, kq, D)
    print(json.dumps({k: kq[k] for k in ("danh_muc", "hinh_tat_ca", "mo_trung", "mo_trung_x_rong", "mo_trung_x_hinh", "ten", "co_vet_chuyen_gia", "goi_ten_theo_co")},
                     ensure_ascii=False, indent=1))
    for arm, v in hoi.items():
        print("==", arm)
        for c, x in v.items():
            print("  ", c, x)


def ve(box, kq, D):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageDraw, ImageFont
    figs = HERE / "figs"
    figs.mkdir(exist_ok=True)
    mau_lop = {"long scratch": "#e6550d", "crushed": "#756bb1", "broken strand": "#de2d26", "deposit": "#636363", "welded strand": "#31a354",
               "spaced strand": "#3182bd", "bent strand": "#fdae6b", KHONG: "#d9d9d9"}
    # h5 — box mở trúng lớp nào × bề rộng
    fig, axs = plt.subplots(1, 2, figsize=(13, 4))
    for ax, key, cot in ((axs[0], "mo_trung_x_rong", [t for t, _, _ in BR]), (axs[1], "mo_trung_x_hinh", list(HINH))):
        trai = np.zeros(len(cot))
        for c in list(LOP) + [KHONG]:
            v = np.array([kq[key][k].get(c, 0) for k in cot])
            if v.sum():
                ax.bar(range(len(cot)), v, bottom=trai, color=mau_lop[c], label=c)
                trai += v
        for i, k in enumerate(cot):
            ax.text(i, trai[i] + 2, int(trai[i]), ha="center", fontsize=8)
        ax.set_xticks(range(len(cot)), [f"rộng {k}" if key == "mo_trung_x_rong" else k for k in cot], fontsize=8)
        ax.set_ylabel("số box GPT")
    axs[0].set_title("Box GPT (prompt mở) theo bề rộng → trúng vết lớp nào", fontsize=9)
    axs[1].set_title("… theo hình dạng box", fontsize=9)
    axs[1].legend(fontsize=7, loc="upper right")
    fig.suptitle("HYDRO — mọi box GPT zero-shot (E1 v2.2 ×1 / ×2 + LVL-EXP-037 A-box)", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h5_hy_rong_x_lop.png", dpi=130)
    plt.close(fig)
    # h6 — hỏi từng lớp
    fig, axs = plt.subplots(1, 2, figsize=(13, 3.8), sharey=True)
    for ax, arm in zip(axs, kq["hoi_tung_lop"]):
        v = kq["hoi_tung_lop"][arm]
        x = np.arange(len(LOP))
        a = [v[c]["bao_co_khi_co_lop"] / max(1, v[c]["khung_co_lop"]) for c in LOP]
        b = [v[c]["bao_co_khi_khong_co_lop"] / max(1, v[c]["khung_khong_co_lop"]) for c in LOP]
        ax.bar(x - 0.2, a, 0.4, color="#31a354", label="khung CÓ lớp được hỏi → GPT báo có")
        ax.bar(x + 0.2, b, 0.4, color="#de2d26", label="khung KHÔNG có lớp → GPT vẫn báo có")
        for i, c in enumerate(LOP):
            ax.text(i - 0.2, a[i] + 0.02, f"{v[c]['bao_co_khi_co_lop']}/{v[c]['khung_co_lop']}", ha="center", fontsize=7)
            ax.text(i + 0.2, b[i] + 0.02, f"{v[c]['bao_co_khi_khong_co_lop']}/{v[c]['khung_khong_co_lop']}", ha="center", fontsize=7)
        ax.set_xticks(x, LOP, rotation=25, ha="right", fontsize=8)
        ax.set_ylim(0, 1.15)
        ax.set_title(arm, fontsize=9)
    axs[0].legend(fontsize=7)
    fig.suptitle("HYDRO — hỏi GPT từng lớp một (LVL-EXP-037, 20 khung): có phân biệt có / không có lớp đó không", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h6_hy_hoi_tung_lop.png", dpi=130)
    plt.close(fig)
    # h7 — gọi tên đúng theo cỡ box chuyên gia (EXP-017)
    g = kq["goi_ten_theo_co"]
    fig, ax = plt.subplots(figsize=(9, 3.6))
    x = np.arange(len(LOP))
    for j, (t, _, _) in enumerate(BR):
        vals = [g.get(f"{c} | {t}", {"dung": 0, "n": 0}) for c in LOP]
        ax.bar(x + (j - 1) * 0.27, [v["dung"] / v["n"] if v["n"] else 0 for v in vals], 0.27, label=f"rộng {t}")
        for i, v in enumerate(vals):
            if v["n"]:
                ax.text(i + (j - 1) * 0.27, v["dung"] / v["n"] + 0.02, v["n"], ha="center", fontsize=6)
    ax.set_xticks(x, LOP, rotation=20, ha="right", fontsize=8)
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("tỉ lệ gọi đúng lớp")
    ax.legend(fontsize=7)
    ax.set_title("HYDRO — GPT gọi đúng lớp trên box chuyên gia theo bề rộng box (EXP-017 M1; số = lượt)", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h7_hy_goi_ten_theo_co.png", dpi=130)
    plt.close(fig)
    # h8 — ảnh cắt: 3 bề rộng × 6 box mở (E1 ×1 + A-box), nhãn = lớp trúng
    font = ImageFont.truetype("arial.ttf", 12)
    fontb = ImageFont.truetype("arialbd.ttf", 13)
    rng = np.random.default_rng(20261106)
    o, k = 150, 8
    mo = [b for b in box if "rong" in b and b["hoi"] is None]
    canvas = Image.new("RGB", (k * o, 30 + 3 * (o + 40)), "white")
    dr = ImageDraw.Draw(canvas)
    dr.text((6, 6), "HYDRO — box GPT prompt mở theo bề rộng (khung cam = box GPT) · chữ xanh = lớp chuyên gia của vết trúng · chữ đỏ = không trúng vết chuyên gia nào",
            fill=(0, 0, 0), font=fontb)
    cache = {}
    for i, (t, _, _) in enumerate(BR):
        bs = [b for b in mo if b["nhom_rong"] == t]
        y0 = 30 + i * (o + 40)
        dr.text((6, y0), f"rộng {t} — {len(bs)} box", fill=(0, 0, 0), font=fontb)
        for j, q in enumerate(rng.choice(len(bs), min(k, len(bs)), replace=False)):
            b = bs[q]
            if b["khung"] not in cache:
                cache.clear()
                cache[b["khung"]] = Image.fromarray(cv2.cvtColor(cv2.imdecode(np.fromfile(str(D["raw"] / D["khung"][b["khung"]]["tep"]), np.uint8),
                                                                              cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB))
            im = cache[b["khung"]]
            cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
            s = max(b["w"], b["h"]) * 1.4 + 30
            x0, y1 = max(0, cx - s / 2), max(0, cy - s / 2)
            cr = im.crop((int(x0), int(y1), int(min(W, x0 + s)), int(min(H, y1 + s)))).copy()
            d2 = ImageDraw.Draw(cr)
            d2.rectangle([b["x"] - x0, b["y"] - y1, b["x"] - x0 + b["w"], b["y"] - y1 + b["h"]], outline=(255, 140, 0), width=max(2, int(s / 110)))
            canvas.paste(cr.resize((o - 4, o - 4)), (j * o + 2, y0 + 16))
            dr.text((j * o + 4, y0 + o + 12), f"{b['trung'][:22]}", fill=(0, 90, 0) if b["trung"] != KHONG else (150, 0, 0), font=font)
            dr.text((j * o + 4, y0 + o + 25), f"{round(b['rong'])}×{round(b['dai'])}" + (f" · {_chuan(b['ten'])[:12]}" if b.get("ten") else ""),
                    fill=(80, 80, 80), font=font)
    canvas.save(figs / "h8_hy_anh_cat.png")


if __name__ == "__main__":
    main()
