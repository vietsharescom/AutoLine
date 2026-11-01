"""ALN-RPT-009 §4 (QĐ 72 tieu chi, Andy #481): tap T03 de dong H-02 / H-03 v2 bang NGUOI AP KHAC Andy (Claude — "AI ap luat").
Don vi (nhom vet, lop): MOI nhom welded (17) + 10 deposit + 10 spaced theo seed 20261104; moi don vi 1 box (uu tien khong cham lop khac).
Anh ghep 4 cau / tam, ten trung tinh T03-01..; dap an ghi tep + sha, KHONG in ra man hinh. Da co dap an -> dung, khong tao lai.
Chay: python docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/tao_bai_kiem_T03.py"""
import collections
import hashlib
import json
import random

import cv2
import numpy as np
import yaml

from tao_bai_kiem_mu import HERE, ROOT, X, cat, cham_nhau, doc

SEED = 20261104
LOP = {"welded strand": None, "deposit": 10, "spaced strand": 10}
OUT = HERE / "bai_kiem_T03"
DAP = OUT / "dap_an_T03.json"


def o(im, b, le, rong=360):
    a = cat(im, b, le)
    s = rong / max(a.shape[1], 1)
    return cv2.resize(a, (rong, max(1, int(a.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)


def main():
    if DAP.exists():
        raise SystemExit(f"{DAP} da co — T03 da khoa")
    cfg = yaml.safe_load((ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml").read_text(encoding="utf-8"))
    D = X.nap(cfg)
    theo_khung = collections.defaultdict(list)
    for b in D["boxes"]:
        theo_khung[b["khung"]].append(b)
    don_vi = collections.defaultdict(list)
    for b in D["boxes"]:
        if b["lop"] in LOP and b["bbox"][2] >= 8 and b["bbox"][3] >= 8:
            don_vi[(b["nhom"], b["lop"])].append(b)
    rng = random.Random(SEED)
    bai = []
    for lop, n in LOP.items():
        ds = sorted(k for k in don_vi if k[1] == lop)
        for k in sorted(ds if n is None else rng.sample(ds, min(n, len(ds)))):
            bs = sorted(don_vi[k], key=lambda b: (b["khung"], b["bbox"]))
            sach = [b for b in bs if not any(x["lop"] != b["lop"] and cham_nhau(x["bbox"], b["bbox"]) for x in theo_khung[b["khung"]])]
            b = rng.choice(sach or bs)
            chong = sorted({x["lop"] for x in theo_khung[b["khung"]] if x["lop"] != b["lop"] and cham_nhau(x["bbox"], b["bbox"])})
            bai.append(dict(b, da_nhan=chong))
    rng.shuffle(bai)
    OUT.mkdir(parents=True, exist_ok=False)
    dap, o_hinh = [], []
    for i, b in enumerate(bai):
        im = doc(D["khung"][b["khung"]]["tep"])
        ma = f"T03-{i + 1:02d}"
        h = np.hstack([o(im, b["bbox"], 40), o(im, b["bbox"], 220)][:1])
        n = o(im, b["bbox"], 220)
        hh = max(h.shape[0], n.shape[0])
        pad = lambda a: np.vstack([a, np.full((hh - a.shape[0], a.shape[1], 3), 255, np.uint8)])  # noqa: E731
        row = np.hstack([pad(h), np.full((hh, 10, 3), 255, np.uint8), pad(n)])
        bar = np.full((28, row.shape[1], 3), 255, np.uint8)
        cv2.putText(bar, ma, (6, 21), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 200), 2)
        o_hinh.append(np.vstack([bar, row]))
        dap.append({"ma": ma, "nhom": b["nhom"], "lop": b["lop"], "muc": b["muc"], "khung": b["khung"], "bbox": b["bbox"], "da_nhan": b["da_nhan"]})
    for t in range(0, len(o_hinh), 4):
        grp = o_hinh[t:t + 4]
        w = max(a.shape[1] for a in grp)
        grp = [np.hstack([a, np.full((a.shape[0], w - a.shape[1], 3), 255, np.uint8)]) for a in grp]
        cv2.imwrite(str(OUT / f"tam_{t // 4 + 1:02d}.png"), np.vstack(grp))
    DAP.write_text(json.dumps({"ma": "T03", "seed": SEED, "lop": {k: v for k, v in LOP.items()}, "bai": dap}, ensure_ascii=False, indent=0), encoding="utf-8")
    print("T03:", len(bai), "cau ·", len(range(0, len(o_hinh), 4)), "tam anh · sha dap an", hashlib.sha256(DAP.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
