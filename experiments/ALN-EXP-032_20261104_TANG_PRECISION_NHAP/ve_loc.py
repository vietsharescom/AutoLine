"""Hình bước 2 (EXP-032): P @ 0,5 ↔ R @ 0,5 mọi cấu hình lọc, 2 seed kiểm chéo — đọc runs/ALN-EXP-032/loc_s0.json + loc_s1.json."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1] / "runs" / "ALN-EXP-032"
MAU = {"U2": "#0b0b0b", "(a)": "#7b2cbf", "(b)": "#4895ef", "(c)": "#2a9d55", "(b+c)": "#e9c46a", "(a+b+c)": "#f4a261", "(e)": "#d62828",
       "(d)": "#adb5bd", "(f)": "#adb5bd", "(c+f)": "#adb5bd", "(a+c+f)": "#adb5bd", "(a+c+d)": "#adb5bd",
       "(f')": "#0aa3a3", "(c+f')": "#005f73", "(a+c+f')": "#005f73"}
fig, axs = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
for ax, s in zip(axs, (0, 1)):
    kq = json.loads((RUNS / f"loc_s{s}.json").read_text(encoding="utf-8"))["cau_hinh"]
    for x in kq:
        k = x["ten"].split(" ")[0]
        ax.scatter(x["R05"], x["P05"], s=30 + 12 * x["box_anh"], color=MAU.get(k, "#999"), edgecolor="white", zorder=3)
        ax.annotate(f"{x['ten'].split(' (')[0] if k == 'U2' else x['ten']} · xoá {x['fp_xoa']}", (x["R05"], x["P05"]), fontsize=6.5,
                    xytext=(5, 2), textcoords="offset points")
    ax.set_title(f"RF-DETR kiểm chéo seed {s} — 23 ảnh pilot (CV-pilot, khám phá)", fontsize=9.5)
    ax.set_xlabel("R @ IoU 0,5")
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("P @ IoU 0,5")
fig.suptitle("EXP-032 bước 2 — lọc thuật toán: top 7 + giữ box GPT lặp ≥ 2/3 lượt (xanh đậm) bớt nhiều box phải xoá nhất (cỡ chấm = box / ảnh)", fontsize=10.5)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "loc_pr.png", dpi=130)
print("ok")
