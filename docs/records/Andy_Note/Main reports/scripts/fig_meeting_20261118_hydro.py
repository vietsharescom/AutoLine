"""Hình họp 18/11/2026 — dữ liệu HYDRO cùng bố cục hình LineVue (Andy Tin #2474). Hydro = GIAI ĐOẠN 2 (QĐ 374): chưa chạy toàn pipeline;
số dưới đây là kết quả RỜI RẠC đã lưu (sổ cái): EXP-091 (SC-20261112-10) · EXP-137 (SC-20261116-02 / -03) · EXP-096 (SC-20261112-27) · EXP-139 (SC-20261116-23)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "meeting_20261118_hydro.png"
DAT, MUC, CU, MOI, VANG, XAM = "#1a7f37", "#c62828", "#9aa0a6", "#2f6fdb", "#b8860b", "#7d8590"

fig = plt.figure(figsize=(18, 13))
gs = fig.add_gridspec(3, 2, height_ratios=[0.42, 1, 1], hspace=0.55, wspace=0.42)
fig.suptitle("AutoLine — HYDRO · kết quả thử nghiệm đã có (giai đoạn 2 — chưa chạy toàn pipeline)", fontsize=19, fontweight="bold", y=0.985)

f = fig.add_subplot(gs[0, :])
f.set_xlim(0, 100)
f.set_ylim(2, 28)
f.axis("off")
KHAU = [("① TÌM VẾT\nRF-DETR + GPT", "F1 @0,3 = 0,27\nF1 @0,5 = 0,13", MUC, "KHÔNG ĐẠT"),
        ("② GỌI LỚP\n7 lớp Hydro", "Máy 0,744 > GPT 0,567\nCáp lạ: 0,607", DAT, "MÁY TỐT HƠN GPT"),
        ("③ LUẬT SCRATCH\nbỏ-1-cáp", "P 0,58–0,71\nR 0,54–0,63", MUC, "KHÔNG ĐẠT"),
        ("④ MASK SAM 3\n29 vết Andy verify", "IoU trung vị 0,36–0,51", VANG, "THĂM DÒ"),
        ("⑤ GOOD ENOUGH\nSTAGE 1 / 2", "Chưa chạy\nkhông có Test Gold (QĐ 351)", XAM, "GIAI ĐOẠN 2")]
w, gap = 16.5, 4.0
for i, (ten, so, mau, tt) in enumerate(KHAU):
    x = 1 + i * (w + gap)
    f.add_patch(FancyBboxPatch((x, 4), w, 22, boxstyle="round,pad=0.4,rounding_size=1.5", fc="white", ec=mau, lw=2.6))
    f.text(x + w / 2, 21.5, ten, ha="center", va="center", fontsize=11.5, fontweight="bold")
    f.text(x + w / 2, 12.5, so, ha="center", va="center", fontsize=10)
    f.text(x + w / 2, 6.3, tt, ha="center", va="center", fontsize=9.5, color="white", fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc=mau, ec=mau))
    if i < len(KHAU) - 1:
        f.add_patch(FancyArrowPatch((x + w + 0.6, 15), (x + w + gap - 0.6, 15), arrowstyle="-|>", mutation_scale=18, color="#555", lw=1.6))


def khung(a, tieu_de, ghi):
    a.set_title(tieu_de, fontsize=13, fontweight="bold", loc="left")
    a.invert_yaxis()
    a.spines[["top", "right"]].set_visible(False)
    a.set_xlim(0, 1.15)
    a.tick_params(axis="y", labelsize=10.5)
    a.text(0, -0.17, ghi, transform=a.transAxes, fontsize=9.5, color="#555", va="top")


# ① tìm vết
a = fig.add_subplot(gs[1, 0])
b = a.barh(["F1 @IoU 0,3", "F1 @IoU 0,5"], [0.27, 0.13], color=MUC)
for r, v in zip(b, [0.27, 0.13]):
    a.text(v, r.get_y() + r.get_height() / 2, f" {v:.2f}".replace(".", ","), va="center", fontsize=10.5)
khung(a, "① TÌM VẾT — EXP-091 (GPT + RF-DETR, Claude áp luật duyệt)",
      "KHÔNG ĐẠT: RF gần như không ra box trên Hydro sau gate 0,3; giữ box rác ở cáp mòn nặng (C03).\nMẫu nhỏ: 5 khung / 6 vết.")

# ② gọi lớp
a = fig.add_subplot(gs[1, 1])
nh = ["Máy (DINOv2 + 17 chỉ tiêu)", "GPT (M1)", "Máy trên cáp lạ"]
v = [0.744, 0.567, 0.607]
b = a.barh(nh, v, color=[DAT, CU, VANG])
a.errorbar([0.744], [0], xerr=[[0.744 - 0.67], [0.81 - 0.744]], fmt="none", ecolor="#222", capsize=5)
for r, x, t in zip(b, v, [" 0,744  [KTC 0,67–0,81]", " 0,567", " 0,607"]):
    a.text(x + (0.07 if t.startswith(" 0,744") else 0), r.get_y() + r.get_height() / 2, t, va="center", fontsize=10.5)
khung(a, "② GỌI LỚP — EXP-137 (7 lớp Hydro, macro-F1)",
      "Máy hơn GPT 6 / 7 lớp · 0 USD (QĐ 347). Trên cáp chưa thấy: tụt 0,744 → 0,607 (QĐ 348, chuyển một phần).")

# ③ luật scratch — khoảng
a = fig.add_subplot(gs[2, 0])
for i, (ten, lo, hi) in enumerate([("Precision", 0.58, 0.71), ("Recall", 0.54, 0.63)]):
    a.barh(i, hi - lo, left=lo, color=MUC, height=0.5)
    a.text(hi, i, f"  {lo:.2f}–{hi:.2f}".replace(".", ","), va="center", fontsize=10.5)
a.set_yticks([0, 1], ["Precision", "Recall"])
khung(a, "③ LUẬT SCRATCH — EXP-096 (7 lớp, bỏ-1-cáp)",
      "KHÔNG ĐẠT: nhầm chính với crushed / broken. Khoảng = các lượt bỏ-1-cáp.")

# ④ mask
a = fig.add_subplot(gs[2, 1])
a.barh(0, 0.51 - 0.36, left=0.36, color=VANG, height=0.45)
a.text(0.51, 0, "  0,36–0,51", va="center", fontsize=10.5)
a.set_yticks([0], ["SAM 3 mask ↔ vết\n(IoU trung vị)"])
khung(a, "④ MASK BÁM VẾT — EXP-139 (29 vết Hydro Andy verify)",
      "Andy verify 29 vết: 26 Đạt · 3 Sửa (9,5 phút). Khối pixel IoU 0,09–0,15 — mask SAM 3 bám tốt hơn.\nThăm dò, chưa có cổng đạt.")

fig.text(0.01, 0.006, "Đỏ = chưa đạt · xanh lá = tốt · vàng = thăm dò · xám = chưa chạy · nguồn: sổ cái SC-20261112-10 · -27 · SC-20261116-02 · -03 · -23 · "
         "Hydro = giai đoạn 2 (QĐ 374), không trộn với số LineVue", fontsize=9, color="#666")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT)
