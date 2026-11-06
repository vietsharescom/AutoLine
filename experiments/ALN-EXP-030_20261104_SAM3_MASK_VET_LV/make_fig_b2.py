"""Hình b2 (README §5): R @ IoU 0,5 (box thẳng, QĐ 142) theo nhánh, pilot (chọn g / D trên đây — lạc quan) và Q4 (không thiên lệch),
KTC 95 % bootstrap theo lượt quay. "gộp" = chẩn đoán sau chấm (box gộp g 0,5 không co) — số điểm, không KTC.
    python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_b2.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
k = json.loads((ROOT / "runs/ALN-EXP-030/b2/ket_qua.json").read_text(encoding="utf-8"))
GOP = {"pilot": 0.382, "q4": 0.127}          # chẩn đoán sau chấm (README §5 nhật ký)
NH = [("A", "A nháp thô"), ("gop", "gộp g 0,5"), ("B", "B gộp + co"), ("C", "C SAM cả ảnh"), ("D", "D SAM crop B S256 k2"), ("E", "E loang")]
MAU = {"A": "#4e79a7", "gop": "#9c9c9c", "B": "#9c9c9c", "C": "#f28e2b", "D": "#e15759", "E": "#59a14f"}
fig, axs = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for ax, th, ten in ((axs[0], "pilot", "Pilot 76 vết (g / D chọn ở đây — lạc quan)"), (axs[1], "q4", "Q4 55 vết (đọc một lượt — không thiên lệch)")):
    for i, (n, nhan) in enumerate(NH):
        if n == "gop":
            ax.bar(i, GOP[th], color=MAU[n], alpha=0.5, hatch="//")
            ax.text(i, GOP[th] + 0.01, f"{GOP[th]:.2f}", ha="center", fontsize=8)
            continue
        x = k[th][n]
        lo, hi = x["R05_ktc"]
        ax.bar(i, x["R05"], color=MAU[n])
        ax.errorbar(i, x["R05"], yerr=[[x["R05"] - lo], [hi - x["R05"]]], color="#333", capsize=3, lw=1)
        ax.text(i + 0.12, x["R05"] + 0.01, f"{x['R05']:.2f}", ha="left", fontsize=8)
    ax.set_xticks(range(len(NH)), [x[1] for x in NH], rotation=30, ha="right", fontsize=8)
    ax.set_title(ten, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("R @ IoU 0,5 (box thẳng)")
fig.suptitle("EXP-030 b2 — mọi bước làm box gọn hơn (gộp · co · SAM · loang) đều KHÔNG hơn nháp thô A so với box Andy vẽ", fontsize=10)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "b2_R05_nhanh.png", dpi=130)
print("ok")
