"""SC-20261102-04 (b): phân bố lớp — box chuyên gia Hydro (3.864, REF-013 §4, V0) vs box Andy vẽ mù pilot LineVue (82, T11 vòng 1, V0)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
LOP = ["spaced strand", "deposit", "broken strand", "long scratch", "crushed", "welded strand", "bent strand"]
HY = {"broken strand": 580, "welded strand": 288, "bent strand": 163, "long scratch": 515, "crushed": 399, "spaced strand": 1309, "deposit": 610}
LV = {"long scratch": 39, "crushed": 33, "deposit": 9, "welded strand": 1}
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"
th, tl = sum(HY.values()), sum(LV.values())
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = list(range(len(LOP)))[::-1]
h = 0.38
a = [HY[l] / th for l in LOP]
b = [LV.get(l, 0) / tl for l in LOP]
ax.barh([v + h / 2 for v in y], a, height=h, color=XANH, edgecolor=NEN, linewidth=2, label=f"Hydro — box chuyên gia (n = {th:,})".replace(",", "."))
ax.barh([v - h / 2 for v in y], b, height=h, color=CAM, edgecolor=NEN, linewidth=2, label=f"LineVue pilot — box Andy vẽ mù (n = {tl})")
for v, p, q in zip(y, a, b):
    ax.text(p + 0.005, v + h / 2, f"{p:.0%}", va="center", fontsize=7.5, color=MAT)
    ax.text(q + 0.005, v - h / 2, f"{q:.0%}", va="center", fontsize=7.5, color=MAT)
ax.set_yticks(y, LOP, fontsize=8.5, color=CHU)
ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
ax.tick_params(axis="x", colors=MAT, labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
ax.set_title("Hydro vs LineVue: hai phân bố lớp gần như ngược nhau (V0; LineVue = pilot 25 ảnh)", fontsize=9.5, color=CHU, loc="left")
ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.12), ncol=2, labelcolor=CHU)
fig.tight_layout()
fig.savefig(HERE / "phan_bo_hydro_linevue.png", facecolor=NEN)