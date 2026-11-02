"""SC-20261101-24: token trung bình / lượt gọi GPT của thử khô N1 (README ALN-EXP-017 §4.0, V0 — runs/ALN-EXP-017/dry/tom_tat_thu_kho.json)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
NHANH = ["M1 — GPT chọn lớp", "M2 — 12 thuộc tính"]
VAO, RA = [1631, 2380], [94, 265]
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"

fig, ax = plt.subplots(figsize=(7, 3.4), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = [1, 0]
ax.barh(y, VAO, color=XANH, height=0.55, edgecolor=NEN, linewidth=2, label="token vào (prompt + 2 ảnh)")
ax.barh(y, RA, left=VAO, color=CAM, height=0.55, edgecolor=NEN, linewidth=2, label="token ra (JSON trả lời)")
for yi, v, r in zip(y, VAO, RA):
    ax.text(v + r + 40, yi, f"{v:,} + {r}".replace(",", "."), va="center", fontsize=8, color=MAT)
ax.set_yticks(y, NHANH, fontsize=9, color=CHU)
ax.set_xlim(0, 3200)
ax.tick_params(axis="x", colors=MAT, labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
ax.set_xlabel("token trung bình / lượt gọi (5 lượt mỗi nhánh)", fontsize=8, color=MAT)
ax.set_title("N1 thử khô — 10 / 10 lượt hợp lệ schema, gpt-6.1-sol (V0)", fontsize=10, color=CHU, loc="left")
ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.28), ncol=2, labelcolor=CHU)
fig.tight_layout()
fig.savefig(HERE / "token_thu_kho.png", facecolor=NEN)
