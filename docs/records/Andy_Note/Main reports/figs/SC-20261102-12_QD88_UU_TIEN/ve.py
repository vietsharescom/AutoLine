"""SC-20261102-12 (QĐ 88): danh sách việc ưu tiên sau CONS-036 FINAL — theo pipeline_map dang_lam + backlog (V0, 2026-11-02)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROWS = [("1", "T11c 10 ảnh lặp + ≤ 5 ca khó → RPT-010 v1.0 → FID-007 DONE", "ALN-044 · CT-025", "Bước 2 — đóng cổng", "03/11"),
        ("2", "Kiểm mù luật crushed ↔ long scratch / broken (nhóm vết chưa xem)", "ALN-129", "Bước 2 — song song", "Andy ~1 giờ"),
        ("3", "Báo cáo nghiệm thu chuẩn hoá ảnh (T1–T9 + audit T6) → FID-003 DONE", "ALN-036", "Bước 3", "sau 1"),
        ("4", "Duyệt FID-001 v1.3 → mở cổng train (ALN-042)", "ALN-025", "chặn EXP-004", "Andy"),
        ("5", "Viết FID-011 model nền Hydro", "ALN-082", "Bước 3 → 5", "sau 3"),
        ("6", "EXP-004 RF-DETR 7 lớp Hydro 5-fold — NGUỒN CHÍNH, báo theo lớp", "ALN-051", "đợt 0 CONS-028", "sau 4–5"),
        ("—", "TẠM DỪNG: cải thiện GPT M1 (crop / prompt / anchor) = NOT_RUN", "QĐ 88", "M1 chỉ gợi ý", "—")]
CHU, MAT, NEN, XANH, CAM = "#0b0b0b", "#52514e", "#fcfcfb", "#2a78d6", "#eb6834"
fig, ax = plt.subplots(figsize=(11, 3.9), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
ax.axis("off")
for i, (so, viec, ma, buoc, khi) in enumerate(ROWS):
    y = 1 - (i + 1) / (len(ROWS) + 1)
    mau = CAM if so == "—" else XANH
    ax.text(0.00, y, so, fontsize=10, weight="bold", color=mau, transform=ax.transAxes, va="center")
    ax.text(0.03, y, viec, fontsize=9, color=CHU, transform=ax.transAxes, va="center")
    ax.text(0.66, y, ma, fontsize=8.5, color=MAT, transform=ax.transAxes, va="center")
    ax.text(0.79, y, buoc, fontsize=8.5, color=MAT, transform=ax.transAxes, va="center")
    ax.text(0.93, y, khi, fontsize=8.5, color=MAT, transform=ax.transAxes, va="center")
ax.set_title("Việc ưu tiên sau QĐ 88 — detector-first: đóng bước 2 → chuẩn hoá ảnh → model nền RF-DETR", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "uu_tien.png", facecolor=NEN)
