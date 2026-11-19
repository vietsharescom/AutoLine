"""Hình báo cáo họp 18/11/2026 (Andy Tin #2466 / #2469) — kết quả thử nghiệm TOÀN PIPELINE, số thật:
Stage 0 = ALN-RPT-054 §0b · Good enough = runs/GOOD_ENOUGH/ge20_cong1.json + QĐ 384 · Stage 1 = runs/STAGE1/lo_OP04/chi_so.json ·
Stage 2 = runs/GOOD_ENOUGH/ge20_p23_vs_ds_43ed5c66d8.json + runs/STAGE2/ds_43ed5c66d8/danh_gia.json (sổ cái SC-20261118-19 … 27)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "meeting_20261118.png"
DAT, MUC, CU, MOI, VANG = "#1a7f37", "#c62828", "#9aa0a6", "#2f6fdb", "#b8860b"

fig = plt.figure(figsize=(18, 13))
gs = fig.add_gridspec(3, 2, height_ratios=[0.42, 1, 1], hspace=0.55, wspace=0.42)
fig.suptitle("AutoLine — LineVue · kết quả thử nghiệm toàn pipeline (18/11/2026)", fontsize=19, fontweight="bold", y=0.985)

# ---------------- hàng 1: luồng pipeline + trạng thái từng khâu
f = fig.add_subplot(gs[0, :])
f.set_xlim(0, 100)
f.set_ylim(2, 28)
f.axis("off")
KHAU = [("① STAGE 0\nCold start", "Tìm vết 96 % · Lớp 75 %\nCờ 'là lỗi' chưa đạt", DAT, "ĐẠT một phần"),
        ("② GOOD ENOUGH\nVẽ mù GE20", "Recall 46 % (mục tiêu 65)\nCông 54,7 s (mục tiêu 28)", VANG, "PASS hiệu chỉnh (QĐ 384)"),
        ("③ STAGE 1\nVận hành lô OP04", "Công −48 % · Lớp 90 %\nMáy tự quyết 64 %", VANG, "ĐANG CHẠY"),
        ("④ STAGE 2\nTrain RF-DETR", "168 vết người · 34 ảnh\nRecall 46 → 49 / 60 %", VANG, "TRAIN THỬ"),
        ("⑤ NGHIỆM THU\nVideo cáp mới", "Chưa có video (T45)\nJames hiệu chỉnh ngưỡng", MUC, "CHƯA")]
w, gap = 16.5, 4.0
for i, (ten, so, mau, tt) in enumerate(KHAU):
    x = 1 + i * (w + gap)
    f.add_patch(FancyBboxPatch((x, 4), w, 22, boxstyle="round,pad=0.4,rounding_size=1.5", fc="white", ec=mau, lw=2.6))
    f.text(x + w / 2, 21.5, ten, ha="center", va="center", fontsize=11.5, fontweight="bold")
    f.text(x + w / 2, 12.5, so, ha="center", va="center", fontsize=10)
    f.text(x + w / 2, 6.3, tt, ha="center", va="center", fontsize=9.5, color="white", fontweight="bold",
           bbox=dict(boxstyle="round,pad=0.3", fc=mau, ec=mau))
    if i < len(KHAU) - 1:
        f.add_patch(FancyArrowPatch((x + w + 0.6, 15), (x + w + gap - 0.6, 15), arrowstyle="-|>", mutation_scale=18, color="#555", lw=1.6))


def thanh(a, nhan, gia, muc, tieu_de, don_vi="%", nguoc=False, ghi=None):
    mau = [(DAT if ((g <= m) if nguoc else (g >= m)) else MUC) if m is not None else MOI for g, m in zip(gia, muc)]
    b = a.barh(nhan, gia, color=mau)
    for r, g, m in zip(b, gia, muc):
        a.text(r.get_width(), r.get_y() + r.get_height() / 2,
               f" {g:g}{don_vi}" + (f"  (mục tiêu {'≤' if nguoc else '≥'} {m:g}{don_vi})" if m is not None else ""), va="center", fontsize=10.5)
    a.set_title(tieu_de, fontsize=13, fontweight="bold", loc="left")
    a.invert_yaxis()
    a.spines[["top", "right"]].set_visible(False)
    a.set_xlim(0, max(gia + [m or 0 for m in muc]) * 1.8)
    a.tick_params(axis="y", labelsize=10.5)
    if ghi:
        a.text(0, -0.17, ghi, transform=a.transAxes, fontsize=9.5, color="#555", va="top")


thanh(fig.add_subplot(gs[1, 0]), ["Tìm vết (IoU 0,3)", "Tên lớp người chấp nhận", "Box có mask", "Cờ 'là lỗi' — ngưỡng 1", "Cờ 'là lỗi' — ngưỡng 2"],
      [96, 75, 100, 54, 15], [65, 70, None, 75, 75], "① STAGE 0 — EXP-141 (20 ảnh, Andy chấm từng box)",
      ghi="Tìm vết + lớp ĐẠT · cờ 'là lỗi' KHÔNG ĐẠT → luật 3 vùng theo độ sáng (QĐ 380).\n⚠ 96 % lạc quan: model đã thấy các video này.")
thanh(fig.add_subplot(gs[1, 1]), ["Recall (IoU 0,3)", "Precision (IoU 0,3)", "Recall (IoU 0,5)"],
      [46, 16, 14], [65, None, None], "② GOOD ENOUGH — vẽ mù GE20 (16 ảnh · 37 vết)",
      ghi="Cổng 2 · công người 54,7 s / ảnh (mục tiêu ≤ 28 s).\nQĐ 384: Andy chấp nhận PASS hiệu chỉnh — ngưỡng do James hiệu chỉnh sau.\n⚠ Video _14 là ống kim loại → chỉ thử quy trình, không nghiệm thu.")
thanh(fig.add_subplot(gs[2, 0]), ["Công Stage 0 (s / ảnh, 91–121)", "Công Stage 1 OP04 (s / ảnh)", "Tên lớp đúng (%)", "Máy tự quyết đúng (%)"],
      [106, 54.7, 90, 64], [28, 28, 70, 90], "③ STAGE 1 — lô OP04 (20 ảnh, nhãn người thật đầu tiên)", don_vi="",
      ghi="Công: càng thấp càng tốt. Công giảm ~48 % so Stage 0 · 31 lỗi xác nhận.\nCáp A: 11 lỗi lọt vùng 'chắc chấp nhận'.")
# Stage 1: 2 dòng đầu "càng thấp càng tốt" → tô lại màu đúng
a1 = fig.axes[-1]
for r, g, m in zip(a1.patches[:2], [106, 54.7], [28, 28]):
    r.set_color(DAT if g <= m else MUC)
for t in a1.texts:
    if "mục tiêu ≥ 28" in t.get_text():
        t.set_text(t.get_text().replace("≥ 28", "≤ 28 s"))

# ④ Stage 2: p23 ↔ model mới, hai tập đánh giá
a = fig.add_subplot(gs[2, 1])
nhom = ["GE20 vẽ mù\nRecall top-7 @0,3", "GE20 vẽ mù\nRecall @0,5", "GE20 vẽ mù\nRecall điểm≥0,3", "Tập theo video\nRecall @0,3", "Tập theo video\nPrecision @0,3"]
cu, moi = [46, 14, 24, 44, 68], [49, 22, 60, 54, 41]
import numpy as np  # noqa: E402
y = np.arange(len(nhom))
a.barh(y - 0.2, cu, 0.38, color=CU, label="p23 (model đang chạy)")
a.barh(y + 0.2, moi, 0.38, color=MOI, label="Model mới (168 vết người)")
for i, (c, m) in enumerate(zip(cu, moi)):
    a.text(c, i - 0.2, f" {c}%", va="center", fontsize=9.5, color="#444")
    a.text(m, i + 0.2, f" {m}%" + (" ↑" if m > c else " ↓"), va="center", fontsize=9.5, fontweight="bold", color=DAT if m > c else MUC)
a.axvline(65, color=MUC, ls="--", lw=1)
a.text(66, 1.5, "mục tiêu\nrecall 65 %", color=MUC, fontsize=9, va="center")
a.set_yticks(y, nhom, fontsize=9.8)
a.invert_yaxis()
a.set_xlim(0, 100)
a.spines[["top", "right"]].set_visible(False)
a.legend(loc="upper right", fontsize=9.5, frameon=True)
a.set_title("④ STAGE 2 — train lại RF-DETR: cũ ↔ mới", fontsize=13, fontweight="bold", loc="left")
a.text(0, -0.17, "Model mới tìm nhiều vết hơn, box sát hơn — nhưng báo thừa nhiều hơn (precision 68 → 41 %).\nChưa thay p23 · cần thêm nhãn anomaly / cáp B–C. Tập theo video: GT từ đề xuất p23 (nghiêng về p23).",
       transform=a.transAxes, fontsize=9.5, color="#555", va="top")

fig.text(0.01, 0.006, "Xanh lá = đạt · đỏ = chưa đạt · nguồn: ALN-RPT-054 · runs/STAGE1/lo_OP04/chi_so.json · runs/GOOD_ENOUGH/ · runs/STAGE2/ds_43ed5c66d8/ · sổ cái SC-20261118-19…27",
         fontsize=9, color="#666")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT)
