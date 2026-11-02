"""Hinh SC-20261102-19: so lieu nguon nhap zero-shot tren LineVue da co (LVL) — ly do chay E1.
Nguon so (chi doc, khong chay lai): LVL-EXP-038 README §5 (50 anh, 188 vet, nhan Andy) · LVL-EXP-040 README §5.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).with_name("nguon_nhap_linevue.png")
NGUON = [  # (ten, F1, nguon)
    ("GPT cắt dải cáp ×2", 0.44, "LVL-EXP-038"),
    ("GPT nguyên khung", 0.26, "LVL-EXP-038"),
    ("Qwen3-VL 4B", 0.07, "LVL-EXP-038"),
    ("Qwen 4B + SAM 3 cả chuỗi", 0.013, "LVL-EXP-040"),
]
SERIES, SURFACE, INK, MUTED, GRID = "#2a78d6", "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"

fig, ax = plt.subplots(figsize=(8.2, 3.6), dpi=150)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)
y = range(len(NGUON))[::-1]
ax.barh(list(y), [n[1] for n in NGUON], height=0.5, color=SERIES)
for yi, (ten, f1, src) in zip(y, NGUON):
    ax.text(f1 + 0.008, yi, f"{f1:.2f}".replace(".", ",") + f"  ({src})", va="center", fontsize=9, color=INK)
ax.set_yticks(list(y))
ax.set_yticklabels([n[0] for n in NGUON], fontsize=9.5, color=INK)
ax.set_xlim(0, 0.62)
ax.set_xlabel("F1 mức vết trên LineVue (nhãn Andy — thước vận hành, không phải expert gold)", fontsize=9, color=MUTED)
ax.xaxis.grid(True, color=GRID, linewidth=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(colors=MUTED, length=0)
ax.set_title("Nguồn nháp zero-shot đã đo trên LineVue (LVL) — chưa nguồn nào đủ làm detector",
             fontsize=10.5, color=INK, loc="left")
fig.text(0.01, 0.01, "Model RF-DETR học trên Hydro dùng thẳng: 125 / 137 box ngoài cáp, 0 ứng viên giữ (LVL-EXP-038) — không có F1.",
         fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(OUT, facecolor=SURFACE)
print(OUT)
