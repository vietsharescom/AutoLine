"""ALN-RPT-022 §1 S2 / S3 / S5: bề rộng vết long scratch (FWHM mặt cắt độ sáng, pilot b3, box thẳng) so với ô mask SAM 3.
Chỉ đọc nhãn pilot khoá b3 (không gold E3, không Q4). Ghi figs/ cạnh tệp + bản sao vào sổ cái figs/SC-20261104-21_MASK/.

    python docs/records/reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/make_fig.py
"""
import json
import shutil
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
O_FULL = 1920 / 288                                     # S2: ô mask thô 288 → px ngang ảnh gốc (cả ảnh ép méo 1.008²)
O_CROP = {256: 256 / 288, 512: 512 / 288}               # S3: crop vuông S px


def do_rong():
    ds = {a["ma"]: a for a in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    lab = json.loads((ROOT / "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json").read_text(encoding="utf-8"))["anh"]
    w_vet, w_box = [], []
    for ma, v in lab.items():
        if ma in ("P17", "P19"):                         # QĐ 114
            continue
        im = np.asarray(Image.open(ROOT / "data/raw/linevue" / ds[ma]["path"]).convert("L"), float)
        for b in v["box"]:
            if b["lop"] != "long scratch" or b.get("obb"):
                continue
            x, y, w, h = (int(round(t)) for t in b["bbox"])
            if h < 3 * w:
                continue
            prof = im[y:y + h, max(0, x - w):x + 2 * w].mean(0)
            seg = (prof - np.median(prof))[w:2 * w]
            k = int(np.argmax(np.abs(seg)))
            if abs(seg[k]) < 3:
                continue
            nua = np.abs(seg) >= abs(seg[k]) / 2
            l = r = k
            while l > 0 and nua[l - 1] and np.sign(seg[l - 1]) == np.sign(seg[k]):
                l -= 1
            while r < len(seg) - 1 and nua[r + 1] and np.sign(seg[r + 1]) == np.sign(seg[k]):
                r += 1
            w_vet.append(r - l + 1)
            w_box.append(w)
    return np.array(w_vet), np.array(w_box)


def main():
    wv, wb = do_rong()
    fig, ax = plt.subplots(figsize=(8.4, 3.8), dpi=150)
    bins = np.arange(0, 41, 1)
    ax.hist(wb, bins=bins, color="#cde2fb", edgecolor="white", linewidth=1, label=f"box width (n={len(wb)})")
    ax.hist(wv, bins=bins, color="#2a78d6", edgecolor="white", linewidth=1, label=f"scratch width, FWHM (n={len(wv)})")
    ax.axvline(O_FULL, color="#eb6834", linewidth=2)
    ax.text(O_FULL + 0.4, ax.get_ylim()[1] * 0.9, f"SAM 3 mask cell, full image: {O_FULL:.2f} px", color="#0b0b0b", fontsize=8)
    for c in O_CROP.values():
        ax.axvline(c, color="#52514e", linewidth=1, linestyle="--")
    ax.text(9, ax.get_ylim()[1] * 0.65, "dashed: mask cell if SAM 3 runs on a square crop\n"
            + " · ".join(f"crop {s} px → {c:.2f} px" for s, c in O_CROP.items()), color="#52514e", fontsize=8)
    ax.set_xlabel("horizontal width in original pixels (cable runs vertically)", fontsize=9, color="#52514e")
    ax.set_ylabel("boxes", fontsize=9, color="#52514e")
    ax.set_title(f"Long scratch is narrower than one SAM 3 mask cell: {int((wv < O_FULL).sum())} / {len(wv)} marks (pilot, V1)",
                 fontsize=10, loc="left", color="#0b0b0b")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    fig.tight_layout()
    out = HERE / "figs" / "f1_be_rong_vet_vs_o_mask.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out)
    so = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261104-21_MASK"
    so.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(out, so / out.name)
    print(f"n={len(wv)} FWHM p50 {np.median(wv):.1f} · < ô {int((wv < O_FULL).sum())} · {out}")


if __name__ == "__main__":
    main()
