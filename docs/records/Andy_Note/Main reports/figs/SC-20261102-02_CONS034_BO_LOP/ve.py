"""SC-20261102-02: CONS-034 — mức đồng thuận 3 nguồn (Claude · Copilot · GPT) trên 15 điểm so sánh §3 (V0 — đếm từ bảng §3)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DEM = [("3 / 3 nguồn đồng ý", 5), ("2 / 3 — nhận", 4), ("khác nhau — chọn phương án gộp", 6)]
XANH, XAM2, XAM, MAT, CHU, NEN = "#2a78d6", "#8fb6e8", "#c3c2b7", "#52514e", "#0b0b0b", "#fcfcfb"
fig, ax = plt.subplots(figsize=(7.5, 2.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = [2, 1, 0]
ax.barh(y, [n for _, n in DEM], height=0.55, color=[XANH, XAM2, XAM], edgecolor=NEN, linewidth=2)
for v, (t, n) in zip(y, DEM):
    ax.text(n + 0.1, v, str(n), va="center", fontsize=8.5, color=MAT)
ax.set_yticks(y, [t for t, _ in DEM], fontsize=8.5, color=CHU)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.tick_params(axis="x", colors=MAT, labelsize=8)
ax.set_xlim(0, 8.5)
ax.set_xlabel("số điểm so sánh (§3 CONS-034) → bảng chốt B01–B14", fontsize=8, color=MAT)
ax.set_title("CONS-034 bộ lớp linh động — 3 nguồn cùng hướng, khác ở chi tiết (V0)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "dong_thuan.png", facecolor=NEN)