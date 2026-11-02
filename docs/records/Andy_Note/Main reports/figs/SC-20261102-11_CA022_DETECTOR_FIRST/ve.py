"""SC-20261102-11 (CA-022): kế hoạch nguồn đề xuất theo CONS-028 F03 / F28 — nguồn chính là model nền (detector), GPT / Qwen là nguồn phụ.
Số: LVL Qwen zero-shot F1 0,07–0,09 (SRS dòng 53, V2) · LVL DINOv2 gọi tên top-1 0,427 (SRS-S1-005, V2) · ALN N1 GPT M1 top-1 macro 0,579 (EXP-017, V0) · model nền RF-DETR 7 lớp Hydro: chưa đo (EXP-004)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROWS = [("Qwen zero-shot tìm vết (LVL)", "F1 0,07–0,09 → FAIL", "đã thử — không dùng tìm vết (F06)", "#d64b2a"),
        ("DINOv2 gọi tên bằng ảnh mẫu (LVL)", "top-1 0,427 → dừng", "đã thử — dừng (LVL QĐ 157)", "#d64b2a"),
        ("GPT M1 gọi tên trên box chuyên gia (N1)", "top-1 0,579; crushed 10/29, bent 2/15", "nguồn PHỤ: gợi ý, người chốt", "#eb6834"),
        ("Model nền RF-DETR 7 lớp Hydro (F03)", "CHƯA ĐO — EXP-004", "nguồn CHÍNH theo kế hoạch → làm tiếp", "#2a78d6")]
CHU, NEN = "#0b0b0b", "#fcfcfb"
fig, ax = plt.subplots(figsize=(9.6, 3.2), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
ax.axis("off")
for i, (ten, so, vai, mau) in enumerate(ROWS):
    y = 1 - (i + 1) / (len(ROWS) + 1)
    ax.text(0.0, y, ten, fontsize=9, color=CHU, transform=ax.transAxes, va="center")
    ax.text(0.40, y, so, fontsize=9, color=CHU, transform=ax.transAxes, va="center")
    ax.text(0.72, y, vai, fontsize=9, color=mau, weight="bold", transform=ax.transAxes, va="center")
ax.set_title("CA-022 — nguồn đề xuất: đã thử gì, vai trò theo kế hoạch CONS-028 (số khác thước, không so trực tiếp)", fontsize=9.5, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "nguon_de_xuat.png", facecolor=NEN)
