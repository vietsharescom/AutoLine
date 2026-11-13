"""ALN-278 (Andy Tin #1154 / #1155 "ok") — THỬ NHỎ mask scratch LineVue để đo GÓC TRỤC VẾT như Hydro.
30 box scratch LineVue (nhóm Andy v2, bỏ E3 / Q4 — hàm EXP-067), seed 20261112. 2 cách mask trong box:
  SAM = SAM 3 crop_zoom (mask_obb.xu_ly, S_min 256, k_le 1,2 — như EXP-030 nhánh C)
  PX  = pixel lệch nền: |xám − trung vị cửa sổ ~1 sợi| > 3 × MAD vành quanh box (trong dải cáp), bỏ mảnh < 30 px
Góc chênh = trục PCA mask so hướng sợi quanh box (cách scripts/goc_truc_vet.py). Ảnh cho Andy xem:
  Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/<stt>_<id>.jpg  (trái: gốc + box · giữa: SAM · phải: PX, ghi góc)
    python scripts/mask_scratch_lv.py
"""
import json, sys
from datetime import datetime
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[1]
for p in ("src", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30"; OUT.mkdir(parents=True, exist_ok=True)   # Tin #1186 quy hoạch
SO = ROOT / "docs/records/Andy_Note/SO_DO_ANH_ANDY_DAN.md"
N, SEED = 30, 20261112


def goc(m, cap, box):
    ys, xs = np.nonzero(m)
    if len(xs) < 20:
        return None, None
    P = np.c_[xs, ys].astype(float); P -= P.mean(0)
    ev, evec = np.linalg.eigh(np.cov(P.T)); dr = float(np.sqrt(ev[1] / max(ev[0], 1e-9)))
    gv = float(np.degrees(np.arctan2(evec[1, 1], evec[0, 1]))) % 180
    x, y, w, h = box; H, W = m.shape
    vung = np.zeros_like(m); vung[max(0, int(y - h)):min(H, int(y + 2 * h)), max(0, int(x - w)):min(W, int(x + 2 * w))] = True
    vung &= cap & ~cv2.dilate(m.astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)
    return gv, dr, vung


def huong_soi(gray, vung):
    g = cv2.GaussianBlur(gray.astype(np.float32), (0, 0), 1.5)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    a, b, c = (gx * gx)[vung].sum(), (gy * gy)[vung].sum(), (gx * gy)[vung].sum()
    return (float(np.degrees(0.5 * np.arctan2(2 * c, a - b))) + 90) % 180


def lech(m, cap, box, gray):
    r = goc(m, cap, box)
    if r[0] is None or r[2].sum() < 500:
        return None, None
    gv, dr, vung = r; gs = huong_soi(gray, vung)
    d = abs(gv - gs) % 180
    return min(d, 180 - d), dr


def mask_px(gray, cap, box, soi):
    x, y, w, h = map(int, box); H, W = gray.shape
    k = max(5, int(soi) | 1)
    nen = cv2.medianBlur(gray, min(k, 255) if k % 2 else k + 1)
    d = gray.astype(np.float32) - nen.astype(np.float32)
    vanh = np.zeros_like(cap); vanh[max(0, y - h):min(H, y + 2 * h), max(0, x - w):min(W, x + 2 * w)] = True
    trong = np.zeros_like(cap); trong[y:y + h, x:x + w] = True
    vanh &= cap & ~trong
    if vanh.sum() < 100:
        return None
    med = np.median(d[vanh]); mad = max(np.median(np.abs(d[vanh] - med)), 1.0)
    m = (np.abs(d - med) > 3 * mad) & trong & cap
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    if not n:
        return None
    sz = ndi.sum(m, lab, range(1, n + 1))
    return np.isin(lab, 1 + np.nonzero(sz >= 30)[0])


def main():
    import do_vet_box as E67
    import quet_nau_do as Q
    from autoline import mask_obb as M
    L = E67.linevue("long scratch")
    rng = np.random.default_rng(SEED); L = [L[i] for i in rng.permutation(len(L))[:N]]
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    kq = []
    for i, k in enumerate(L, 1):
        img = cv2.imread(str(k["path"]))
        cap = Q.mask_sam(k["tep"])
        if img is None or cap is None:
            continue
        cap = cap.astype(bool); gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        b = next(x for x in k["box_tat_ca"] if x["vet"] == k["vet"])["box"]
        x, y, w, h = b
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        _, masks = M.xu_ly(rgb, [{"id": "v", "xyxy": (x, y, x + w, y + h)}], "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
        ms = masks["v"].astype(bool) & cap
        mp = mask_px(gray, cap, b, 69.3)
        ls, drs = lech(ms, cap, b, gray)
        lp, drp = lech(mp, cap, b, gray) if mp is not None else (None, None)
        kq.append({"stt": i, "vet": k["vet"], "tep": k["tep"], "box": b, "sam_lech": ls, "sam_dr": drs, "sam_px": int(ms.sum()),
                   "px_lech": lp, "px_dr": drp, "px_px": int(mp.sum()) if mp is not None else 0, "box_px": int(w * h)})
        # ảnh xem
        cx, cy = x + w / 2, y + h / 2; s = max(w, h) * 1.5 + 60
        x0, y0 = int(max(0, cx - s / 2)), int(max(0, cy - s / 2)); x1, y1 = int(min(img.shape[1], cx + s / 2)), int(min(img.shape[0], cy + s / 2))
        tiles = []
        for ten, mm, lc in (("goc", None, None), ("SAM", ms, ls), ("PX", mp, lp)):
            t = img.copy()
            if mm is not None:
                t[mm] = (0.5 * t[mm] + 0.5 * np.array([255, 255, 0])).astype(np.uint8)
            cv2.rectangle(t, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 2)
            t = t[y0:y1, x0:x1]; t = cv2.resize(t, (500, int(t.shape[0] * 500 / t.shape[1])), interpolation=cv2.INTER_CUBIC)
            nh = ten if ten == "goc" else f"{ten} lech {lc:.0f} do" if lc is not None else f"{ten} -"
            cv2.putText(t, nh, (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2); tiles.append(t)
        hmax = max(t.shape[0] for t in tiles)
        tiles = [cv2.copyMakeBorder(t, 0, hmax - t.shape[0], 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in tiles]
        cv2.imwrite(str(OUT / f"{i:02d}_{k['vet'].replace(':', '_')}.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 92])
        print(i, k["vet"], "SAM", None if ls is None else round(ls, 1), "PX", None if lp is None else round(lp, 1), flush=True)
    seg.close()
    (ROOT / "runs/ALN-278").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-278/mask_scratch_lv.json").write_text(json.dumps(kq, ensure_ascii=False), encoding="utf-8")

    def tk(key, drk):
        x = np.array([r[key] for r in kq if r[key] is not None and (r[drk] or 0) >= 2])
        return f"{len(x)} · {np.median(x):.1f}° [{np.percentile(x, 10):.1f} … {np.percentile(x, 90):.1f}] · > 10°: {100 * (x > 10).mean():.0f} %" if len(x) else "—"
    txt = (f"\n## {datetime.now():%Y-%m-%d %H:%M} · Tin #1155 · THỬ NHỎ mask scratch LineVue ({len(kq)} box) → góc trục vết\n"
           f"Ảnh xem: `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/` (gốc · SAM · PX). Chỉ mask thuôn ≥ 2. **Chưa Andy duyệt mask → số chỉ để tham khảo.**\n\n"
           f"| Cách mask | n · góc chênh trung vị [p10 … p90] · > 10° |\n|---|---|\n| SAM 3 crop_zoom | {tk('sam_lech', 'sam_dr')} |\n| Pixel lệch nền | {tk('px_lech', 'px_dr')} |\n"
           f"| (so) scratch Hydro mask chuyên gia | 140 · 16,3° [10,4 … 32,0] · 93 % |\n| (so) bent Hydro | 28 · 1,9° [0,3 … 6,1] · 0 % |\n")
    print(txt)
    with open(SO, "a", encoding="utf-8") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
