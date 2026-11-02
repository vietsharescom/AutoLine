"""SC-20261101-28: cổng bước 2 · J01 Define class — tình trạng sau QĐ 82 (V0, pipeline_map cong bước 2 + FID-007 §4)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
MUC = [("FID-014 khai báo lớp — DONE v1.4 (M1 gọi tên chính)", True),
       ("ALN-126 chuẩn lớp có bằng chứng — DONE", True),
       ("N1 gọi tên Hydro (EXP-017) — DONE, FAIL → bỏ G5", True),
       ("FID-007 T1–T7 code + canary (ALN-043)", True),
       ("FID-007 T8 CVAT thật — ĐẠT", True),
       ("FID-007 T9 bảng mẫu — ĐẠT", True),
       ("FID-007 T10 bài kiểm — ĐẠT", True),
       ("ALN-131 REF-015 chuẩn 7 lớp có hình — APPROVED (QĐ 82)", True),
       ("FID-007 T11 pilot LineVue (ALN-044, dùng M1)", False)]
XONG, CON, MAT, CHU, NEN = "#008300", "#c3c2b7", "#52514e", "#0b0b0b", "#fcfcfb"

fig, ax = plt.subplots(figsize=(7.5, 3.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
for i, (ten, ok) in enumerate(MUC):
    y = len(MUC) - 1 - i
    ax.scatter([0], [y], s=110, color=XONG if ok else NEN, edgecolors=XONG if ok else CON, linewidths=2, zorder=3)
    ax.text(0, y, "✓" if ok else "", ha="center", va="center", fontsize=8, color=NEN, zorder=4)
    ax.text(0.35, y, ten + ("" if ok else "  — còn"), va="center", fontsize=8.5, color=CHU if ok else MAT)
ax.set_xlim(-0.4, 8)
ax.set_ylim(-0.7, len(MUC) - 0.3)
ax.axis("off")
ax.set_title(f"Cổng bước 2 · Define class — {sum(o for _, o in MUC)} / {len(MUC)} mục xong (V0)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "cong_buoc2.png", facecolor=NEN)
