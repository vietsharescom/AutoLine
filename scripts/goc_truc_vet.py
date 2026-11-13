"""ALN-278 (Andy Tin #1152 / #1154 "ok") — thước GÓC TRỤC VẾT: góc trục dài của mask chuyên gia so với hướng sợi tại chỗ.
- Trục vết = PCA điểm mask (chỉ tính khi dài / rộng ≥ 2, vết đủ thuôn).
- Hướng sợi tại chỗ = tensor cấu trúc (Sobel) trên vùng box nới ×1 ∩ dải cáp, BỎ mask vết nở 5 px; hướng sợi = hướng gradient + 90°.
- Góc chênh = 0…90°. Hydro mọi lớp có mask (scratch đủ, lớp khác ≤ 6 khung / vết) → bảng ghi nối SO_DO_ANH_ANDY_DAN.md.
    python scripts/goc_truc_vet.py
"""
import ast, json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
HY = ROOT / "data/raw/cableinspect_ad"
SO = ROOT / "docs/records/Andy_Note/SO_DO_ANH_ANDY_DAN.md"
OUT = ROOT / "runs/ALN-278"; OUT.mkdir(parents=True, exist_ok=True)


def _attr(a):
    at = a.get("attributes", {})
    return at if isinstance(at, dict) else ast.literal_eval(at)


def ds():
    from pycocotools import mask as MU
    rng = np.random.default_rng(20261112); K = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8")); cat = {c["id"]: c["name"] for c in d["categories"]}
        s = json.loads((HY / f"cable_{cap}_seg.json").read_text(encoding="utf-8")); ims = {str(i["id"]): i["file_name"] for i in s["images"]}
        box = {}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        for a in d["annotations"]:
            box[(im[a["image_id"]], _attr(a).get("anomaly_id"), cat[a["category_id"]])] = [float(v) for v in a["bbox"]]
        theo = defaultdict(list)
        for a in s["annotations"]:
            lop = cat[int(a["category_id"])]; an = _attr(a).get("anomaly_id"); f = ims[str(a["image_id"])]
            if (f, an, lop) not in box:
                continue
            sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
            r = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
            theo[(lop, cap, an)].append({"lop": lop, "vet": f"C{cap}_{an}", "path": str(HY / f), "box": box[(f, an, lop)], "rle": r})
        for (lop, _, _), L in theo.items():
            if lop != "long scratch":
                L = [L[i] for i in rng.permutation(len(L))[:6]]
            K += L
    return K


def do(k):
    from pycocotools import mask as MU
    import do_vet_box as E67
    im = cv2.imread(k["path"])
    if im is None:
        return None
    m = MU.decode(k["rle"]).astype(bool)
    m = m.any(2) if m.ndim == 3 else m
    ys, xs = np.nonzero(m)
    if len(xs) < 20:
        return None
    P = np.c_[xs, ys].astype(float); P -= P.mean(0)
    ev, evec = np.linalg.eigh(np.cov(P.T)); dai_rong = float(np.sqrt(ev[1] / max(ev[0], 1e-9)))
    goc_vet = float(np.degrees(np.arctan2(evec[1, 1], evec[0, 1]))) % 180
    cap = E67.mask_hydro(im)
    if cap is None:
        return None
    x, y, w, h = k["box"]; H, W = m.shape
    vung = np.zeros_like(m); vung[max(0, int(y - h)):min(H, int(y + 2 * h)), max(0, int(x - w)):min(W, int(x + 2 * w))] = True
    vung &= cap.astype(bool) & ~cv2.dilate(m.astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    a, b, c = (gx * gx)[vung].sum(), (gy * gy)[vung].sum(), (gx * gy)[vung].sum()
    if vung.sum() < 500:
        return None
    goc_soi = (float(np.degrees(0.5 * np.arctan2(2 * c, a - b))) + 90) % 180
    lech = abs(goc_vet - goc_soi) % 180; lech = min(lech, 180 - lech)
    return {"lop": k["lop"], "vet": k["vet"], "anh": Path(k["path"]).name, "goc_vet": goc_vet, "goc_soi": goc_soi, "lech": lech, "dai_rong": dai_rong}


def main():
    K = ds()
    with ProcessPoolExecutor(max_workers=8) as ex:
        R = [r for r in ex.map(do, K, chunksize=4) if r]
    (OUT / "goc_truc_vet.json").write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    dong = [f"\n## {datetime.now():%Y-%m-%d %H:%M} · Tin #1154 · GÓC TRỤC VẾT (mask chuyên gia Hydro) so hướng sợi tại chỗ",
            "Trục vết = PCA mask (chỉ vết dài / rộng ≥ 2); hướng sợi = tensor cấu trúc quanh vết (bỏ mask). Đơn vị = từng mask; cột vết = trung vị theo vết.\n",
            "| Lớp | mask (thuôn ≥ 2) | vết | góc chênh trung vị [p10 … p90] | > 10° | > 20° | trung vị theo vết |", "|---|---|---|---|---|---|---|"]
    for lop in sorted({r["lop"] for r in R}):
        L = [r for r in R if r["lop"] == lop and r["dai_rong"] >= 2]
        if not L:
            continue
        x = np.array([r["lech"] for r in L]); tv = defaultdict(list)
        for r in L:
            tv[r["vet"]].append(r["lech"])
        xv = np.array([np.median(v) for v in tv.values()])
        dong.append(f"| {lop} | {len(L)} / {sum(r['lop'] == lop for r in R)} | {len(tv)} | {np.median(x):.1f}° [{np.percentile(x, 10):.1f} … {np.percentile(x, 90):.1f}] | "
                    f"{100 * (x > 10).mean():.0f} % | {100 * (x > 20).mean():.0f} % | {np.median(xv):.1f}° |")
    S = [r for r in R if r["lop"] == "long scratch" and r["dai_rong"] >= 2]; tv = defaultdict(list)
    for r in S:
        tv[r["vet"]].append(r["lech"])
    dong.append("\nScratch Hydro theo vết (trung vị góc chênh · số mask): " + " · ".join(f"{v} {np.median(a):.0f}° ({len(a)})" for v, a in sorted(tv.items())))
    txt = "\n".join(dong) + "\n"; print(txt)
    with open(SO, "a", encoding="utf-8") as f:
        f.write(txt)


if __name__ == "__main__":
    main()
