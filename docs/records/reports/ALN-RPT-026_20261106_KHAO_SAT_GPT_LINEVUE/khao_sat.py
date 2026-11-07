#!/usr/bin/env python3
"""ALN-RPT-026 v2.0 — GPT zero-shot (`gpt-6.1-sol`) tự thấy gì trên ảnh LineVue: gom MỌI box GPT đã trả (AutoLine + LVL, chỉ đọc log,
0 USD, không gọi API) và mô tả chính đầu ra của GPT — KHÔNG so với nhãn người (Andy phiên 25: "không cần so trên andy").

  python docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/khao_sat.py

Đo: số box / ảnh · % ảnh có box (thư mục LineVue anomaly vs good) · hình dạng box GPT (bề rộng = cạnh ngắn, chiều dài = cạnh dài,
px ảnh gốc 1920 × 1080) · tên GPT tự đặt (các lượt có hỏi tên) theo hình dạng · lặp lại giữa các lượt cùng ảnh · ảnh cắt minh hoạ."""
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

LVL = Path("D:/LineVue_Label/runs")
KHO = ROOT / "data/raw/linevue"
W, H = 1920, 1080
HINH = ("dài mảnh", "ngắn nhỏ", "gọn / vừa", "to dày")


def _jl(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def hinh(rong, dai):
    """Hình dạng box GPT (px ảnh gốc). Ngưỡng Claude đặt để mô tả, không phải chuẩn lớp."""
    if dai / max(rong, 1) >= 4 and rong < 40:
        return "dài mảnh"
    if dai < 60:
        return "ngắn nhỏ"
    if rong >= 60:
        return "to dày"
    return "gọn / vừa"


HO = (("dập / lõm / biến dạng", r"dent|crush|flatten|deform|bulg|bent|kink|indent|compress|pinch|press"),
      ("xước / mài / khoét", r"scratch|abras|scrap|scuff|goug|groove|wear|scor|scar|rub"),
      ("hư sợi / đứt / tưa", r"strand|broken|break|fray|cut|nick|separat|unravel|loose|spread|gap|birdcag|split|missing|crack"),
      ("bẩn / ố / ăn mòn / bám", r"corros|rust|oxid|discolo|stain|dirt|contamin|deposit|debris|residue|spot|pit|mark|foreign|buildup|build-up|mold|mould|black"),
      ("cháy / chảy / hàn", r"burn|melt|arc|weld|fus|heat|scorch"),
      ("chung chung", r"damage|defect|anomal|irregular|surface"))


def ho_ten(t):
    return next((h for h, rx in HO if re.search(rx, t.lower())), "khác")


def _chuan(t):
    t = re.sub(r"\s+", " ", t.strip().lower())
    if t.endswith(("ches", "shes", "xes")):
        return t[:-2]
    return t[:-1] if t.endswith("s") and not t.endswith(("ss", "us")) else t


# ---------------------------------------------------------------- gom mọi box GPT
def gom():
    S0 = SL._s0()
    E1 = S0.E1
    d = S0.nap()
    ma_path = {a["ma"]: a["path"] for a in d["p_ds"] + d["e3"] + d.get("e2", [])}
    ma_path |= {a["ma"]: a["path"] for a in json.loads((ROOT / "runs/ALN-EXP-032/lo_quyet_dinh.json").read_text(encoding="utf-8"))["anh"]}
    for p in ("runs/STAGE1/lo_L01/danh_sach.json", "runs/ALN-030/lo_N09/danh_sach.json"):
        ma_path |= {a["ma"]: a["path"] for a in json.loads((ROOT / p).read_text(encoding="utf-8"))["anh"]}
    stem_path = {Path(t["path"]).stem: t["path"] for t in json.loads((KHO / "manifest_sha256.json").read_text(encoding="utf-8"))["tep"]}
    box, luot = [], []          # box: một box GPT · luot: một lần gọi (ảnh × lượt) kể cả trả 0 box

    def them_luot(nguon, prompt, anh, l, items):
        luot.append({"nguon": nguon, "prompt": prompt, "anh": anh, "luot": l, "thu_muc": anh.split("/")[0], "n": len(items)})
        for it in items:
            x, y, w, h = it["xywh"]
            box.append({"nguon": nguon, "prompt": prompt, "anh": anh, "luot": l, "thu_muc": anh.split("/")[0], "x": x, "y": y, "w": w, "h": h,
                        "rong": min(w, h), "dai": max(w, h), "hinh": hinh(min(w, h), max(w, h)), "ten": it.get("ten")})
    # AutoLine — chỉ box (prompt không hỏi tên)
    aln = (("ALN-EXP-019 E1", "v2.2", "runs/ALN-EXP-019/goi_lv.jsonl"), ("ALN-EXP-019 E1", "mở (QĐ 98)", "runs/ALN-EXP-019/goi_lv_mo.jsonl"),
           ("ALN-EXP-019 E1", "v2.3", "runs/ALN-EXP-019/goi_lv_v23.jsonl"), ("ALN-EXP-032 pilot", "v2.3", "runs/ALN-EXP-032/goi_lv_v23_3luot.jsonl"),
           ("ALN-EXP-027 E3", "v2.3", "runs/ALN-EXP-027/goi_e3_v23.jsonl"), ("ALN-EXP-032 Q4", "v2.3", "runs/ALN-EXP-032/q4/goi_q4_v23_3luot.jsonl"),
           ("Stage 1 L01", "v2.3", "runs/STAGE1/lo_L01/goi_gpt_v23.jsonl"), ("ALN-030 _09", "v2.3", "runs/ALN-030/lo_N09/goi_gpt_v23.jsonl"))
    for nguon, prompt, tep in aln:
        rs = {}
        for r in _jl(ROOT / tep):
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
        for r in rs.values():
            if r.get("error") or r["ma"] not in ma_path:
                continue
            items = []
            for bb in (r.get("parsed") or {}).get("boxes", []):
                q = E1.quy_ve_goc(bb.get("bbox_2d"), r["crop_xyxy"], r["wh_gui"][0], r["wh_gui"][1], r["zoom"])
                if q is not None:
                    items.append({"xywh": q})
            them_luot(nguon, f"{prompt} ×{r['zoom']}", ma_path[r["ma"]], r.get("luot", 0), items)
    # LVL — có tên (trừ ghi chú)
    for r in _jl(LVL / "LVL-EXP-037/gpt.jsonl"):
        if r["ds"] != "L50" or r["arm"] not in ("A-box", "R") or r["image_id"] not in stem_path:
            continue
        try:
            its = json.loads(r["raw"] or "[]")
        except json.JSONDecodeError:
            continue
        items = [{"xywh": (b[0] / 1000 * W, b[1] / 1000 * H, (b[2] - b[0]) / 1000 * W, (b[3] - b[1]) / 1000 * H), "ten": it.get("label")}
                 for it in (its if isinstance(its, list) else []) if (b := it.get("bbox_2d"))]
        them_luot("LVL-EXP-037", f"mở + tên ({r['arm']}, cả ảnh)", stem_path[r["image_id"]], 0 if r["arm"] == "A-box" else 1, items)
    for r in _jl(LVL / "LVL-EXP-038/gpt_crop.jsonl"):
        if r["image_id"] in stem_path:
            them_luot("LVL-EXP-038", "mở + tên (dải cáp ×2)", stem_path[r["image_id"]], 0,
                      [{"xywh": tuple(b), "ten": t} for b, t in zip(r.get("boxes_xywh") or [], r.get("names") or [])])
    for arm, pr in (("n1_p0", "mở trơn + tên"), ("n1_p1", "thẻ lớp + tên")):
        for anh, v in json.loads((LVL / f"LVL-EXP-053/{arm}.json").read_text(encoding="utf-8"))["preds"].items():
            if anh in stem_path:
                them_luot(f"LVL-EXP-053 {arm.upper().replace('_', '-')}", pr, stem_path[anh], 0, [{"xywh": tuple(b["box"]), "ten": b.get("label")} for b in v])
    per = collections.defaultdict(list)
    for r in _jl(LVL / "LVL-EXP-054/gpt_cache.jsonl"):
        cx = r.get("crop_xyxy")
        if not cx or r["image_id"] not in stem_path:
            continue
        try:
            its = json.loads(r["raw"] or "[]")
        except json.JSONDecodeError:
            continue
        cw, ch = cx[2] - cx[0], cx[3] - cx[1]
        per[(r["image_id"], r["config_hash"])] += [{"xywh": (cx[0] + b[0] / 1000 * cw, cx[1] + b[1] / 1000 * ch, (b[2] - b[0]) / 1000 * cw, (b[3] - b[1]) / 1000 * ch),
                                                    "ten": it.get("label")} for it in (its if isinstance(its, list) else []) if (b := it.get("bbox_2d"))]
    cfgs = sorted({k[1] for k in per})
    for (anh, ch_), items in per.items():
        them_luot("LVL-EXP-054", f"biến thể prompt {cfgs.index(ch_) + 1} + tên (4 đoạn)", stem_path[anh], 0, items)
    return box, luot


# ---------------------------------------------------------------- lặp lại giữa các lượt (cùng ảnh, cùng prompt)
def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    return i / (a[2] * a[3] + b[2] * b[3] - i) if i > 0 else 0.0


def lap_lai(box):
    """Mỗi box lượt 0 của Q4 / pilot EXP-032 (3 lượt, v2.3 ×1): xuất hiện lại (IoU ≥ 0,3) ở bao nhiêu lượt kia."""
    out = {}
    for ten, nguon_l0, nguon_l12 in (("Q4 30 ảnh", "ALN-EXP-032 Q4", "ALN-EXP-032 Q4"), ("pilot 23 ảnh", "ALN-EXP-019 E1", "ALN-EXP-032 pilot")):
        b0 = [b for b in box if b["nguon"] == nguon_l0 and b["prompt"] == "v2.3 ×1" and b["luot"] == 0]
        b12 = [b for b in box if b["nguon"] == nguon_l12 and b["prompt"] == "v2.3 ×1" and b["luot"] in (1, 2)]
        anh12 = {b["anh"] for b in b12} | {b["anh"] for b in b12}
        b0 = [b for b in b0 if b["anh"] in anh12] if nguon_l0 != nguon_l12 else b0
        c = collections.Counter()
        theo_hinh = collections.defaultdict(collections.Counter)
        for b in b0:
            k = sum(any(_iou((b["x"], b["y"], b["w"], b["h"]), (o["x"], o["y"], o["w"], o["h"])) >= 0.3
                        for o in b12 if o["anh"] == b["anh"] and o["luot"] == lu) for lu in (1, 2))
            c[k] += 1
            theo_hinh[b["hinh"]][k] += 1
        out[ten] = {"box_luot0": len(b0), "lap_0": c[0], "lap_1": c[1], "lap_2": c[2], "theo_hinh": {h: dict(v) for h, v in theo_hinh.items()}}
    return out


# ---------------------------------------------------------------- tổng hợp
def main():
    box, luot = gom()
    kq = {}
    # 1. theo nguồn × prompt
    nh = collections.defaultdict(lambda: {"luot": 0, "anh": set(), "box": 0, "luot_co_box": 0, "an": [0, 0], "go": [0, 0], "box_an": 0, "box_go": 0})
    for l in luot:
        v = nh[(l["nguon"], l["prompt"])]
        v["luot"] += 1
        v["anh"].add(l["anh"])
        v["box"] += l["n"]
        v["luot_co_box"] += l["n"] > 0
        k = "an" if l["thu_muc"] == "anomaly" else "go"
        v[k][0] += 1
        v[k][1] += l["n"] > 0
        v["box_" + k] += l["n"]
    kq["theo_nguon"] = [{"nguon": n, "prompt": p, "luot": v["luot"], "anh": len(v["anh"]), "box": v["box"], "box_moi_luot": round(v["box"] / v["luot"], 2),
                         "anomaly_luot": v["an"][0], "anomaly_co_box": v["an"][1], "good_luot": v["go"][0], "good_co_box": v["go"][1],
                         "box_moi_luot_anomaly": round(v["box_an"] / v["an"][0], 2) if v["an"][0] else None,
                         "box_moi_luot_good": round(v["box_go"] / v["go"][0], 2) if v["go"][0] else None}
                        for (n, p), v in sorted(nh.items())]
    kq["tong"] = {"luot": len(luot), "anh": len({l["anh"] for l in luot}), "box": len(box), "box_co_ten": sum(1 for b in box if b["ten"])}
    # 2. hình dạng box
    def phan_bo(bs):
        return {"n": len(bs), "rong_tv": round(float(np.median([b["rong"] for b in bs])), 1), "dai_tv": round(float(np.median([b["dai"] for b in bs])), 1),
                "ti_le_tv": round(float(np.median([b["dai"] / max(b["rong"], 1) for b in bs])), 1),
                "theo_hinh": {h: sum(b["hinh"] == h for b in bs) for h in HINH}}
    kq["hinh_tat_ca"] = phan_bo(box)
    kq["hinh_theo_prompt"] = {p: phan_bo([b for b in box if b["prompt"] == p]) for p in sorted({b["prompt"] for b in box})}
    kq["hinh_anomaly_good"] = {t: phan_bo([b for b in box if b["thu_muc"] == t]) for t in ("anomaly", "good")}
    # 3. tên
    co_ten = [b for b in box if b["ten"]]
    for b in co_ten:
        b["chuan"], b["ho"] = _chuan(b["ten"]), ho_ten(b["ten"])
    tu_do = [b for b in co_ten if b["nguon"] in ("LVL-EXP-037", "LVL-EXP-038", "LVL-EXP-053 N1-P0")]
    goi_y = [b for b in co_ten if b not in tu_do]
    kq["ten"] = {}
    for k, bs in (("tu_do", tu_do), ("goi_y", goi_y), ("tat_ca", co_ten)):
        kq["ten"][k] = {"box": len(bs), "ten_khac_nhau": len({b["chuan"] for b in bs}), "theo_ho": dict(collections.Counter(b["ho"] for b in bs).most_common()),
                        "theo_hinh": {h: collections.Counter(b["chuan"] for b in bs if b["hinh"] == h).most_common(10) for h in HINH},
                        "ho_theo_hinh": {h: dict(collections.Counter(b["ho"] for b in bs if b["hinh"] == h).most_common()) for h in HINH},
                        "anomaly_good": {t: collections.Counter(b["chuan"] for b in bs if b["thu_muc"] == t).most_common(8) for t in ("anomaly", "good")},
                        "danh_sach": collections.Counter(b["chuan"] for b in bs).most_common()}
    # 4. lặp lại
    kq["lap_lai"] = lap_lai(box)
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1, default=list), encoding="utf-8")
    ve(box, kq)
    print(json.dumps({k: kq[k] for k in ("tong", "hinh_tat_ca", "hinh_anomaly_good", "lap_lai")}, ensure_ascii=False, indent=1))
    for r in kq["theo_nguon"]:
        print(r)


# ---------------------------------------------------------------- hình
def ve(box, kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("arial.ttf", 13)
    figs = HERE / "figs"
    figs.mkdir(exist_ok=True)
    for f in figs.glob("*.png"):
        f.unlink()
    # h1 — phân bố hình box GPT
    fig, ax = plt.subplots(figsize=(7.5, 5))
    mau = {"dài mảnh": "#d95f02", "ngắn nhỏ": "#7570b3", "gọn / vừa": "#1b9e77", "to dày": "#e7298a"}
    for h in HINH:
        bs = [b for b in box if b["hinh"] == h]
        ax.scatter([b["rong"] for b in bs], [b["dai"] for b in bs], s=9, alpha=0.45, c=mau[h], label=f"{h} ({len(bs)})")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("bề rộng box GPT (cạnh ngắn, px ảnh gốc)")
    ax.set_ylabel("chiều dài box GPT (cạnh dài, px)")
    ax.set_title(f"Mọi box GPT zero-shot trên LineVue ({len(box)} box, {kq['tong']['anh']} ảnh)", fontsize=10)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(figs / "h1_hinh_box_gpt.png", dpi=130)
    plt.close(fig)
    # h2 — họ tên × hình (tên tự do + có gợi ý)
    hos = [h for h, _ in HO] + ["khác"]
    fig, axs = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
    for ax, k, tit in ((axs[0], "tu_do", "prompt tự do (EXP-037 / 038 / 053 P0)"), (axs[1], "goi_y", "prompt có gợi tên (EXP-053 P1 / 054)")):
        x = np.arange(len(hos))
        for i, h in enumerate(HINH):
            c = kq["ten"][k]["ho_theo_hinh"][h]
            ax.bar(x + (i - 1.5) * 0.2, [c.get(o, 0) for o in hos], 0.2, label=h, color=mau[h])
        ax.set_xticks(x, hos, rotation=25, ha="right", fontsize=8)
        ax.set_title(tit, fontsize=9)
    axs[0].set_ylabel("số box có tên")
    axs[0].legend(fontsize=8, title="hình box GPT", title_fontsize=8)
    fig.suptitle("GPT tự gọi tên theo họ × hình dạng box", fontsize=10)
    fig.tight_layout()
    fig.savefig(figs / "h2_ten_theo_hinh.png", dpi=130)
    plt.close(fig)
    # h3 / h4 — ảnh cắt: mỗi hình 8 box có tên (tự do) · 8 box v2.3 AutoLine
    rng = np.random.default_rng(20261106)

    def luoi_cat(bs_theo_hinh, ten_tep, tieu_de):
        o, n = 150, 8
        canvas = Image.new("RGB", (n * o, len(HINH) * (o + 34) + 30), "white")
        dr = ImageDraw.Draw(canvas)
        dr.text((6, 6), tieu_de, fill=(0, 0, 0), font=font)
        for i, h in enumerate(HINH):
            bs = bs_theo_hinh.get(h, [])
            pick = [bs[j] for j in rng.choice(len(bs), min(n, len(bs)), replace=False)] if bs else []
            y0 = 30 + i * (o + 34)
            dr.text((6, y0), f"{h} ({len(bs)} box)", fill=(0, 0, 0), font=font)
            for j, b in enumerate(pick):
                im = Image.open(KHO / b["anh"]).convert("RGB")
                cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
                s = max(b["w"], b["h"]) * 1.4 + 20
                x0, y1 = max(0, cx - s / 2), max(0, cy - s / 2)
                cr = im.crop((int(x0), int(y1), int(min(W, x0 + s)), int(min(H, y1 + s))))
                d2 = ImageDraw.Draw(cr)
                d2.rectangle([b["x"] - x0, b["y"] - y1, b["x"] - x0 + b["w"], b["y"] - y1 + b["h"]], outline=(255, 140, 0), width=max(2, int(s / 120)))
                cr = cr.resize((o - 4, o - 4))
                canvas.paste(cr, (j * o + 2, y0 + 14))
                if b.get("ten"):
                    dr.text((j * o + 4, y0 + o + 12), _chuan(b["ten"])[:24], fill=(30, 30, 30), font=font)
        canvas.save(figs / ten_tep)
    luoi_cat({h: [b for b in box if b["ten"] and b["nguon"] in ("LVL-EXP-037", "LVL-EXP-038", "LVL-EXP-053 N1-P0") and b["hinh"] == h] for h in HINH},
             "h3_anh_cat_ten_tu_do.png", "Box GPT + tên GPT tự đặt (prompt tự do, LVL) — khung cam = box GPT")
    luoi_cat({h: [b for b in box if b["prompt"] == "v2.3 ×1" and b["hinh"] == h] for h in HINH},
             "h4_anh_cat_v23.png", "Box GPT prompt v2.3 (AutoLine, không hỏi tên) — khung cam = box GPT")
    dai_dien(box, mau, font)


def dai_dien(box, mau, font):
    """h5 — 80/20: ảnh LineVue thật có thành phần box GPT gần phân bố chung nhất (dài mảnh + gọn + ngắn nhỏ = ~84 % box).
    Chọn: 2 ảnh prompt tự do có tên (LVL-EXP-038 / 053 N1-P0) + 2 ảnh v2.3 (AutoLine), mỗi cặp 1 `anomaly` + 1 `good`;
    ảnh cần ≥ 4 box; điểm = khoảng cách L1 giữa tỉ lệ 4 hình của ảnh và của toàn bộ 1.509 box (nhỏ = đại diện)."""
    from PIL import Image, ImageDraw
    tong = collections.Counter(b["hinh"] for b in box)
    p0 = np.array([tong[h] / len(box) for h in HINH])
    nhom = collections.defaultdict(list)
    for b in box:
        nhom[(b["nguon"], b["prompt"], b["anh"], b["luot"])].append(b)

    def chon(dk, thu_muc):
        ung = []
        for k, bs in nhom.items():
            if dk(k, bs) and bs[0]["thu_muc"] == thu_muc and len(bs) >= 4:
                c = collections.Counter(b["hinh"] for b in bs)
                ung.append((float(np.abs(np.array([c[h] / len(bs) for h in HINH]) - p0).sum()), k))
        return min(ung)[1] if ung else None
    tu_do = lambda k, bs: k[0] in ("LVL-EXP-038", "LVL-EXP-053 N1-P0")  # noqa: E731
    v23 = lambda k, bs: k[1] == "v2.3 ×1" and k[3] == 0  # noqa: E731
    chon_k = [k for k in (chon(tu_do, "anomaly"), chon(tu_do, "good"), chon(v23, "anomaly"), chon(v23, "good")) if k]
    panels = []
    for k in chon_k:
        bs = nhom[k]
        im = Image.open(KHO / k[2]).convert("RGB")
        x0 = max(0, int(min(b["x"] for b in bs)) - 120)
        x1 = min(W, int(max(b["x"] + b["w"] for b in bs)) + 120)
        cr = im.crop((x0, 0, x1, H))
        dr = ImageDraw.Draw(cr)
        for b in bs:
            c = tuple(int(mau[b["hinh"]][i:i + 2], 16) for i in (1, 3, 5))
            dr.rectangle([b["x"] - x0, b["y"], b["x"] - x0 + b["w"], b["y"] + b["h"]], outline=c, width=4)
            if b.get("ten"):
                tx, ty = b["x"] - x0 + b["w"] + 3, b["y"] + 2
                dr.rectangle([tx - 1, ty - 1, tx + 7 * len(_chuan(b["ten"])) + 2, ty + 15], fill=(255, 255, 255))
                dr.text((tx, ty), _chuan(b["ten"]), fill=c, font=font)
        s = 760 / H
        cr = cr.resize((int(cr.width * s), 760))
        head = Image.new("RGB", (max(cr.width, 260), 820), "white")
        hd = ImageDraw.Draw(head)
        hd.text((4, 4), f"{k[0]} · {k[1]}", fill=(0, 0, 0), font=font)
        hd.text((4, 22), f"thư mục {bs[0]['thu_muc']} · {len(bs)} box · {Path(k[2]).stem[-28:]}", fill=(60, 60, 60), font=font)
        head.paste(cr, (0, 50))
        panels.append(head)
    gap = 16
    out = Image.new("RGB", (sum(p.width for p in panels) + gap * (len(panels) - 1), 860), "white")
    x = 0
    for p in panels:
        out.paste(p, (x, 0))
        x += p.width + gap
    od = ImageDraw.Draw(out)
    lx = 6
    for h in HINH:
        c = tuple(int(mau[h][i:i + 2], 16) for i in (1, 3, 5))
        od.rectangle([lx, 830, lx + 18, 846], outline=c, width=4)
        od.text((lx + 24, 830), h, fill=(0, 0, 0), font=font)
        lx += 130
    out.save(HERE / "figs" / "h5_dai_dien_80_20.png")
    (HERE / "dai_dien.json").write_text(json.dumps([{"nguon": k[0], "prompt": k[1], "anh": k[2], "luot": k[3],
                                                       "box": [{"hinh": b["hinh"], "ten": b.get("ten"), "rong": round(b["rong"], 1), "dai": round(b["dai"], 1)} for b in nhom[k]]}
                                                      for k in chon_k], ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
