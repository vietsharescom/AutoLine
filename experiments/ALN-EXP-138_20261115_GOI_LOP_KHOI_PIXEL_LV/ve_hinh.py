"""ALN-EXP-138 — hình: recall theo lớp máy (BOX / KHỐI) ↔ GPT trên 216 box chung; macro-F1 345 box BOX ↔ KHỐI. Đọc runs/ALN-EXP-138/*.json."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
s = json.loads((ROOT / "runs/ALN-EXP-138/so_gpt.json").read_text(encoding="utf-8")); k = json.loads((ROOT / "runs/ALN-EXP-138/ket_qua.json").read_text(encoding="utf-8"))
LOP = ["LONG_SCRATCH", "DEPOSIT", "ABRASION"]; INK2 = "#52514e"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#ecebe7", "axes.axisbelow": True, "axes.edgecolor": "#c9c8c3"})
bo = [("Máy C2 · BOX (17 chỉ tiêu)", "C2_BOX", "#2a78d6"), ("Máy C2 · KHỐI pixel", "C2_KHOI", "#1baf7a"), ("Máy C3 · BOX (DINOv2 + chỉ tiêu)", "C3_BOX", "#6250d6"),
      ("GPT tên tự do (A0_cũ)", "A0_cu_ten_tu_do", "#9a9994"), ("GPT lớp đóng + Feature Card (EXP-134 B)", "EXP134_B", "#eb6834")]
fig, ax = plt.subplots(figsize=(10, 4)); w = 0.16
for i, (t, key, c) in enumerate(bo):
    b = s["bo"][key]
    bars = ax.bar([j + (i - 2) * w for j in range(3)], [b[L]["recall"] for L in LOP], w - 0.02, color=c, label=f"{t} · macro-F1 {b['macro_f1']:.2f}")
    for bb in bars:
        ax.text(bb.get_x() + bb.get_width() / 2, bb.get_height() + 0.015, f"{bb.get_height():.0%}", ha="center", fontsize=6.5, color=INK2)
ax.set_xticks(range(3)); ax.set_xticklabels([f"{L}\n(n = {s['lop'][L]})" for L in LOP]); ax.set_ylim(0, 1.12); ax.set_ylabel("Recall — đúng lớp Andy v5")
ax.set_title(f"{s['n_box']} box LineVue chung (box GPT tìm, lớp Andy gán) — máy không gọi GPT", fontsize=9); ax.legend(fontsize=7.2, frameon=False, ncol=2, loc="upper right")
fig.tight_layout(); fig.savefig(HERE / "figs/H1_may_vs_gpt.png", dpi=160, facecolor="white"); plt.close(fig)
fig, ax = plt.subplots(figsize=(7, 2.8)); ten = ["C1_BOX", "C1_KHOI", "C2_BOX", "C2_KHOI", "C3_BOX", "C3_KHOI"]
for i, t in enumerate(ten[::-1]):
    lo, hi = k["ktc_video"][t]; v = k["bo"][t]["macro_f1"]; c = "#1baf7a" if "KHOI" in t else "#2a78d6"
    ax.plot([lo, hi], [i, i], color=c, lw=2); ax.plot(v, i, "o", color=c, mec="white", ms=8); ax.text(hi + 0.01, i, f"{v:.3f}", va="center", fontsize=8)
ax.set_yticks(range(6)); ax.set_yticklabels(ten[::-1]); ax.set_xlim(0.5, 0.85); ax.grid(axis="y", visible=False)
ax.set_xlabel(f"macro-F1 · {k['n_box']} box · KTC 95 % theo video (xanh dương = BOX, xanh lá = KHỐI)")
fig.tight_layout(); fig.savefig(HERE / "figs/H2_box_vs_khoi.png", dpi=160, facecolor="white"); plt.close(fig); print("ok")
