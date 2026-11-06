"""Hình SC-20261105-19 (QĐ 152): vết welded / bent trong các bộ nhãn LineVue hiện có (sau ALN-176) — vì sao cần 36 ảnh old_defect_folder.
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd152_lop_hiem.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
BO = ["pilot", "E2", "gold E3", "Q4", "L01"]
WELD = [1, 0, 3, 0, 0]   # sheet 9 DATASET_TABLE (V0); E3 / Q4 = số đã báo ở EXP-029 / RPT-021 (nhãn sau ALN-176)
BENT = [0, 0, 0, 0, 0]
fig, ax = plt.subplots(figsize=(7.5, 3.4))
x = range(len(BO))
ax.bar([i - 0.2 for i in x], WELD, 0.4, color="#59a14f", label="welded strand")
ax.bar([i + 0.2 for i in x], BENT, 0.4, color="#e15759", label="bent strand")
for i in x:
    ax.text(i - 0.2, WELD[i] + 0.05, str(WELD[i]), ha="center", fontsize=8)
    ax.text(i + 0.2, BENT[i] + 0.05, str(BENT[i]), ha="center", fontsize=8)
ax.set_xticks(list(x), BO)
ax.set_ylabel("số vết")
ax.set_ylim(0, 4)
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("LineVue: welded 4 vết · bent 0 vết trên 5 bộ nhãn → QĐ 152 đưa 36 ảnh old_defect_folder (Andy: phần lớn welded, C38 bent) vào học", fontsize=8.5)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-19_QD152"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "welded_bent_hien_co.png", dpi=130)
print("ok")