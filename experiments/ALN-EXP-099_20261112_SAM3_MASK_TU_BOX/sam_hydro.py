"""ALN-EXP-099 (README §3.1–3.2, QĐ 264) — SAM 3 crop_zoom P1 vẽ mask từ box chuyên gia Hydro → so mask chuyên gia.
Mask: scratch ĐỦ + mỗi lớp khác ≤ 6 khung / vết (seed 20261112, như goc_truc_vet). Góc trục = cùng hàm cho mask SAM và mask chuyên gia
(scripts/mask_scratch_lv.lech: PCA mask so hướng sợi tensor cấu trúc quanh box, bỏ mask). → runs/ALN-EXP-099/sam_hydro.json + ket_qua_hydro.json
    python experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/sam_hydro.py
"""
import json, sys, time
from collections import defaultdict
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("src", "scripts", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runs/ALN-EXP-099"; OUT.mkdir(parents=True, exist_ok=True)


def main():
    from pycocotools import mask as MU
    import kiem_luat as K
    import do_vet_box as E67
    import mask_scratch_lv as MS
    from autoline import mask_obb as M
    rng = np.random.default_rng(20261112)
    theo = defaultdict(list)
    for k in K.G_ds_full():
        theo[(k["lop"], k["vet"])].append(k)
    L = []
    for (lop, _), ks in sorted(theo.items()):
        L += ks if lop == "long scratch" else [ks[i] for i in rng.permutation(len(ks))[:6]]
    print(len(L), "mask", flush=True)
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    kq, t0 = [], time.time()
    for i, k in enumerate(L, 1):
        img = cv2.imread(k["path"])
        cap = E67.mask_hydro(img) if img is not None else None
        if cap is None:
            continue
        cap = cap.astype(bool); gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gt = MU.decode(k["rle"]).astype(bool); gt = gt.any(2) if gt.ndim == 3 else gt
        x, y, w, h = k["box"]
        _, masks = M.xu_ly(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), [{"id": "v", "xyxy": (x, y, x + w, y + h)}], "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
        ms = masks["v"].astype(bool) & cap
        inter, uni = (ms & gt).sum(), (ms | gt).sum()
        lg, drg = MS.lech(gt, cap, k["box"], gray)
        ls, drs = MS.lech(ms, cap, k["box"], gray)
        kq.append({"lop": k["lop"], "vet": k["vet"], "anh": Path(k["path"]).name, "iou": float(inter / uni) if uni else 0.0,
                   "prec": float(inter / ms.sum()) if ms.sum() else 0.0, "rec": float(inter / gt.sum()) if gt.sum() else 0.0,
                   "goc_gt": lg, "dr_gt": drg, "goc_sam": ls, "dr_sam": drs, "px_sam": int(ms.sum()), "px_gt": int(gt.sum())})
        if i % 50 == 0:
            print(f"{i} / {len(L)} · {time.time() - t0:.0f} s", flush=True)
    seg.close()
    (OUT / "sam_hydro.json").write_text(json.dumps(kq, ensure_ascii=False), encoding="utf-8")
    tk = {}
    for lop in sorted({r["lop"] for r in kq}):
        R = [r for r in kq if r["lop"] == lop]
        iou = np.array([r["iou"] for r in R])
        cap_goc = [r for r in R if r["goc_gt"] is not None and r["goc_sam"] is not None and (r["dr_gt"] or 0) >= 2]
        d = np.array([min(abs(r["goc_gt"] - r["goc_sam"]), 180 - abs(r["goc_gt"] - r["goc_sam"])) for r in cap_goc])
        sc10 = [r for r in R if r["goc_gt"] is not None and (r["dr_gt"] or 0) >= 2 and r["goc_gt"] > 10]
        giu = np.mean([(r["goc_sam"] or 0) > 10 for r in sc10]) if sc10 else float("nan")
        tk[lop] = {"n": len(R), "iou_tv": float(np.median(iou)), "iou_p10": float(np.percentile(iou, 10)), "iou_p90": float(np.percentile(iou, 90)),
                   "prec_tv": float(np.median([r["prec"] for r in R])), "rec_tv": float(np.median([r["rec"] for r in R])),
                   "n_goc": len(cap_goc), "dgoc_tv": float(np.median(d)) if len(d) else float("nan"), "giu_goc_10": float(giu), "n_goc_10_gt": len(sc10)}
    s = tk.get("long scratch", {})
    if s and s["iou_tv"] >= 0.50 and s["dgoc_tv"] <= 5 and s["giu_goc_10"] >= 0.85:
        kl = "ĐẠT"
    elif s and (s["iou_tv"] >= 0.30 or s["dgoc_tv"] <= 8):
        kl = "MỘT PHẦN"
    else:
        kl = "KHÔNG ĐẠT"
    (HERE / "ket_qua_hydro.json").write_text(json.dumps({"ket_luan": kl, "theo_lop": tk, "giay": round(time.time() - t0, 1)}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("KẾT LUẬN:", kl)
    for l, v in tk.items():
        print(f"{l:15s} n={v['n']:4d} IoU tv {v['iou_tv']:.2f} [{v['iou_p10']:.2f}…{v['iou_p90']:.2f}] P {v['prec_tv']:.2f} R {v['rec_tv']:.2f} · Δgóc tv {v['dgoc_tv']:.1f}° (n {v['n_goc']}) · giữ >10° {v['giu_goc_10']:.2f}")


if __name__ == "__main__":
    main()
