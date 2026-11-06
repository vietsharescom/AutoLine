"""Hình SC-20261105-18 (QĐ 151): số vết theo lớp trước / sau ALN-176 — pilot (đếm tệp nhãn học, bỏ P17 / P19) · E3 / Q4 (suy từ số đổi ALN-176, không mở nhãn thước).
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd151_lop_sau_aln176.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
LOP = ["long scratch", "crushed", "deposit", "welded strand"]
MAU = ["#256abf", "#e15759", "#f28e2b", "#59a14f"]
SO = {  # (trước, sau) — trước: EXP-029 §2.1 / §4.0; sau: pilot V0 đếm tệp, E3 / Q4 V2 suy (crushed − số đổi)
    "pilot (học)": ([35, 32, 8, 1], [55, 12, 8, 1]),
    "gold E3": ([24, 26, 7, 3], [48, 2, 7, 3]),
    "Q4": ([22, 26, 7, 0], [48, 0, 7, 0]),
}
fig, axs = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
for ax, (ten, (tr, sa)) in zip(axs, SO.items()):
    for j, nhan in enumerate(("trước ALN-176", "sau ALN-176")):
        v = (tr, sa)[j]
        day = 0
        for k, (l, m) in enumerate(zip(LOP, MAU)):
            ax.bar(j, v[k], bottom=day, color=m, label=l if (ten == "pilot (học)" and j == 0) else None)
            if v[k] >= 5:
                ax.text(j, day + v[k] / 2, str(v[k]), ha="center", va="center", color="white", fontsize=8)
            day += v[k]
    ax.set_xticks([0, 1], ["trước", "sau"])
    ax.set_title(ten, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("số vết")
axs[0].legend(fontsize=7, frameon=False)
fig.suptitle("Sau ALN-176 long scratch chiếm 72–87 % vết → đường cơ sở 'luôn long scratch' rất mạnh (EXP-038 phải hơn nó)", fontsize=10)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-18_QD151"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "lop_truoc_sau_aln176.png", dpi=130)
print("ok")