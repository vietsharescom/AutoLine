"""SC-20261101-25: chi phí N1 — dự kiến vs trần QĐ 80 (giá V2 $2 / $10 mỗi 1 M token, chưa xác nhận; README ALN-EXP-017 §2.4)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
NHAN = ["dự kiến (2,84 M vào + 0,25 M ra)", "trần token +25 % (3,6 M + 0,32 M)", "trần USD — QĐ 80"]
USD = [8.2, 10.4, 11.0]
MAU = ["#2a78d6", "#86b6ef", "#52514e"]
MAT, CHU, NEN = "#52514e", "#0b0b0b", "#fcfcfb"

fig, ax = plt.subplots(figsize=(7, 2.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = [2, 1, 0]
ax.barh(y, USD, color=MAU, height=0.55, edgecolor=NEN, linewidth=2)
for yi, v in zip(y, USD):
    ax.text(v + 0.15, yi, f"{v:.1f} USD".replace(".", ","), va="center", fontsize=8, color=MAT)
ax.set_yticks(y, NHAN, fontsize=8.5, color=CHU)
ax.set_xlim(0, 13)
ax.tick_params(axis="x", colors=MAT, labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
ax.set_xlabel("USD (giá V2 bên thứ ba, chưa xác nhận)", fontsize=8, color=MAT)
ax.set_title("N1 lượt chính thức — 1.416 lượt gọi gpt-6.1-sol", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "chi_phi_n1.png", facecolor=NEN)
