"""ALN-RPT-044 — hình tổng kết sau B3. Số chép nguyên từ README / báo cáo nguồn (ghi trong chú thích từng hình).
    python docs/records/reports/ALN-RPT-044_20261113_TONG_KET_SAU_B3/make_figs.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
(HERE / "figs").mkdir(exist_ok=True)
C1, C2, C3 = "#eb6834", "#2a78d6", "#1baf7a"   # 4/11 · B3 / máy · mốc so sánh
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})


def nen(ax):
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)


# f1 — chỉ số pipeline Q4 (ALN-RPT-042 §4, nguồn RPT-041 so_sanh.json)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ten = ["Precision\n@0,3", "Recall\n@0,3", "F1\n@0,3", "Precision\n@0,5", "Recall\n@0,5", "F1\n@0,5"]
a = [0.16, 0.45, 0.23, 0.09, 0.27, 0.14]; b = [0.27, 0.38, 0.32, 0.14, 0.20, 0.17]
x = range(len(ten)); w = 0.38
ax[0].bar([i - w / 2 - 0.01 for i in x], a, w, color=C1, label="4/11 tốt nhất")
ax[0].bar([i + w / 2 + 0.01 for i in x], b, w, color=C2, label="B3 / Hạng 1 (12/11) — vẫn là tốt nhất")
for i in x:
    ax[0].text(i + w / 2 + 0.01, b[i] + 0.01, f"{b[i]:.2f}", ha="center", fontsize=8, color=INK)
ax[0].set_xticks(list(x)); ax[0].set_xticklabels(ten); ax[0].set_ylim(0, 0.6); ax[0].legend(frameon=False, fontsize=8, loc="upper right")
ax[0].set_title("LineVue Q4 (30 ảnh · 55 vết) — chỉ số box", fontsize=10, color=INK); nen(ax[0])
t2 = ["4/11", "B3", "Vẽ tay\ntoàn bộ"]; v2 = [4.87, 2.59, 1.83]
ax[1].bar(t2, v2, color=[C1, C2, C3], width=0.55)
for i, v in enumerate(v2):
    ax[1].text(i, v + 0.08, f"{v:.2f}", ha="center", fontsize=9, color=INK)
ax[1].set_ylabel("thao tác người / ảnh"); ax[1].set_ylim(0, 5.6)
ax[1].set_title("Công người — B3 vẫn trên mức vẽ tay", fontsize=10, color=INK); nen(ax[1])
plt.tight_layout(); plt.savefig(HERE / "figs/f1_pipeline_b3.png", dpi=130); plt.close()

# f2 — scratch: các cách đã thử sau B3 (README EXP-096 / 097 / 098 §5)
fig, ax = plt.subplots(figsize=(8.5, 3.8))
ten = ["EXP-096\nluật 1 lớp\n(bỏ-1-cáp)", "EXP-097\nchữ ký 7 lớp\n(cả nền)", "EXP-097\nchữ ký\n(chỉ trong vết)", "EXP-098\nluật đo trên box\n(LineVue)"]
P = [0.58, 0.61, 0.84, 0.84]; R = [0.63, 0.65, None, 0.38]
x = range(len(ten)); w = 0.36
ax.bar([i - w / 2 - 0.01 for i in x], P, w, color=C2, label="Precision scratch")
ax.bar([i + w / 2 + 0.01 for i in x], [r or 0 for r in R], w, color=C1, label="Recall (tự nhận + báo người)")
for i in x:
    ax.text(i - w / 2 - 0.01, P[i] + 0.015, f"{P[i]:.2f}", ha="center", fontsize=8)
    ax.text(i + w / 2 + 0.01, (R[i] or 0) + 0.015, f"{R[i]:.2f}" if R[i] is not None else "—", ha="center", fontsize=8)
ax.axhline(0.60, color=MUTED, ls="--", lw=1); ax.text(3.55, 0.615, "mức L1 (QĐ 265)", fontsize=8, color=MUTED, ha="right")
ax.set_xticks(list(x)); ax.set_xticklabels(ten, fontsize=8); ax.set_ylim(0, 1.0); ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.set_title("Gọi đúng scratch — các cách đo đặc tính sau B3", fontsize=10, color=INK); nen(ax)
plt.tight_layout(); plt.savefig(HERE / "figs/f2_scratch.png", dpi=130); plt.close()

# f3 — mask (README EXP-099 §5 · EXP-100 §5)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
lop = ["welded", "broken", "deposit", "crushed", "bent", "scratch", "spaced"]; iou = [0.59, 0.53, 0.51, 0.47, 0.31, 0.22, 0.17]
ax[0].bar(lop, iou, color=[C2 if v >= 0.45 else "#b8b7b2" for v in iou], width=0.6)
for i, v in enumerate(iou):
    ax[0].text(i, v + 0.012, f"{v:.2f}", ha="center", fontsize=8)
ax[0].axhline(0.45, color=MUTED, ls="--", lw=1); ax[0].text(6.4, 0.465, "mức L1 (QĐ 266)", fontsize=8, color=MUTED, ha="right")
ax[0].set_ylim(0, 0.75); ax[0].set_ylabel("IoU trung vị so mask chuyên gia")
ax[0].set_title("EXP-099 SAM 3 vẽ mask từ box (Hydro) — xanh = ĐẠT L1", fontsize=10, color=INK); nen(ax[0])
c = ["SAM 3", "Pixel\nlệch nền", "Mask2Former\n(TB 3 seed)"]; v = [50, 69, 48]
ax[1].bar(c, v, color=[MUTED, C2, MUTED], width=0.55)
for i, y in enumerate(v):
    ax[1].text(i, y + 1.5, f"{y} %", ha="center", fontsize=9)
ax[1].axhline(93, color=C3, ls=":", lw=1.2); ax[1].text(2.3, 95, "mask chuyên gia Hydro 93 %", fontsize=8, color=MUTED, ha="right")
ax[1].axhline(80, color=MUTED, ls="--", lw=1); ax[1].text(2.3, 82, "ĐẠT 80 %", fontsize=8, color=MUTED, ha="right")
ax[1].set_ylim(0, 105); ax[1].set_ylabel("% mask lệch sợi > 10°")
ax[1].set_title("EXP-100 — 30 box scratch LineVue", fontsize=10, color=INK); nen(ax[1])
plt.tight_layout(); plt.savefig(HERE / "figs/f3_mask.png", dpi=130); plt.close()
print("ok")
