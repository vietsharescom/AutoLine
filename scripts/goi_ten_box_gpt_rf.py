#!/usr/bin/env python3
"""Gọi tên box GPT + RF bằng 17 chỉ tiêu technical spec — QĐ 406 (gọi tên = vai CHÍNH của spec) · RPT-053 §8 mục 7c (Andy Tin #2822).
CHỈ LINEVUE (QĐ 374). 0 USD.

Bộ gọi tên = EXP-138 C2_BOX: 17 chỉ tiêu Sổ V3 đo trong lõi box − vành nền (+ 3 số hình học) → logistic cân lớp, học từ
343 box Andy xếp lớp (registry `exp118_cong_lop`, kiểm sha) — 3 lớp LONG_SCRATCH · DEPOSIT · ABRASION.
Chống rò: học BỎ VIDEO của ảnh đang gọi (mỗi video thử một model riêng, như EXP-138 bỏ-1-video).
Box gọi tên = box GPT + RF (GPT + RF top-7, bỏ trùng IoU ≥ 0,5) trên 25 ảnh anomaly pilot + Q4 (như hinh_gpt_rf_spec_10_mau --anomaly).
Chấm: vết Andy (nhãn chuẩn Hydro) → box máy IoU cao nhất (≥ 0,3) → tên máy so tên Andy. Chỉ chấm long scratch → LONG_SCRATCH,
deposit → DEPOSIT; crushed / welded (không có trong 3 lớp LineVue v1) báo riêng máy gọi thành gì.

    python scripts/goi_ten_box_gpt_rf.py → runs/STAGE1/gpt_rf_spec/goi_ten_17ct.{json,jpg,csv}
"""
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV"))
import goi_lop_khoi as GK  # noqa: E402  (đặt sys.path cho EXP-094 / 095 / 065)
import hinh_gpt_rf_spec_10_mau as HG  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/STAGE1/gpt_rf_spec"
CACHE = OUT / "train_17ct_exp138.json"
DOI = {"long scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
MAU = {"LONG_SCRATCH": (220, 0, 0), "DEPOSIT": (150, 0, 200), "ABRASION": (230, 140, 0)}
VIET = {"LONG_SCRATCH": "XƯỚC", "DEPOSIT": "DEP", "ABRASION": "MÀI"}
FONT, FB = "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"


def vid(v):
    return str(v).replace("new_", "")


def tap_hoc():
    """Đặc trưng C2_BOX cho 343 box Andy (EXP-138) — tính một lần, lưu cache."""
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    import quet_nau_do as Q
    ds, nhan, loai = GK.tai_registry()
    ten = defaultdict(list)
    for p in RAW.rglob("*.jpg"):
        ten[p.name].append(p)
    cat = defaultdict(list)
    for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
        j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
        for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
            if isinstance(u, dict) and "anh_cat" in u:
                cat[u["anh_goc"]].append(Path(u["anh_cat"]))

    def tep(anh):
        for p in ([RAW / anh] if (RAW / anh).exists() else ten.get(Path(anh).name, [])) + cat.get(anh, []):
            if GK._sha(p) == ds[anh]["sha256"]:
                return p
        return None
    rows = []
    for anh, v in sorted(nhan.items()):
        p = tep(anh)
        if p is None:
            continue
        rel = str(p.relative_to(RAW)).replace("\\", "/") if RAW in p.parents else None
        im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            continue
        mk = Q.mask_sam(rel if rel else str(p))
        lop = {b["id"]: GK.V5[b["lop"]] for b in v["box"]}
        for r in GK.mot_anh(anh, v["box"], mk, im, GK.soi_px(ds[anh]["video"]), path=None):
            if "keys" in r:
                rows.append({"id": r["id"], "lop": lop[r["id"]], "video": vid(ds[anh]["video"]), "f": r["f_box"],
                             "hoc_duoc": ds[anh]["ma"] not in loai, "anh": Path(anh).name})
    CACHE.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    return rows


def box_thu():
    """Box GPT + RF (cột 3 của hinh_gpt_rf_spec_10_mau --anomaly) + vết Andy có lớp."""
    X82 = HG._nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    T, _gv = G6._tp()
    mu = anh_ve_mu()
    out = []
    for tap in ("pilot", "q4"):                     # pilot nạp TRƯỚC Q4 (EXP-046)
        anh, refs, _bd, Gd, raw, mdir, _s, _n = G6.nap_tap(tap)
        ds_ref = (T.nap_pilot()[:2] if tap == "pilot" else T.nap_q4())[1]
        Rd = raw(0)
        for a in anh:
            if Path(a["path"]).name in mu or a["video"] == "inspection_14" or not a["path"].startswith("anomaly/"):
                continue
            m = a["ma"]
            mk = cv2.imread(str(mdir / f"{m}.png"), 0) > 0
            mg = cv2.dilate(mk.astype(np.uint8), np.ones((17, 17), np.uint8)) > 0
            tam = lambda b: mg[min(mg.shape[0] - 1, int(b[1] + b[3] / 2)), min(mg.shape[1] - 1, int(b[0] + b[2] / 2))]  # noqa: E731
            G = [{"box": list(b), "score": 0.0, "nguon": "G"} for b in Gd.get(m, [])]
            R = HG.nms([{"box": list(b["box"]), "score": b["score"], "nguon": "R"} for b in Rd.get(m, []) if tam(b["box"])])
            c3 = HG.gop(G, R[:HG.TOP_K])
            lop = [b["lop"] for b in ds_ref[m]["box"]]
            rf = [dict(r, lop=lop[i] if i < len(lop) else "?") for i, r in enumerate(refs[m])]
            out.append({"a": dict(a, tap=tap), "mk": mk, "c3": c3, "refs": rf})
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    hoc = tap_hoc()
    print("tập học:", len(hoc), "box ·", Counter(r["lop"] for r in hoc), flush=True)
    anh = box_thu()
    Fh = np.array([r["f"] for r in hoc], float)
    yh = np.array([r["lop"] for r in hoc])
    vh = np.array([r["video"] for r in hoc])
    ok = np.array([r["hoc_duoc"] for r in hoc])
    model = {}
    for x in anh:
        v = vid(x["a"]["video"])
        if v not in model:
            sel = ok & (vh != v)                     # BỎ video đang gọi
            model[v] = (make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=GK.SEED))
                        .fit(Fh[sel], yh[sel]), int(sel.sum()))
        im = cv2.imdecode(np.fromfile(str(RAW / x["a"]["path"]), np.uint8), cv2.IMREAD_COLOR)
        bx = [{"id": f"b{i}", "bbox": b["box"]} for i, b in enumerate(x["c3"])]
        f = {r["id"]: r for r in GK.mot_anh(x["a"]["path"], bx, x["mk"], im, GK.soi_px(x["a"]["video"]), path=None)}
        M, nh = model[v]
        for i, b in enumerate(x["c3"]):
            r = f.get(f"b{i}")
            if r and "keys" in r:
                pr = M.predict_proba(np.array([r["f_box"]], float))[0]
                k = int(np.argmax(pr))
                b["ten"], b["tin"] = str(M.classes_[k]), round(float(pr[k]), 3)
            else:
                b["ten"], b["tin"] = "KHÔNG ĐO", 0.0
        x["n_hoc"] = nh

    # chấm theo vết Andy
    kq = {"dung": Counter(), "tong": Counter(), "khac_lop": defaultdict(Counter), "nham": Counter(), "khong_box": Counter()}
    for x in anh:
        for r in x["refs"]:
            m = max(x["c3"], key=lambda b: HG.iou(b["box"], r["box"]), default=None)
            if m is None or HG.iou(m["box"], r["box"]) < HG.IOU_CHAM:
                kq["khong_box"][r["lop"]] += 1
                continue
            r["may"] = m["ten"]
            dich = DOI.get(r["lop"])
            if dich is None:
                kq["khac_lop"][r["lop"]][m["ten"]] += 1
                continue
            kq["tong"][dich] += 1
            kq["dung"][dich] += m["ten"] == dich
            kq["nham"][f"{dich}→{m['ten']}"] += 1
    tom = {"anh": len(anh), "box_goi_ten": sum(len(x["c3"]) for x in anh),
           "ten_may_tren_moi_box": dict(Counter(b["ten"] for x in anh for b in x["c3"])),
           "vet_andy_co_box": {L: kq["tong"][L] for L in kq["tong"]},
           "goi_dung": {L: f"{kq['dung'][L]} / {kq['tong'][L]}" for L in kq["tong"]},
           "ti_le_dung_tong": round(sum(kq["dung"].values()) / max(sum(kq["tong"].values()), 1), 3),
           "ma_tran": dict(kq["nham"]), "lop_ngoai_3_lop": {k: dict(v) for k, v in kq["khac_lop"].items()},
           "vet_khong_co_box": dict(kq["khong_box"]), "so_box_hoc_moi_video": {v: n for v, (_, n) in model.items()},
           "ghi_chu": "học bỏ video đang gọi · nhãn Andy chuẩn Hydro (long scratch / deposit / crushed / welded) · EXPLORATORY"}
    (OUT / "goi_ten_17ct.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))

    # hình 10 ảnh (cùng seed như hình anomaly) — trái Andy (lớp) · phải máy gọi tên
    random.seed(HG.SEED)
    chon = random.sample([x for x in anh if x["refs"]], min(10, len(anh)))
    f, fb, ft = ImageFont.truetype(FONT, 14), ImageFont.truetype(FB, 15), ImageFont.truetype(FB, 22)
    PW, PH, cot = 260, 560, 4
    W = 2 * (PW + 6) + 20
    hang = -(-len(chon) // cot)
    can = Image.new("RGB", (cot * W + 20, 130 + hang * (PH + 90) + 120), "white")
    dr = ImageDraw.Draw(can)
    dr.text((14, 8), "GỌI TÊN BOX GPT + RF bằng 17 CHỈ TIÊU SPEC (QĐ 406 · EXP-138 C2, học bỏ video) — chỉ LineVue · 25 ảnh anomaly · 0 USD", font=ft, fill="black")
    dr.text((14, 42), "Mỗi ảnh: TRÁI = Andy (xanh lá, chữ = lớp Andy chuẩn Hydro) · PHẢI = box GPT + RF, chữ = tên máy gọi + độ tin (đỏ XƯỚC · tím DEP · cam MÀI).", font=f, fill="black")
    dr.text((14, 64), "Không lọc box, không đổi box — chỉ thêm tên gợi ý cho người xác nhận. crushed / welded không có trong 3 lớp LineVue v1 → máy buộc gọi 1 trong 3.", font=f, fill="black")
    dr.text((14, 86), f"TỔNG (vết Andy có box máy): gọi đúng {sum(kq['dung'].values())} / {sum(kq['tong'].values())} = {tom['ti_le_dung_tong']:.2f} · "
                      + " · ".join(f"{VIET.get(L, L)} {tom['goi_dung'][L]}" for L in tom["goi_dung"]), font=fb, fill=(0, 0, 170))
    bang = []
    for i, x in enumerate(chon):
        a = x["a"]
        im = Image.open(RAW / a["path"]).convert("RGB")
        xs = np.where(x["mk"].any(0))[0]
        le = int(0.35 * (xs[-1] - xs[0]))
        x0, x1 = max(0, xs[0] - le), min(im.width, xs[-1] + le)
        im = im.crop((x0, 0, x1, im.height))
        s = min(PW / im.width, PH / im.height)
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        ox, oy = 10 + (i % cot) * W, 130 + (i // cot) * (PH + 90)
        dr.text((ox, oy), f"{i + 1}. {a['ma']} ({a['tap']}) · {a['video']}", font=fb, fill="black")
        L1, L2 = g.copy(), g.copy()
        d1, d2 = ImageDraw.Draw(L1), ImageDraw.Draw(L2)
        for r in x["refs"]:
            X, Y, w, h = r["box"]
            d1.rectangle([(X - x0) * s, Y * s, (X - x0 + w) * s, (Y + h) * s], outline=(0, 170, 0), width=3)
            d1.text(((X - x0) * s + 2, Y * s + 2), r["lop"][:7], font=f, fill=(0, 120, 0))
        for b in x["c3"]:
            X, Y, w, h = b["box"]
            c = MAU.get(b["ten"], (120, 120, 120))
            d2.rectangle([(X - x0) * s, Y * s, (X - x0 + w) * s, (Y + h) * s], outline=c, width=2)
            d2.text(((X - x0) * s + 2, max(0, Y * s - 14)), f"{VIET.get(b['ten'], '?')} {b['tin']:.2f}", font=f, fill=c)
        can.paste(L1, (ox, oy + 22))
        can.paste(L2, (ox + PW + 6, oy + 22))
        dung = sum(1 for r in x["refs"] if DOI.get(r["lop"]) and r.get("may") == DOI[r["lop"]])
        cham = sum(1 for r in x["refs"] if DOI.get(r["lop"]) and "may" in r)
        dr.text((ox, oy + 26 + PH), f"Andy: {dict(Counter(r['lop'] for r in x['refs']))}", font=f, fill="black")
        dr.text((ox, oy + 46 + PH), f"máy gọi đúng {dung} / {cham} vết (xước + deposit có box)", font=fb, fill=(0, 120, 0) if dung else (180, 0, 0))
        bang.append({"stt": i + 1, "ma": a["ma"], "anh": Path(a["path"]).name, "andy": dict(Counter(r["lop"] for r in x["refs"])),
                     "may": dict(Counter(b["ten"] for b in x["c3"])), "dung": dung, "cham": cham, "andy_danh_gia": ""})
    can.save(OUT / "goi_ten_17ct.jpg", quality=90)
    pd.DataFrame(bang).to_csv(OUT / "goi_ten_17ct.csv", index=False, encoding="utf-8-sig")
    print(f"→ {OUT / 'goi_ten_17ct.jpg'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
