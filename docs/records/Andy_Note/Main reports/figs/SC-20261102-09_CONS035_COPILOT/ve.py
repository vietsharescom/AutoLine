"""SC-20261102-09: Copilot trả lời phiếu CONS-035 — đánh giá A–G (đọc tay từ nguyên văn ALN-CONS-035/copilot_20261102.md §2, V0)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROWS = [("A", "M1 chỉ là gợi ý, người chốt", "ĐỒNG Ý"),
        ("B", "thứ tự cải thiện M1", "SỬA NHẸ"),
        ("C", "chưa đo not_defect trên 8 vùng", "ĐỒNG Ý"),
        ("D", "thiết kế T11c (10 ảnh)", "SỬA"),
        ("E", "số đo luôn gắn hồ sơ", "ĐỒNG Ý MẠNH"),
        ("F", "N1-local (VLM local)", "ĐỒNG Ý"),
        ("G", "ranh giới lõi / gói ngành", "ĐỒNG Ý MẠNH")]
MAU = {"ĐỒNG Ý MẠNH": "#1a5fb4", "ĐỒNG Ý": "#2a78d6", "SỬA NHẸ": "#eb6834", "SỬA": "#d64b2a"}
CHU, NEN = "#0b0b0b", "#fcfcfb"
fig, ax = plt.subplots(figsize=(7.4, 3.4), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
ax.axis("off")
for i, (ma, ten, kq) in enumerate(ROWS):
    y = 1 - (i + 1) / (len(ROWS) + 1)
    ax.text(0.02, y, ma, fontsize=10, weight="bold", color=CHU, transform=ax.transAxes, va="center")
    ax.text(0.08, y, ten, fontsize=9.5, color=CHU, transform=ax.transAxes, va="center")
    ax.text(0.70, y, kq, fontsize=9.5, weight="bold", color=MAU[kq], transform=ax.transAxes, va="center")
ax.set_title("Copilot về đề xuất A–G của phiếu CONS-035 (1 / ? nguồn, V0)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "copilot_a_g.png", facecolor=NEN)
