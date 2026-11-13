"""ALN-278 · QĐ 262 (Andy Tin #1197 "LineVue đo trên box GPT nên chưa cùng thước. làm luôn") — đo scratch Hydro + LineVue CÙNG THƯỚC.
Vùng vết = MASK PIXEL lệch nền trong box (scripts/mask_scratch_lv.mask_px: |xám − trung vị cửa sổ ~1 sợi| > 3 × MAD vành quanh box, trong dải cáp,
bỏ mảnh < 30 px) — cùng 1 thuật toán cho 2 nguồn.
  A. KIỂM trên Hydro: 142 box có mask chuyên gia → IoU mask pixel ↔ mask chuyên gia + số đo trên mask pixel.
  B. LineVue: box scratch nhóm Andy v2 (bỏ box trùng, 01_scratch/LINEVUE/chi_muc.csv) → mask pixel → cùng số đo.
Số đo = do_dac_trung.do_khung (EXP-095) với vùng 'seg' = mask pixel; z theo nền cùng video tính trong lượt này; góc trục = PCA mask ↔ hướng sợi.
→ runs/ALN-278/cung_thuoc_scratch.json
    python scripts/do_cung_thuoc_scratch.py
"""
import csv, json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for p in ("scripts", "src", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO",
          "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runs/ALN-278"; OUT.mkdir(parents=True, exist_ok=True)
LV = ROOT / "data/raw/linevue"


def _rle(m):
    from pycocotools import mask as MU
    r = MU.encode(np.asfortranarray(m.astype(np.uint8))); r["counts"] = r["counts"].decode()
    return r


def viec_hydro(k):
    """k: khung Hydro (do_anh_dan.khung_cua_vet) — chỉ box có mask chuyên gia."""
    from pycocotools import mask as MU
    import do_vet_box as E67
    import mask_scratch_lv as MS
    import do_dac_trung as DD
    im = cv2.imread(k["path"]); cap = E67.mask_hydro(im)
    if im is None or cap is None:
        return []
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); out = []
    for d in k["dich"]:
        if d.get("seg") is None:
            continue
        cg = MU.decode(d["seg"]).astype(bool); cg = cg.any(2) if cg.ndim == 3 else cg
        mp = MS.mask_px(g, cap.astype(bool), d["box"], 35.0)
        if mp is None or mp.sum() < 20:
            out.append({"bo": "Hydro", "vet": d["vet"], "anh": Path(k["path"]).name, "iou": 0.0, "px_rong": True}); continue
        iou = float((mp & cg).sum() / max((mp | cg).sum(), 1))
        lech, dr = MS.lech(mp, cap.astype(bool), d["box"], g)
        lech_cg, dr_cg = MS.lech(cg, cap.astype(bool), d["box"], g)
        kk = dict(k); kk["dich"] = [d | {"seg": _rle(mp)}]
        r = DD.do_khung(kk)
        rec = (r or {}).get("vet", [{}])[0] if r and r["vet"] else {}
        out.append({"bo": "Hydro", "vet": d["vet"], "video": k["video"], "anh": Path(k["path"]).name, "iou": iou, "px_rong": False,
                    "goc_px": lech, "dr_px": dr, "goc_cg": lech_cg, "dr_cg": dr_cg, "seg_px": rec.get("seg"), "nen": rec.get("nen", []),
                    "dien_tich_px": float(mp.sum()), "dien_tich_cg": float(cg.sum())})
    return out


def viec_lv(k):
    import mask_scratch_lv as MS
    import do_dac_trung as DD
    import quet_nau_do as Q
    im = cv2.imread(k["path"]); cap = Q.mask_sam(k["tep"])
    if im is None or cap is None:
        return []
    cap = cap.astype(bool); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); out = []
    for d in k["dich_goc"]:
        mp = MS.mask_px(g, cap, d["box"], k.get("soi_csv") or 69.3)
        if mp is None or mp.sum() < 20:
            out.append({"bo": "LineVue", "vet": d["vet"], "anh": k["tep"], "px_rong": True}); continue
        lech, dr = MS.lech(mp, cap, d["box"], g)
        kk = {kx: v for kx, v in k.items() if kx != "dich_goc"}; kk["dich"] = [d | {"seg": _rle(mp.T)}]   # do_khung chuyển vị seg
        r = DD.do_khung(kk)
        rec = r["vet"][0] if r and r["vet"] else {}
        out.append({"bo": "LineVue", "vet": d["vet"], "video": k["video"], "anh": k["tep"], "px_rong": False, "goc_px": lech, "dr_px": dr,
                    "seg_px": rec.get("seg"), "vung_box": rec.get("vung"), "nen": rec.get("nen", []), "dien_tich_px": float(mp.sum()),
                    "tap": k.get("tap", "")})
    return out


def ds_lv():
    from autoline import be_rong_soi as BR
    rows = [r for r in csv.DictReader(open(ROOT / "Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/chi_muc.csv", encoding="utf-8-sig")) if not r["trung_voi"]]
    tapk = [c for c in rows[0] if c.startswith("tap")][0]
    theo = defaultdict(list)
    for r in rows:
        theo[r["anh_goc"]].append(r)
    K = []
    for p, L in theo.items():
        pp = Path(p)
        try:
            tep = pp.relative_to(LV).as_posix()
        except ValueError:
            tep = pp.name
        boxes = [{"box": [float(r[c]) for c in "xywh"], "lop": "long scratch"} for r in L]
        K.append({"bo": "LineVue", "path": p, "tep": tep, "cap": None, "video": BR.khoa_video(pp.name), "boxes": boxes, "tap": L[0][tapk],
                  "dich_goc": [{"box": [float(r[c]) for c in "xywh"], "lop": "long scratch", "vet": r["ma_vet"], "muc": None} for r in L]})
    return K


def main():
    import do_anh_dan as A
    from collections import Counter
    vets = set()
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        vets |= {(cap, A._attr(a).get("anomaly_id")) for a in d["annotations"] if cat[a["category_id"]] == "long scratch"}
    KH = [k for cap, an in sorted(vets) for k in A.khung_cua_vet(cap, an, "long scratch") if any(x.get("seg") is not None for x in k["dich"])]
    KL = ds_lv()
    print("Hydro khung có mask", len(KH), "· LineVue ảnh", len(KL), flush=True)
    with ProcessPoolExecutor(max_workers=8) as ex:
        RH = [r for x in ex.map(viec_hydro, KH, chunksize=2) for r in x]
        RL = [r for x in ex.map(viec_lv, KL, chunksize=1) for r in x]
    (OUT / "cung_thuoc_scratch.json").write_text(json.dumps({"hydro": RH, "linevue": RL}, ensure_ascii=False), encoding="utf-8")
    iou = np.array([r["iou"] for r in RH])
    print(f"Hydro {len(RH)} box · IoU mask pixel ↔ chuyên gia: trung vị {np.median(iou):.2f} · p25 {np.percentile(iou, 25):.2f} · p75 {np.percentile(iou, 75):.2f} · ≥ 0,3: {np.mean(iou >= 0.3):.0%} · rỗng {sum(r['px_rong'] for r in RH)}")
    print(f"LineVue {len(RL)} box · rỗng {sum(r['px_rong'] for r in RL)} · tap {Counter(r.get('tap') for r in RL)}")


if __name__ == "__main__":
    main()
