"""SC-20261102-03: QĐ 84 — khung bộ lớp linh động: 3 tầng + khuôn nhãn (sơ đồ, V0 = CONS-034 B01–B18)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
XANH, NHAT, XAM, CHU, MAT, NEN = "#2a78d6", "#dbe8f8", "#e6e5e0", "#0b0b0b", "#52514e", "#fcfcfb"
fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.axis("off")


def hop(x, y, w, h, chu, mau, net=XANH, size=8.5, dam=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=mau, ec=net, lw=1.2))
    ax.text(x + w / 2, y + h / 2, chu, ha="center", va="center", fontsize=size, color=CHU, weight="bold" if dam else "normal")


hop(0.2, 3.7, 4.4, 0.9, "Tầng 1 · gói tài sản\ncable/  (có)", NHAT, dam=True)
hop(5.0, 3.7, 4.4, 0.9, "boiler/ …  (sau — chuyên gia bên nhận)", XAM, net=MAT)
hop(0.2, 2.5, 4.4, 0.9, "Tầng 2 · danh mục lớp\n7 lớp Hydro, mã 1–7 (không đổi)", NHAT, dam=True)
hop(0.2, 1.3, 4.4, 0.9, "Tầng 3 · hồ sơ\nhydro7 (bật 7) · linevue_exploratory (thử)", NHAT, dam=True)
hop(5.0, 1.3, 4.4, 2.1, "Khuôn nhãn (dùng chung mọi gói)\nlớp · mức · hình học · trạng thái\n· thuộc tính tuỳ chọn\n\n5 trạng thái ngoài lớp:\nnot_defect (mẫu âm) · uncertain\nout_of_scope · other_defect · not_assessed", "#ffffff", size=8)
for y in (3.7, 2.5):
    ax.annotate("", xy=(2.4, y - 0.28), xytext=(2.4, y), arrowprops=dict(arrowstyle="->", color=MAT))
ax.text(0.2, 0.55, "Lõi dùng chung: chặn rò gold · phiên bản · CVAT · vòng tự gán nhãn · thước đo (phân tầng như lớp, B18)", fontsize=8, color=MAT)
ax.text(0.2, 0.15, "Nút “other” trên CVAT → uncertain / out_of_scope / other_defect — không train như một lớp", fontsize=8, color=MAT)
ax.set_title("QĐ 84 — bộ lớp linh động: Hydro giữ nguyên, đặt vào khung 3 tầng + khuôn nhãn (V0)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "khung_bo_lop.png", facecolor=NEN)