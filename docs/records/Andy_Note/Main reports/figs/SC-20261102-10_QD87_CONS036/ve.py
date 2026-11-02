"""SC-20261102-10 (QĐ 87): 3 nguồn tư vấn (Copilot · Grok · GPT) trả lời phiếu CONS-035 — đồng thuận theo chủ đề (đọc tay từ ALN-CONS-036 §3, V0)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
# (chủ đề, Copilot, Grok, GPT, quyết định QĐ 87) — 1 = ủng hộ phương án đã chốt, 0 = khác
ROWS = [("Kiểm mù luật crushed trước crop", 1, 1, 1, "đổi thứ tự QĐ 86"),
        ("T11c giữ 10 ảnh (không đổi ảnh)", 1, 0, 1, "giữ + nhãn CONTAMINATED"),
        ("Chữ ĐẠT của T11 quá lạc quan", 1, 1, 1, "tạm / về xử lý / một phần"),
        ("Người chọn lớp trước, GPT hiện sau", 1, 0, 1, "bổ sung QĐ 85"),
        ("8 vùng not_defect chưa kết luận được", 1, 1, 1, "bộ riêng ở bước gold"),
        ("5 trạng thái ngoài lớp là đủ", 1, 1, 1, "giữ")]
XANH, XAM, CHU, MAT, NEN = "#2a78d6", "#d0cfca", "#0b0b0b", "#52514e", "#fcfcfb"
fig, ax = plt.subplots(figsize=(9.2, 3.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
for i, (ten, *v, qd) in enumerate(ROWS[::-1]):
    for j, ok in enumerate(v):
        ax.scatter(j, i, s=230, color=XANH if ok else XAM)
    ax.text(3.0, i, qd, va="center", fontsize=8.5, color=MAT)
ax.set_yticks(range(len(ROWS)), [r[0] for r in ROWS[::-1]], fontsize=8.5, color=CHU)
ax.set_xticks([0, 1, 2, 3], ["Copilot", "Grok", "GPT", "QĐ 87"], fontsize=8.5, color=CHU)
ax.set_xlim(-0.5, 4.6)
ax.set_ylim(-0.6, len(ROWS) - 0.4)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
ax.set_title("CONS-036 — xanh: nguồn ủng hộ phương án Andy duyệt (QĐ 87) · xám: nguồn đề nghị khác", fontsize=9.5, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "dong_thuan_3_nguon.png", facecolor=NEN)
