"""Góc trục vết so với hướng sợi — LineVue (Andy Tin #2510 · ALN-RPT-055 B1). Cùng thuật toán scripts/goc_truc_vet.py (Hydro, ALN-278):
- Trục vết = PCA điểm mask vết (runs/ALN-EXP-140/mask_v5/<ma>.npz, nhãn = chỉ số vết toàn cục + 1, như stage1_trang.py).
- Hướng sợi tại chỗ = tensor cấu trúc (Sobel, σ 1,5) trên vùng box nới ×1 ∩ dải cáp, bỏ mask vết nở 5 px; hướng sợi = hướng gradient + 90°.
- Góc chênh 0…90° (mod 180). `dai_rong` = √(λ1/λ2); góc chỉ dùng khi dai_rong ≥ 2 (vết đủ thuôn), như Hydro.
Chỉ phân tích lại (0 USD); không đổi YAML / ngưỡng.
    python scripts/goc_truc_linevue.py   → runs/STAGE1/khao_sat_xuoc/goc_truc_linevue.json
"""
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
KHO = ROOT / "data/raw/linevue"
VF = ROOT / "runs/ALN-EXP-140/vet_full.json"
MD = ROOT / "runs/ALN-EXP-140/mask_v5"
CAP = ROOT / "runs/STAGE1/lo_X140F/dai_cap/mask"
NHAP = ROOT / "runs/STAGE1/lo_X140F/nhap.json"
OUT = ROOT / "runs/STAGE1/khao_sat_xuoc/goc_truc_linevue.json"


def goc_mot_vet(m, box, cap, gx, gy):
    ys, xs = np.nonzero(m)
    if len(xs) < 20:
        return None
    P = np.c_[xs, ys].astype(float)
    P -= P.mean(0)
    ev, evec = np.linalg.eigh(np.cov(P.T))
    dai_rong = float(np.sqrt(ev[1] / max(ev[0], 1e-9)))
    goc_vet = float(np.degrees(np.arctan2(evec[1, 1], evec[0, 1]))) % 180
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    H, W = m.shape
    vung = np.zeros_like(m)
    vung[max(0, int(y0 - h)):min(H, int(y1 + h)), max(0, int(x0 - w)):min(W, int(x1 + w))] = True
    vung &= cap & ~cv2.dilate(m.astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)
    if vung.sum() < 500:
        return None
    a, b, c = (gx * gx)[vung].sum(), (gy * gy)[vung].sum(), (gx * gy)[vung].sum()
    goc_soi = (float(np.degrees(0.5 * np.arctan2(2 * c, a - b))) + 90) % 180
    lech = abs(goc_vet - goc_soi) % 180
    return {"goc_vet": goc_vet, "goc_soi": goc_soi, "lech": min(lech, 180 - lech), "dai_rong": dai_rong}


def mot_anh(job):
    ma, path, vets, boxes = job
    z = MD / f"{ma}.npz"
    im = cv2.imread(str(KHO / path))
    if not z.exists() or im is None:
        return []
    nhan = np.load(z)["nhan"]
    q = CAP / f"{ma}.png"
    cap = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones(nhan.shape, bool)
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    out = []
    for gid, box_id, lop in vets:
        bi = int(box_id.rsplit("#", 1)[1])
        if bi >= len(boxes):
            continue
        r = goc_mot_vet(nhan == gid, boxes[bi], cap, gx, gy)
        if r:
            out.append({"gid": gid, "ma": ma, "box": box_id, "lop": lop, **r})
    return out


def main():
    vf = json.loads(VF.read_text(encoding="utf-8"))
    ds = {a["ma"]: a for a in json.loads((ROOT / "runs/STAGE1/lo_X140F/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    BOX = defaultdict(list)
    for b in json.loads(NHAP.read_text(encoding="utf-8"))["box"]:
        BOX[b["frame"]].append(b["points"])
    theo = defaultdict(list)
    for k, r in enumerate(vf["vet"]):
        theo[r["ma"]].append((k + 1, r["box"], r.get("lop")))
    jobs = [(ma, ds[ma]["path"], v, BOX.get(ma, [])) for ma, v in theo.items() if ma in ds]
    with ProcessPoolExecutor(max_workers=8) as ex:
        R = [x for L in ex.map(mot_anh, jobs, chunksize=4) for x in L]
    OUT.write_text(json.dumps({"nguon": str(VF.relative_to(ROOT)), "vet_sha256": vf.get("do_sha256"), "n": len(R), "vet": R},
                              ensure_ascii=False), encoding="utf-8")
    print(OUT, len(R), "/", len(vf["vet"]), "vết")


if __name__ == "__main__":
    sys.exit(main())
