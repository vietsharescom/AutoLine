"""EXP-116 phụ (Andy Tin #1517, ảnh dán ô 35 / 36) — lát cắt độ sáng VUÔNG GÓC sợi qua box: 35 = lõm (scratch), 36 = nhô (mắt Andy).
Mô tả số liệu, không phải chạy thử nghiệm (README EXP-116 chưa duyệt). Ra: figs/lat_cat_o35_o36.png + in số.

  python experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG/lat_cat_o35_o36.py
"""
import csv
import json
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
RAW = ROOT / "data/raw/linevue"
O = {35: "Andy: LÕM (scratch)", 36: "Andy: NHÔ"}


def truc(g):
    gx = cv2.Sobel(g, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(g, cv2.CV_64F, 0, 1, ksize=3)
    return (0.5 * np.degrees(np.arctan2(2 * (gx * gy).sum(), (gx * gx).sum() - (gy * gy).sum())) + 90) % 180


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = {int(r["o"]): r for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    f, ax = plt.subplots(2, 2, figsize=(11, 7), gridspec_kw={"width_ratios": [1, 3]})
    for i, o in enumerate(O):
        r = rows[o]
        x, y, w, h = json.loads(r["box"])
        im = cv2.imread(str(RAW / r["anh"]))
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
        pad = int(max(w, h) * 0.3)
        X0, Y0 = int(max(0, x - pad)), int(max(0, y - pad))
        c = g[Y0:int(y + h + pad), X0:int(x + w + pad)]
        a = truc(c)                                            # trục sợi (độ, 0 = ngang)
        M = cv2.getRotationMatrix2D((c.shape[1] / 2, c.shape[0] / 2), a - 90, 1.0)   # xoay để sợi dọc
        rc = cv2.warpAffine(c, M, (c.shape[1], c.shape[0]), borderMode=cv2.BORDER_REFLECT)
        H = rc.shape[0]
        lat = rc[H // 3: 2 * H // 3].mean(0)                   # trung bình 1/3 giữa theo trục sợi
        ax[i, 0].imshow(rc, cmap="gray")
        ax[i, 0].axhline(H // 3, c="y", lw=0.8); ax[i, 0].axhline(2 * H // 3, c="y", lw=0.8)
        ax[i, 0].set_title(f"ô {o} · {r['id']} (xoay sợi dọc)", fontsize=9); ax[i, 0].axis("off")
        ax[i, 1].plot(lat, c="k")
        ax[i, 1].axhline(np.median(lat), c="gray", ls=":")
        ax[i, 1].set_title(f"ô {o} — {O[o]} · lát cắt ngang sợi (px →), trung vị nền chấm", fontsize=9)
        ax[i, 1].set_ylabel("độ sáng")
        print(o, r["id"], "trục", round(a, 1), "lat min/med/max", round(lat.min(), 1), round(np.median(lat), 1), round(lat.max(), 1))
    f.suptitle("Ô 35 (lõm) ↔ ô 36 (nhô) — lát cắt độ sáng vuông góc sợi qua vết (Andy Tin #1517)", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs/lat_cat_o35_o36.png", dpi=90)


if __name__ == "__main__":
    (HERE / "figs").mkdir(exist_ok=True)
    main()
