#!/usr/bin/env python3
"""Thử luồng Stage 0 GPT → RF-DETR → spec (Andy Tin #2800 / #2801) — CHỈ LINEVUE (QĐ 374, Tin #2802) — hình so sánh 10 ảnh.

Dữ liệu cũ, 0 USD (không gọi GPT mới): lô Q4 LineVue EXP-032 (30 ảnh, nhãn Andy) — box GPT v23 lượt 0 + box RF p23_hydro1 seed 0
(nạp như EXP-092 `nap_tap("q4")`). Không ảnh vẽ mù / Gold _14 (CA-061 / CA-062 — đã kiểm 0 ảnh trùng).
⚠️ RF p23 train trên 23 ảnh pilot cùng các video Q4 (khác ảnh) → "warm start", KHÔNG phải đánh giá độc lập.

4 cột mỗi ảnh:
  1 Andy (nhãn) · 2 chỉ GPT · 3 GPT + RF (cấu hình B0 cũ: mọi box GPT + RF top-7, bỏ trùng IoU ≥ 0,5)
  4 GPT + RF + spec: cùng nguồn box (GPT + MỌI box RF sau NMS + dải cáp) → spec đo từng box → xếp hạng lại →
    hiện ĐÚNG số box như cột 3 (so công bằng: cùng số box người phải xem). Không xoá box — box ngoài hạng chỉ không hiện.
Điểm spec từng box (thử, CHƯA hiệu chỉnh): +2 trùng ô A2 (vệt sáng mảnh liền, QĐ 404) · +1 ô dày đặc · +1 ô nổi / lõm
(tắt cáp B / C, QĐ 403) · +0,5 ô xước nặng (tham khảo) · +1 GPT và RF cùng thấy (IoU ≥ 0,3) · + điểm RF (0–1).
Chấm: vết Andy "bắt" khi có box IoU ≥ 0,3 (như EXP-092).

    python scripts/hinh_gpt_rf_spec_10_mau.py → runs/STAGE1/gpt_rf_spec/hinh_10_mau.{jpg,csv} + tong_30_anh.json
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from ap_spec_xuoc import nguong  # noqa: E402
from cvat_spec_xuoc import vung  # noqa: E402
from hinh_mai_mon_10_mau import mep_bong, spec_a  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/STAGE1/gpt_rf_spec"
FONT, FB = "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"
ANOMALY = "--anomaly" in sys.argv     # Andy Tin #2805: chỉ ảnh anomaly (pilot + Q4)
HO_TRO = "--ho-tro" in sys.argv       # Andy Tin #2807: spec chỉ hỗ trợ (cờ), không lọc / xếp lại / phân loại
DUOI = ("_anomaly" if ANOMALY else "") + ("_ho_tro" if HO_TRO else "")
SEED, N, TOP_K, IOU_TRUNG, IOU_CHAM = 2801, 10, 7, 0.5, 0.3
PW, PH = 190, 470
MAU = {"andy": (0, 170, 0), "G": (30, 110, 255), "R": (255, 140, 0), "GR": (200, 0, 200)}


def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def LOP_GOI(k):
    """Lớp gợi ý theo spec (QĐ 404: A2 → xước dài · QĐ 405: NL → deposit lấm chấm · DĐ / XN → xước); không chỉ tiêu → người chọn."""
    sp = k.get("spec", [])
    if "A2" in sp or "DĐ" in sp or "XN" in sp:
        return "XƯỚC", (220, 0, 0)
    if "NL" in sp:
        return "DEP lấm chấm", (150, 0, 200)
    return "?? người chọn", (120, 120, 120)


def iou(a, b):
    ax1, ay1, bx1, by1 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax1, bx1) - max(a[0], b[0])), max(0, min(ay1, by1) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


def cham_nhau(a, xyxy):
    return not (a[0] + a[2] < xyxy[0] or xyxy[2] < a[0] or a[1] + a[3] < xyxy[1] or xyxy[3] < a[1])


def nms(L):
    L, giu = sorted(L, key=lambda b: -b["score"]), []
    for b in L:
        if all(iou(b["box"], k["box"]) < IOU_TRUNG for k in giu):
            giu.append(b)
    return giu


def gop(G, R):
    """G + R, bỏ trùng IoU ≥ 0,5 (giữ box RF, ghi nguồn 'GR')."""
    out = [dict(b) for b in R]
    for g in G:
        k = next((o for o in out if iou(g["box"], o["box"]) >= IOU_TRUNG), None)
        if k:
            k["nguon"] = "GR"
        else:
            out.append(dict(g))
    return out


def cham(boxes, refs):
    bat = sum(any(iou(b["box"], r["box"]) >= IOU_CHAM for b in boxes) for r in refs)
    tp = sum(any(iou(b["box"], r["box"]) >= IOU_CHAM for r in refs) for b in boxes)
    return bat, tp, len(boxes)


def loai_cap(mk):
    xs = np.where(mk.any(0))[0]
    w = xs[-1] - xs[0] if len(xs) else 300
    return "C" if w < 170 else ("A" if w < 380 else "B")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    mu = anh_ve_mu()
    nguon = []
    for tap in (("pilot", "q4") if ANOMALY else ("q4",)):   # pilot nạp TRƯỚC Q4 (EXP-046)
        anh, refs, _bd, Gd, raw, mdir, _seeds, _no = G6.nap_tap(tap)
        Rd = raw(0)      # pilot: RF kiểm chéo (fold không thấy ảnh đó) · Q4: p23 seed 0
        for a in anh:
            if Path(a["path"]).name in mu or a["video"] == "inspection_14":
                continue
            if ANOMALY and not a["path"].startswith("anomaly/"):
                continue
            nguon.append((dict(a, tap=tap), refs[a["ma"]], Gd.get(a["ma"], []), Rd.get(a["ma"], []), mdir))
    n, qa = nguong(), spec_a()["vet_mep_soi_bong"]
    ket = []
    for a, ref_a, G_a, R_a, mdir in nguon:
        m = a["ma"]
        p = RAW / a["path"]
        mk = cv2.imread(str(mdir / f"{m}.png"), 0) > 0
        mg = cv2.dilate(mk.astype(np.uint8), np.ones((17, 17), np.uint8)) > 0
        tam = lambda b: mg[min(mg.shape[0] - 1, int(b[1] + b[3] / 2)), min(mg.shape[1] - 1, int(b[0] + b[2] / 2))]  # noqa: E731
        G = [{"box": list(b), "score": 0.0, "nguon": "G"} for b in G_a]
        R = nms([{"box": list(b["box"]), "score": b["score"], "nguon": "R"} for b in R_a if tam(b["box"])])
        c3 = gop(G, R[:TOP_K])
        pool = gop(G, R)
        cap = loai_cap(mk)
        _r, sp = vung({"path": a["path"], "cap": cap}, n, mk)
        a2 = [[x, y, x + w, y + h] for x, y, w, h in mep_bong(p, qa)]
        for b in pool + c3:
            s = {"A2": any(cham_nhau(b["box"], c) for c in a2),
                 "DĐ": any(cham_nhau(b["box"], c) for c, _ in sp["SPEC_DAY_DAC"]),
                 "NL": any(cham_nhau(b["box"], c) for c, _ in sp["SPEC_NOI_LOM"]),
                 "XN": any(cham_nhau(b["box"], c) for c, _ in sp["SPEC_XUOC_NANG"])}
            hai = b["nguon"] == "GR" or (b["nguon"] == "G" and any(iou(b["box"], r["box"]) >= IOU_CHAM for r in R)) \
                or (b["nguon"] == "R" and any(iou(b["box"], g["box"]) >= IOU_CHAM for g in G))
            b["spec"] = [k for k, v in s.items() if v]
            b["diem"] = 2 * s["A2"] + s["DĐ"] + s["NL"] + 0.5 * s["XN"] + 1.0 * hai + b["score"]
        # HO_TRO (Andy Tin #2807 "spec chỉ hỗ trợ, không phân loại"): giữ NGUYÊN box GPT + RF, spec chỉ gắn cờ — không xếp lại, không gọi lớp
        c4 = c3 if HO_TRO else sorted(pool, key=lambda b: -b["diem"])[:len(c3)]
        dung = lambda b: any(iou(b["box"], r["box"]) >= IOU_CHAM for r in ref_a)  # noqa: E731
        co_ = [b for b in c3 if b.get("spec")]
        kco = [b for b in c3 if not b.get("spec")]
        ket_co = (len(co_), sum(map(dung, co_)), len(kco), sum(map(dung, kco)))
        ket.append({"co": ket_co, "a": a, "mdir": mdir, "cap": cap, "refs": ref_a, "G": G, "c3": c3, "c4": c4, "pool": len(pool),
                    "s": {"gpt": cham(G, ref_a), "gpt_rf": cham(c3, ref_a), "gpt_rf_spec": cham(c4, ref_a), "rf_top7": cham(R[:TOP_K], ref_a)}})

    def tong(k):
        bat, tp, box = (sum(x["s"][k][i] for x in ket) for i in range(3))
        vet = sum(len(x["refs"]) for x in ket)
        P, Rr = tp / max(box, 1), bat / max(vet, 1)
        return {"vet": vet, "vet_bat": bat, "R": round(Rr, 3), "box": box, "box_dung": tp, "P": round(P, 3),
                "F1": round(2 * P * Rr / max(P + Rr, 1e-9), 3), "box_anh": round(box / len(ket), 2)}
    T = {k: tong(k) for k in ("gpt", "rf_top7", "gpt_rf", "gpt_rf_spec")}
    C = [sum(x["co"][i] for x in ket) for i in range(4)]
    T["co_spec_tren_gpt_rf"] = {"box_co_co": C[0], "dung_co_co": C[1], "P_co_co": round(C[1] / max(C[0], 1), 3),
                                "box_khong_co": C[2], "dung_khong_co": C[3], "P_khong_co": round(C[3] / max(C[2], 1), 3)}
    (OUT / f"tong{DUOI}.json").write_text(json.dumps({"anh": len(ket), "iou": IOU_CHAM, "ghi_chu": "warm start: RF p23 đã thấy video Q4 (khác ảnh)", "tong": T},
                                                     ensure_ascii=False, indent=1), encoding="utf-8")

    # Chỉ số cờ spec trên box GPT + RF (Andy Tin #2811): theo nguồn box · theo chỉ tiêu · vết Andy có box cờ
    def nhom(L):
        d_ = [b for b, ok in L if ok]
        return {"box": len(L), "dung": len(d_), "P": round(len(d_) / max(len(L), 1), 3)}
    bx = [(b, any(iou(b["box"], r["box"]) >= IOU_CHAM for r in x["refs"])) for x in ket for b in x["c3"]]
    CS = {"tong_box": len(bx), "co_co": nhom([t for t in bx if t[0].get("spec")]), "khong_co": nhom([t for t in bx if not t[0].get("spec")])}
    for ng, ten in (("G", "chi_GPT"), ("R", "chi_RF"), ("GR", "GPT_va_RF")):
        L = [t for t in bx if t[0]["nguon"] == ng]
        CS[ten] = {"tat_ca": nhom(L), "co_co": nhom([t for t in L if t[0].get("spec")]), "khong_co": nhom([t for t in L if not t[0].get("spec")]),
                   "ti_le_co": round(sum(1 for t in L if t[0].get("spec")) / max(len(L), 1), 3)}
    for k in ("A2", "DĐ", "NL", "XN"):
        CS["chi_tieu_" + k] = nhom([t for t in bx if k in t[0].get("spec", [])])
    vb = vc = 0
    for x in ket:
        for r in x["refs"]:
            hit = [b for b in x["c3"] if iou(b["box"], r["box"]) >= IOU_CHAM]
            vb += bool(hit)
            vc += any(b.get("spec") for b in hit)
    CS["vet_andy"] = {"tong": sum(len(x["refs"]) for x in ket), "gpt_rf_bat": vb, "bat_boi_box_co_co": vc}
    (OUT / f"chi_so_co{DUOI}.json").write_text(json.dumps(CS, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(CS, ensure_ascii=False, indent=1))
    if "--chi-so" in sys.argv:
        return 0

    random.seed(SEED)
    chon = random.sample([x for x in ket if x["refs"]], N)
    f, fb, ft = ImageFont.truetype(FONT, 14), ImageFont.truetype(FB, 15), ImageFont.truetype(FB, 22)
    cot_anh, top, CH = 2, 150, 120
    W = 6 * (PW + 4) + 24
    from autoline.dai_cap import Sam3Box
    sam = Sam3Box(ROOT / "models/sam3")
    hang = -(-N // cot_anh)
    can = Image.new("RGB", (cot_anh * W + 20, top + hang * (PH + 30 + CH) + 150), "white")
    dr = ImageDraw.Draw(can)
    dr.text((14, 8), f"STAGE 0 THỬ: GPT → RF-DETR → SPEC → SAM 3 — chỉ LineVue · {'ẢNH ANOMALY pilot + Q4' if ANOMALY else 'lô Q4'} (nhãn Andy) · 10 / {len(ket)} ảnh · seed {SEED} · 0 USD (box GPT cũ v23)", font=ft, fill="black")
    dr.text((14, 40), "Mỗi ảnh 6 cột: (1) ANDY (xanh lá, nhãn) · (2) CHỈ GPT (xanh dương) · (3) GPT + RF (B0 cũ: GPT + RF top-7) · (4) GPT + RF + SPEC (xếp hạng lại, hiện CÙNG số box cột (3)) · (5) SAM 3 mask từ box cột (4) (đỏ = mask; bắt = khung bao mask IoU ≥ 0,3 với vết Andy) · (6) THÀNH PHẨM: mask + box + lớp gợi ý theo spec + cờ người xem", font=f, fill="black")
    dr.text((14, 62), "Màu box: xanh dương = GPT · cam = RF · tím = GPT và RF cùng thấy. Chữ trên box cột (4) = chỉ tiêu spec trùng (A2 · DĐ · NL · XN). Số dưới ảnh: vết Andy bắt được (IoU ≥ 0,3) · box đúng / box hiện.", font=f, fill="black")
    if HO_TRO:
        dr.text((14, 84), "CHẾ ĐỘ HỖ TRỢ (Andy Tin #2807): spec KHÔNG lọc, KHÔNG xếp lại, KHÔNG phân loại — giữ nguyên box GPT + RF, chỉ gắn CỜ (A2 · DĐ · NL · XN) cho người xem. Cột (4) = cột (3) + cờ.", font=fb, fill=(0, 0, 170))
    else:
        dr.text((14, 84), f"Điểm spec (thử, chưa hiệu chỉnh): A2 +2 · DĐ +1 · NL +1 (tắt cáp B/C) · XN +0,5 · GPT & RF cùng thấy +1 · + điểm RF. defect_spec v{n['phien_ban']}.", font=f, fill="black")
    dr.text((14, 106), ("Ảnh pilot: RF KIỂM CHÉO (fold chưa thấy ảnh đó) · ảnh Q4: RF p23 train trên pilot CÙNG video (khác ảnh) → warm start. Không ảnh vẽ mù / Gold _14." if ANOMALY else "RF p23 đã train trên ảnh pilot CÙNG video với Q4 (khác ảnh) → warm start, không phải đánh giá độc lập. Không ảnh vẽ mù / Gold _14."), font=fb, fill=(170, 0, 0))
    bang = []
    for i, x in enumerate(chon):
        a = x["a"]
        im = Image.open(RAW / a["path"]).convert("RGB")
        mk = cv2.imread(str(x["mdir"] / f"{a['ma']}.png"), 0) > 0
        xs = np.where(mk.any(0))[0]
        le = int(0.35 * (xs[-1] - xs[0]))
        x0, x1 = max(0, xs[0] - le), min(im.width, xs[-1] + le)
        im = im.crop((x0, 0, x1, im.height))
        s = min(PW / im.width, PH / im.height)
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        ox, oy = 10 + (i % cot_anh) * W, top + (i // cot_anh) * (PH + 30 + CH)
        dr.text((ox, oy), f"{i + 1}. {a['ma']} ({a['tap']}) · {a['video']} · cáp {x['cap']} · {len(x['refs'])} vết Andy · nguồn box {x['pool']}", font=fb, fill="black")
        cols = [("(1) Andy", [{"box": r["box"], "nguon": "andy"} for r in x["refs"]], None),
                ("(2) chỉ GPT", x["G"], x["s"]["gpt"]), ("(3) GPT + RF", x["c3"], x["s"]["gpt_rf"]), ("(4) + SPEC", x["c4"], x["s"]["gpt_rf_spec"])]
        img_full = Image.open(RAW / a["path"]).convert("RGB")
        mks, mb = [], []
        for k in x["c4"]:
            X, Y, w_, h_ = k["box"]
            mm, _sc = sam.segment(img_full, [X, Y, X + w_, Y + h_])
            if mm.any():
                ys_, xs_ = np.where(mm)
                mks.append(mm)
                mb.append({"box": [float(xs_.min()), float(ys_.min()), float(xs_.max() - xs_.min() + 1), float(ys_.max() - ys_.min() + 1)]})
        x["s"]["sam3"] = cham(mb, x["refs"])
        cols.append(("(5) SAM 3", [], x["s"]["sam3"]))
        cols.append(("(6) THÀNH PHẨM", [], None))
        for j, (ten, L, sc) in enumerate(cols):
            b = g.copy()
            if j == 5:
                arr = np.asarray(b).copy()
                for mm, k in zip(mks, [k for k in x["c4"]][:len(mks)]):
                    lop, mau_ = LOP_GOI(k) if not HO_TRO else ("", (255, 0, 0))
                    u = cv2.resize(mm[:, x0:x1].astype(np.uint8), g.size, interpolation=cv2.INTER_NEAREST).astype(bool)
                    arr[u] = (0.5 * arr[u] + 0.5 * np.array(mau_)).astype(np.uint8)
                b = Image.fromarray(arr)
                d6 = ImageDraw.Draw(b)
                dem = {}
                for k in x["c4"]:
                    lop, mau_ = LOP_GOI(k)
                    if HO_TRO:      # không lớp: màu theo nguồn, chữ = cờ spec (nếu có)
                        lop, mau_ = ("cờ " + "·".join(k["spec"])) if k.get("spec") else "không cờ", MAU[k["nguon"]]
                    dem[lop if not HO_TRO else ("có cờ spec" if k.get("spec") else "không cờ")] = \
                        dem.get(lop if not HO_TRO else ("có cờ spec" if k.get("spec") else "không cờ"), 0) + 1
                    X, Y, w_, h_ = k["box"]
                    X0, Y0 = (X - x0) * s, Y * s
                    d6.rectangle([X0, Y0, X0 + w_ * s, Y0 + h_ * s], outline=mau_, width=2)
                    if not HO_TRO or k.get("spec"):
                        d6.text((X0 + 2, max(0, Y0 - 13)), lop[4:] if HO_TRO else lop[:3], font=f, fill=(220, 0, 0) if HO_TRO else mau_)
                x["dem_lop"] = dem
            if j == 4 and mks:
                u = np.zeros(mks[0].shape, bool)
                for mm in mks:
                    u |= mm
                u = cv2.resize(u[:, x0:x1].astype(np.uint8), g.size, interpolation=cv2.INTER_NEAREST).astype(bool)
                arr = np.asarray(b).copy()
                arr[u] = (0.45 * arr[u] + 0.55 * np.array([255, 0, 0])).astype(np.uint8)
                b = Image.fromarray(arr)
            d = ImageDraw.Draw(b)
            for k in L:
                X, Y, w_, h_ = k["box"]
                X0, Y0 = (X - x0) * s, Y * s
                d.rectangle([X0, Y0, X0 + w_ * s, Y0 + h_ * s], outline=MAU[k["nguon"]], width=3)
                if j == 3 and k.get("spec"):
                    d.text((X0 + 2, max(0, Y0 - 14)), "·".join(k["spec"]), font=f, fill=(220, 0, 0))
            px = ox + j * (PW + 4)
            can.paste(b, (px, oy + 22))
            dr.text((px, oy + 26 + PH), ten, font=fb, fill="black")
            if j == 5:
                dr.text((px, oy + 46 + PH), " · ".join(f"{k if HO_TRO else k[:3]} {v}" for k, v in sorted(x.get("dem_lop", {}).items())), font=f, fill="black")
            if sc:
                dr.text((px, oy + 46 + PH), f"bắt {sc[0]} / {len(x['refs'])} vết", font=fb, fill=(0, 120, 0) if sc[0] else (180, 0, 0))
                dr.text((px, oy + 66 + PH), f"đúng {sc[1]} / {sc[2]} box", font=f, fill="black")
        bang.append({"stt": i + 1, "ma": a["ma"], "anh": Path(a["path"]).name, "video": a["video"], "cap": x["cap"], "vet_andy": len(x["refs"]),
                     **{f"{k}_bat": v[0] for k, v in x["s"].items()}, **{f"{k}_box": v[2] for k, v in x["s"].items()}, "andy_danh_gia": ""})
    y = can.height - 140
    dr.text((14, y), f"TỔNG {len(ket)} ẢNH {'ANOMALY' if ANOMALY else 'Q4'} ({T['gpt']['vet']} vết Andy, IoU ≥ 0,3):", font=ft, fill="black")
    for k, ten in (("gpt", "chỉ GPT"), ("rf_top7", "chỉ RF top-7"), ("gpt_rf", "GPT + RF (B0)"), ("gpt_rf_spec", "GPT + RF + spec")):
        y += 26
        t = T[k]
        dr.text((30, y), f"{ten:<18}  bắt {t['vet_bat']} / {t['vet']} vết (R {t['R']:.2f}) · đúng {t['box_dung']} / {t['box']} box (P {t['P']:.2f}) · F1 {t['F1']:.2f} · {t['box_anh']} box / ảnh",
                font=fb, fill="black")
    cc = T["co_spec_tren_gpt_rf"]
    dr.text((30, y + 26), f"Cờ spec trên box GPT + RF: box CÓ cờ đúng {cc['dung_co_co']} / {cc['box_co_co']} (P {cc['P_co_co']:.2f}) · box KHÔNG cờ đúng {cc['dung_khong_co']} / {cc['box_khong_co']} (P {cc['P_khong_co']:.2f})",
            font=fb, fill=(0, 0, 170))
    can.save(OUT / f"hinh_10_mau{DUOI}.jpg", quality=90)
    pd.DataFrame(bang).to_csv(OUT / f"hinh_10_mau{DUOI}.csv", index=False, encoding="utf-8-sig")
    print(json.dumps(T, ensure_ascii=False, indent=1))
    print(f"→ {OUT}/hinh_10_mau{DUOI}.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
