"""SC-20261102-05: tổng kết phiên 11 — số đếm (V0: PROJECT_STATUS hàng đợi #497–#612, QĐ 78–84, test 746 → 848, git log)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DEM = [("Tin Andy", 116), ("Quyết định (QĐ 78–84)", 7), ("FID duyệt / DONE", 4), ("Thí nghiệm DONE (EXP-017)", 1),
       ("Tư vấn có trả lời (CONS-033 / 034)", 5), ("CA mới (CA-020)", 1), ("Commit", 4), ("Test thêm (746 → 848)", 102)]
XANH, MAT, CHU, NEN = "#2a78d6", "#52514e", "#0b0b0b", "#fcfcfb"
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = list(range(len(DEM)))[::-1]
ax.barh(y, [n for _, n in DEM], height=0.6, color=XANH, edgecolor=NEN, linewidth=2)
for v, (t, n) in zip(y, DEM):
    ax.text(n + 1, v, str(n), va="center", fontsize=8, color=MAT)
ax.set_yticks(y, [t for t, _ in DEM], fontsize=8.5, color=CHU)
ax.set_xscale("symlog", linthresh=10)
ax.set_xticks([])
for s in ("top", "right", "left", "bottom"):
    ax.spines[s].set_visible(False)
ax.set_title("Phiên 11 (01–02/11) — số đếm (V0; trục log)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "tong_ket.png", facecolor=NEN)