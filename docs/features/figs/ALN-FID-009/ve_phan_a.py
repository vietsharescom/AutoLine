"""Hình FID-009 v0.2 phần A (QĐ 131): luồng lô Stage 1 + test kiểm từng bước. Không đọc dữ liệu.
    python docs/features/figs/ALN-FID-009/ve_phan_a.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
BUOC = [("Chọn lô", "ngẫu nhiên phân tầng\ntheo lượt quay\nloại gold / cụm / niêm phong", "T3"),
        ("Nháp máy", "cấu hình khoá tạm\nU2 + top 7 + dải cáp\nlớp để trống (nhap)", "T6"),
        ("Đẩy CVAT", "box_id · nguon · tang\ngiữ góc xoay", "T1"),
        ("Khứ hồi", "kéo ngay, so 100 %\n≤ 0,5 px · rotation", "T1"),
        ("Người kiểm", "giữ · sửa · gán lớp\nthêm · bất định\nxoá = chọn 1 / 6 lý do", "QĐ 131"),
        ("Kéo + đếm", "so gốc ↔ cuối\ntheo box_id", "T2 · T4"),
        ("Báo cáo lô", "N7: % chấp nhận nguyên\nthao tác / ảnh · phút active\nN8: chờ gold ẩn", "T5 · T7")]
fig, ax = plt.subplots(figsize=(14, 3.6))
ax.set_xlim(0, len(BUOC) * 2)
ax.set_ylim(0, 3.6)
ax.axis("off")
for i, (ten, mo_ta, t) in enumerate(BUOC):
    x = i * 2 + 0.1
    ax.add_patch(FancyBboxPatch((x, 0.9), 1.7, 2.2, boxstyle="round,pad=0.02", fc="#eef3fb", ec="#2a6fdb", lw=1.4))
    ax.text(x + 0.85, 2.8, ten, ha="center", va="center", fontsize=11, weight="bold")
    ax.text(x + 0.85, 1.85, mo_ta, ha="center", va="center", fontsize=8.5)
    ax.text(x + 0.85, 0.55, t, ha="center", va="center", fontsize=9, color="#a64d79", weight="bold")
    if i < len(BUOC) - 1:
        ax.annotate("", xy=(x + 1.95, 2.0), xytext=(x + 1.75, 2.0), arrowprops={"arrowstyle": "->", "color": "#555"})
ax.text(0.1, 0.12, "Đầu ra vòng sau: mẫu âm (chỉ box người xoá) · vết máy sót (box người thêm) · mẫu khó lớp · nhãn đã kiểm. "
        "Phần B (lớp / mask theo lớp · gold ẩn) chờ EXP-029 / 030 + gold đợt 2.", fontsize=8.5, color="#444")
fig.suptitle("FID-009 v0.2 phần A — luồng một lô Stage 1 và test kiểm từng bước (màu tím)", fontsize=11)
fig.tight_layout()
fig.savefig(HERE / "phan_a_luong.png", dpi=130)
print("ok", HERE / "phan_a_luong.png")
