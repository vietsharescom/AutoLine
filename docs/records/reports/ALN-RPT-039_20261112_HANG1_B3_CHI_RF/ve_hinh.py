"""ALN-RPT-039 — vẽ 2 hình: (1) vị trí B3 chỉ RF trong lưu đồ James · (2) chuỗi luật B3 chỉ RF + số vết còn lại (EXP-092 / 046A)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
(HERE / "figs").mkdir(exist_ok=True)


def hop(ax, x, y, w, h, chu, mau, co=10, dam=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04", fc=mau, ec="k", lw=1.6 if dam else 1))
    ax.text(x + w / 2, y + h / 2, chu, ha="center", va="center", fontsize=co, weight="bold" if dam else None)


def mui(ax, a, b, chu=""):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", lw=1.5))
    if chu:
        ax.text((a[0] + b[0]) / 2 + 0.05, (a[1] + b[1]) / 2 + 0.12, chu, fontsize=8, ha="center")


# 1. lưu đồ James + vị trí B3 chỉ RF
f, ax = plt.subplots(figsize=(15, 6.2))
ax.axis("off")
ax.set_xlim(0, 15)
ax.set_ylim(-0.4, 6.2)
ax.text(0.2, 5.85, "COLD START (slide 1 James) — lô đầu, chưa có nhãn", fontsize=11, weight="bold", color="#8a5a00")
hop(ax, 0.2, 4.5, 2.0, 0.9, "Ảnh mới\n(lô 1)", "#eeeeee")
hop(ax, 2.8, 4.5, 2.4, 0.9, "GPT zero-shot\n(VLM, không cần train)", "#f8cbad")
hop(ax, 5.8, 4.5, 2.2, 0.9, "Người sửa nháp\n(CVAT)", "#ffe699")
hop(ax, 8.6, 4.5, 2.2, 0.9, "Nhãn lô 1", "#e2efda")
hop(ax, 11.4, 4.5, 2.8, 0.9, "Train / tinh chỉnh RF-DETR\n(khởi tạo Hydro 1 lớp)", "#bdd7ee")
for a, b in (((2.2, 4.95), (2.8, 4.95)), ((5.2, 4.95), (5.8, 4.95)), ((8.0, 4.95), (8.6, 4.95)), ((10.8, 4.95), (11.4, 4.95))):
    mui(ax, a, b)
hop(ax, 11.6, 3.0, 2.4, 0.9, "Good enough?\n(chấm trên gold)", "#fff2cc", dam=True)
mui(ax, (12.8, 4.5), (12.8, 3.9))
ax.text(0.2, 2.45, "STAGE 1 / 2 (slide 2–3 James) — RF đã good enough → HẠNG 1: B3 CHỈ RF (GPT tắt)", fontsize=11, weight="bold", color="#1f4e79")
hop(ax, 0.2, 0.9, 1.6, 0.9, "Ảnh mới\n(lô 2, 3 …)", "#eeeeee")
hop(ax, 2.3, 0.9, 2.3, 0.9, "RF-DETR\n(cắt ô dải cáp)", "#bdd7ee", dam=True)
hop(ax, 5.1, 0.9, 3.1, 0.9, "Luật B3: ngưỡng 0,3 · NMS IoU 0,5\n· top-7 · dải cáp · gộp vết dài", "#c5e0b4", co=9, dam=True)
hop(ax, 8.7, 0.9, 2.0, 0.9, "Người sửa nháp\n(CVAT)", "#ffe699")
hop(ax, 11.2, 0.9, 1.6, 0.9, "Nhãn mới", "#e2efda")
for a, b in (((1.8, 1.35), (2.3, 1.35)), ((4.6, 1.35), (5.1, 1.35)), ((8.2, 1.35), (8.7, 1.35)), ((10.7, 1.35), (11.2, 1.35))):
    mui(ax, a, b)
mui(ax, (12.8, 3.0), (12.8, 1.8), "CÓ")
ax.annotate("", (3.45, 0.9), (12.0, 0.9), arrowprops=dict(arrowstyle="->", lw=1.2, connectionstyle="arc3,rad=-0.12", ls="--"))
ax.text(7.7, -0.3, "train tiếp RF bằng nhãn mới (vòng lặp)", fontsize=8, ha="center")
ax.text(13.1, 2.3, "KHÔNG → thêm nhãn,\ntrain lại", fontsize=8)
f.suptitle("ALN-RPT-039 — Vị trí Hạng 1 (B3 chỉ RF) trong lưu đồ James: GPT chỉ ở cold start, Stage 1 / 2 chỉ RF + luật B3", fontsize=12)
f.tight_layout()
f.savefig(HERE / "figs" / "luu_do_b3_chi_rf.png", dpi=80)
plt.close(f)

# 2. kết quả EXP-092
k = json.loads((ROOT / "experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/ket_qua.json").read_text(encoding="utf-8"))
ten = {"a_B0": "B0 hiện hành\n(GPT ∪ RF, IoMin)", "b_chi_RF": "chỉ RF\n(IoMin)", "c_B3": "B3\nGPT + RF", "h_c_chi_RF": "HẠNG 1\nB3 chỉ RF"}
f, axs = plt.subplots(1, 4, figsize=(19, 5))
import numpy as np
x = np.arange(len(ten))
for ax, (m, tt) in zip(axs, (("P", "Precision @0,3"), ("R", "Recall @0,3"), ("F1", "F1 @0,3"), ("thao_tac_anh", "Thao tác người / ảnh (thấp = tốt)"))):
    for j, (tap, c) in enumerate((("pilot", "#4e79a7"), ("q4", "#f28e2b"))):
        bb = ax.bar(x + (j - 0.5) * 0.38, [k[tap]["iou03"][v][m] for v in ten], 0.38, color=c, label=tap)
        ax.bar_label(bb, fmt="%.2f", fontsize=8)
    ax.set_xticks(x)
    ax.set_xticklabels(list(ten.values()), fontsize=8)
    ax.set_title(tt)
axs[0].legend()
f.suptitle("Kết quả Hạng 1 so các cách khác (EXP-092, pilot 23 ảnh / 76 vết · Q4 30 ảnh / 55 vết, trung bình seed)", fontsize=12)
f.tight_layout()
f.savefig(HERE / "figs" / "ket_qua_b3_chi_rf.png", dpi=80)
plt.close(f)
print("ok")
