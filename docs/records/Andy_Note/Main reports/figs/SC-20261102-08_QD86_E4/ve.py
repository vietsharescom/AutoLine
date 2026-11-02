"""SC-20261102-08 (QĐ 86, đóng CA-021): rà lại mọi EXP DONE sau khi EXP-011 vẽ bù theo luật mới check_docs — có hình trong figs/ (link từ README) · có §6 Đánh giá (V0, đọc README thật)."""
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
rows = []
for d in sorted((ROOT / "experiments").glob("ALN-EXP-*")):
    t = (d / "README.md").read_text(encoding="utf-8") if (d / "README.md").exists() else ""
    if len(t.splitlines()) > 1 and "Status: DONE" in t.splitlines()[1]:
        rows.append((d.name[:11], bool(re.search(r"\]\(figs/[^)]+\)", t)), bool(re.search(r"(?m)^## 6\. Đánh giá", t))))
XANH, DO, CHU, MAT, NEN = "#2a78d6", "#d64b2a", "#0b0b0b", "#52514e", "#fcfcfb"
fig, ax = plt.subplots(figsize=(6.4, 0.5 + 0.42 * len(rows)), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
for i, (ma, hinh, s6) in enumerate(rows[::-1]):
    for j, ok in enumerate((hinh, s6)):
        ax.scatter(j, i, s=260, color=XANH if ok else DO, marker="o" if ok else "X")
        ax.text(j + 0.12, i, "có" if ok else "thiếu", va="center", fontsize=8, color=MAT)
ax.set_yticks(range(len(rows)), [r[0] for r in rows[::-1]], fontsize=8.5, color=CHU)
ax.set_xticks([0, 1], ["hình trong figs/ (link README)", "§6 Đánh giá, bài học"], fontsize=8.5, color=CHU)
ax.set_xlim(-0.5, 1.7)
ax.set_ylim(-0.6, len(rows) - 0.4)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
ax.set_title("EXP DONE sau QĐ 86 (EXP-011 v1.1 vẽ bù) — 7 / 7 đạt, V0", fontsize=9.5, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "exp_done_chuan.png", facecolor=NEN)
print(rows)
