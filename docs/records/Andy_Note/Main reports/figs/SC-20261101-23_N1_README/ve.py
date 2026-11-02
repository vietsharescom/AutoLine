"""SC-20261101-23: số đơn vị N1 (nhóm vết, lớp) theo lớp, tách đã xem / không xem khi Andy đặt luật — số V0 README ALN-EXP-017 §2.1."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
LOP = ["spaced strand", "deposit", "broken strand", "crushed", "long scratch", "welded strand", "bent strand"]
CHUA = [54, 27, 17, 17, 15, 3, 8]
DA = [27, 12, 14, 12, 9, 14, 7]
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"

fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = list(range(len(LOP)))[::-1]
ax.barh(y, CHUA, color=XANH, height=0.6, edgecolor=NEN, linewidth=2, label="không xem khi đặt luật (141; có 38 nhóm T01 xem sau)")
ax.barh(y, DA, left=CHUA, color=CAM, height=0.6, edgecolor=NEN, linewidth=2, label="đã xem khi đặt luật — 67 nhóm REF-011 / ca khó (95)")
for yi, c, d in zip(y, CHUA, DA):
    ax.text(c + d + 1, yi, f"{c + d}  ({c} / {d})", va="center", fontsize=8, color=MAT)
ax.set_yticks(y, LOP, fontsize=9, color=CHU)
ax.set_xlim(0, 100)
ax.tick_params(axis="x", colors=MAT, labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
ax.set_xlabel("số đơn vị (nhóm vết, lớp)", fontsize=8, color=MAT)
ax.set_title("N1 — 236 đơn vị gọi tên trên Hydro theo lớp (V0)", fontsize=10, color=CHU, loc="left")
ax.legend(frameon=False, fontsize=8, loc="lower right", labelcolor=CHU)
fig.tight_layout()
fig.savefig(HERE / "don_vi_n1.png", facecolor=NEN)
