"""ALN-REF-015: anh mau chuan 7 lop — 2 box chuyen gia Hydro / lop, CHI tu nhom vet Andy DA xem (REF-011), khong dung nhom T01 / T03.
Chon bang seed 20261105, uu tien box khong cham lop khac, moi anh 2 nhom vet khac nhau. Chay: python docs/records/references/ALN-REF-015/tao_ref015.py"""
import collections
import json
import random
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RPT = ROOT / "docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG"
sys.path.insert(0, str(RPT))
from tao_bai_kiem_mu import X, cat, cham_nhau, doc, nhom_da_xem  # noqa: E402

SEED = 20261105
LOP = ("bent strand", "spaced strand", "broken strand", "welded strand", "deposit", "crushed", "long scratch")


def o(im, b, le, rong=340):
    a = cat(im, b, le)
    s = rong / max(a.shape[1], 1)
    return cv2.resize(a, (rong, max(1, int(a.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)


def main():
    cfg = yaml.safe_load((ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml").read_text(encoding="utf-8"))
    D = X.nap(cfg)
    da_xem = nhom_da_xem()
    loai = {d["nhom"] for f in ("bai_kiem_mu_T01/dap_an_T01.json", "bai_kiem_T03/dap_an_T03.json") for d in json.loads((RPT / f).read_text(encoding="utf-8"))["bai"]}
    theo_khung = collections.defaultdict(list)
    for b in D["boxes"]:
        theo_khung[b["khung"]].append(b)
    rng = random.Random(SEED)
    (HERE / "mau").mkdir(exist_ok=True)
    ghi = {}
    for lop in LOP:
        ds = collections.defaultdict(list)
        for b in D["boxes"]:
            if b["lop"] == lop and b["nhom"] in da_xem and b["nhom"] not in loai and b["bbox"][2] >= 12 and b["bbox"][3] >= 12:
                if not any(x["lop"] != lop and cham_nhau(x["bbox"], b["bbox"]) for x in theo_khung[b["khung"]]):
                    ds[b["nhom"]].append(b)
        nh = rng.sample(sorted(ds), min(2, len(ds)))
        hang = []
        ghi[lop] = []
        for g in nh:
            b = rng.choice(sorted(ds[g], key=lambda x: (x["khung"], x["bbox"])))
            im = doc(D["khung"][b["khung"]]["tep"])
            a, n = o(im, b["bbox"], 40), o(im, b["bbox"], 220)
            h = max(a.shape[0], n.shape[0])
            pad = lambda z: np.vstack([z, np.full((h - z.shape[0], z.shape[1], 3), 255, np.uint8)])  # noqa: E731
            hang.append(np.hstack([pad(a), np.full((h, 8, 3), 255, np.uint8), pad(n)]))
            ghi[lop].append({"nhom": g, "muc": b["muc"], "khung": b["khung"]})
        if not hang:
            continue                                         # welded: 17 / 17 nhom nam o T03 -> chi dung Figure 1, giu T03 sach
        img = np.vstack([np.vstack([x, np.full((10, x.shape[1], 3), 255, np.uint8)]) for x in hang])
        cv2.imwrite(str(HERE / "mau" / f"{lop.replace(' ', '_')}.png"), img)
    src = ROOT / "docs/records/references/Documents/hydro/Screenshot 2026-11-01 154008.png"
    shutil.copy(src, HERE / "mau" / "hydro_figure1.png")
    (HERE / "mau" / "mau.json").write_text(json.dumps({"seed": SEED, "mau": ghi}, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in ghi.items():
        print(k, v)


if __name__ == "__main__":
    main()
