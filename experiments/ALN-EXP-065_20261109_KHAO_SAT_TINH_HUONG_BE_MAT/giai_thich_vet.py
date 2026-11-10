"""ALN-EXP-065 — giải thích 1 vết pixel_vet: phóng to ảnh gốc + nền trung vị + lệch ÷ độ nhám + mặt cắt ngang.

Chạy: python experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/giai_thich_vet.py F082 1
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pixel_vet as PV  # noqa: E402


def main(ma_f: str, so: int):
    k = json.loads((PV.OUT / f"{ma_f}.json").read_text(encoding="utf-8"))
    e = next(v for v in k["vet"] if v["id"] == so)
    c = PV.o_tu_ma(ma_f)
    soi = float(c["soi"])
    g = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB")).astype(np.float32).mean(2)
    cx, cy = e["tam_xy"]
    r = int(1.0 * soi)                               # cửa sổ 2 × 2 sợi quanh vết
    y0, x0 = int(cy) - r, int(cx) - r
    P = 60 + 2 * r
    gp = np.pad(g, P, mode="reflect")                # vết sát mép ảnh → đệm phản chiếu
    big = gp[y0 - 60 + P:y0 + 2 * r + 60 + P, x0 - 60 + P:x0 + 2 * r + 60 + P]
    nen_big = ndi.median_filter(big, size=max(5, int(0.5 * soi) | 1))
    w = slice(60, 60 + 2 * r)
    o, nen = big[w, w], nen_big[w, w]
    lech = o - nen
    z = lech / k["do_nham_mad"]
    hang = int(cy) - y0                              # mặt cắt ngang qua tâm vết
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 4, figsize=(16, 4.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.5]})
    ax[0].imshow(o, cmap="gray", vmin=0, vmax=255); ax[0].set_title(f"Ảnh gốc (xám) 2×2 sợi\nquanh vết {so}")
    ax[1].imshow(nen, cmap="gray", vmin=0, vmax=255); ax[1].set_title("Nền = trung vị cục bộ\n(cửa sổ 0,5 sợi ≈ 35 px)")
    im = ax[2].imshow(np.clip(z, -6, 6), cmap="RdBu", vmin=-6, vmax=6)
    ax[2].contour(z <= -PV.K_TOI, levels=[0.5], colors="k", linewidths=0.8)
    ax[2].set_title(f"(gốc − nền) ÷ độ nhám {k['do_nham_mad']}\nviền đen = ≤ −{PV.K_TOI} (bị tách)")
    fig.colorbar(im, ax=ax[2], fraction=0.05)
    from matplotlib.patches import Rectangle
    kn = max(5, int(0.5 * soi) | 1)                  # ô tính nền (35 px)
    for a in ax[:3]:
        a.axhline(hang, color="yellow", lw=0.8, ls="--"); a.set_xticks([]); a.set_yticks([])
        a.add_patch(Rectangle((r - kn / 2, hang - kn / 2), kn, kn, fill=False, ec="lime", lw=1.5))
    ax[0].set_xlabel(f"khung xem {2 * r}×{2 * r} px · ô xanh lá = ô tính nền {kn}×{kn} px", fontsize=8)
    xs = np.arange(o.shape[1])
    ax[3].plot(xs, o[hang], "k-", label="ảnh gốc")
    ax[3].plot(xs, nen[hang], "b--", label="nền (trung vị)")
    ax[3].fill_between(xs, nen[hang] - PV.K_TOI * k["do_nham_mad"], nen[hang] + PV.K_TOI * k["do_nham_mad"],
                       color="b", alpha=0.12, label=f"dải nhám bình thường ±{PV.K_TOI}×{k['do_nham_mad']}")
    ax[3].set_title("Mặt cắt ngang qua tâm vết (đường vàng)"); ax[3].set_xlabel("px"); ax[3].set_ylabel("độ sáng 0–255")
    ax[3].legend(fontsize=8); ax[3].grid(alpha=0.3)
    fig.suptitle(f"{ma_f} vết {so}: dài {e['dai_soi']} sợi ({e['dai_soi'] * soi:.0f} px) · rộng {e['rong_soi']} sợi "
                 f"({e['rong_soi'] * soi:.0f} px) · độ tối tương phản TB z = −{e['sau_tb']} (không phải mm) · "
                 f"box máy RF-DETR trùm vết: {'CÓ' if e['may_bat'] else 'KHÔNG'}", fontsize=10)
    fig.tight_layout()
    ra = HERE / "figs" / "pixel" / ma_f / f"giai_thich_vet_{so}.png"
    fig.savefig(ra, dpi=110)
    lo = int(np.argmin(o[hang]))
    print(json.dumps({"vet": so, "px_dai": round(e["dai_soi"] * soi), "px_rong": round(e["rong_soi"] * soi),
                      "sang_tai_vet": round(float(o[hang, lo]), 1), "nen_tai_vet": round(float(nen[hang, lo]), 1),
                      "chenh": round(float(o[hang, lo] - nen[hang, lo]), 1), "do_nham": k["do_nham_mad"],
                      "z_min": round(float(z[hang, lo]), 2), "hinh": str(ra)}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
