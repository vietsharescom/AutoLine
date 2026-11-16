"""ALN-EXP-137 v1.2 — hình §10 / §11 / §12 (đọc runs/ALN-EXP-137/v12.json; 0 USD). → figs/H5…H7"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIG = HERE / "figs"
k = json.loads((ROOT / "runs/ALN-EXP-137/v12.json").read_text(encoding="utf-8"))
LOP = ["spaced strand", "deposit", "broken strand", "crushed", "long scratch", "welded strand", "bent strand"]
NG = {"spaced strand": "SPACED", "deposit": "DEPOSIT", "broken strand": "BROKEN", "crushed": "CRUSHED", "long scratch": "SCRATCH",
      "welded strand": "WELDED", "bent strand": "BENT"}
C = {"blue": "#2a78d6", "orange": "#eb6834", "aqua": "#1baf7a", "yellow": "#eda100", "gray": "#9a9994", "red": "#e34948"}
INK2 = "#52514e"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#c9c8c3", "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#ecebe7",
                     "axes.axisbelow": True})


def luu(fig, ten):
    fig.tight_layout(); fig.savefig(FIG / ten, dpi=160, facecolor="white"); plt.close(fig)


# H5 — cáp quen ↔ cáp lạ (C3) ↔ GPT M1
cu, bc = k["chia"]["cum"], k["chia"]["bo1cap"]
s = [("GPT M1", bc["GPT_M1"], C["gray"]), ("Máy C3 — cáp quen (chia cụm)", cu["C3_ca_hai"], C["blue"]),
     ("Máy C3 — CÁP LẠ (bỏ-1-cáp)", bc["C3_ca_hai"], C["orange"])]
fig, ax = plt.subplots(figsize=(10, 3.9)); w = 0.26
for i, (t, b, c) in enumerate(s):
    bars = ax.bar([j + (i - 1) * w for j in range(7)], [b[L]["recall"] for L in LOP], w - 0.03, color=c,
                  label=f"{t} · macro-F1 {b['macro_f1']:.2f} [{b['ktc_cum'][0]:.2f}–{b['ktc_cum'][1]:.2f}]")
    for bb in bars:
        ax.text(bb.get_x() + bb.get_width() / 2, bb.get_height() + 0.015, f"{bb.get_height():.0%}", ha="center", fontsize=6.3, color=INK2)
ax.set_xticks(range(7)); ax.set_xticklabels([NG[L] for L in LOP]); ax.set_ylim(0, 1.12); ax.set_ylabel("Recall")
ax.legend(fontsize=7.5, frameon=False, loc="upper right")
luu(fig, "H5_cap_quen_cap_la.png")

# H6 — BENT / SPACED: C3 · C4 (+ khe) · C5 (hai tầng), 2 cách chia
fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.3), sharey=True)
for ax, (ten, R) in zip(axs, (("Cáp quen (chia cụm)", cu), ("Cáp lạ (bỏ-1-cáp)", bc))):
    bo = [("C3", "C3_ca_hai", C["blue"]), ("C4 = C3 + khe G1–G8", "C4_C3_khe", C["aqua"]), ("C5 hai tầng (khe)", "C5_hai_tang", C["yellow"])]
    for i, (t, key, c) in enumerate(bo):
        v = [R[key]["bent strand"]["recall"], R[key]["spaced strand"]["recall"]]
        bars = ax.bar([j + (i - 1) * 0.26 for j in range(2)], v, 0.23, color=c, label=t)
        for bb in bars:
            ax.text(bb.get_x() + bb.get_width() / 2, bb.get_height() + 0.015, f"{bb.get_height():.0%}", ha="center", fontsize=7, color=INK2)
    ax.axhline(0.6, color=C["red"], lw=0.8, ls="--"); ax.set_xticks(range(2)); ax.set_xticklabels(["BENT (15)", "SPACED (81)"])
    ax.set_title(ten, fontsize=9); ax.set_ylim(0, 1.1)
axs[0].set_ylabel("Recall"); axs[0].legend(fontsize=7.5, frameon=False, loc="upper left")
axs[0].text(1.35, 0.62, "ngưỡng BENT 0,60", color=C["red"], fontsize=7)
luu(fig, "H6_bent_khe.png")

# H7 — luật ô 17: đúng / sai / trống (Hydro bỏ-1-cáp · LineVue)
TEN = {"khong_dien": "Không điền", "chi_GPT": "Chỉ GPT", "chi_may": "Chỉ máy", "chi_khi_may_bang_GPT": "Chỉ khi máy = GPT", "o17_v1": "Luật ô 17"}
fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.6), sharey=True)
for ax, (src, ten) in zip(axs, (("hydro", "Hydro 236 vết (máy C3 cáp lạ · GPT M1)"), ("linevue", f"LineVue {k['o17']['linevue_n']} box (máy EXP-118 · GPT cũ)"))):
    L = k["o17"][src]; ks = list(TEN)
    n = L[ks[0]]["n"]
    d = [L[t]["dung"] / n for t in ks]; sa = [L[t]["sai"] / n for t in ks]; tr = [L[t]["trong"] / n for t in ks]
    ax.bar(range(5), d, 0.6, color=C["aqua"], label="điền đúng — chỉ bấm xác nhận")
    ax.bar(range(5), sa, 0.6, bottom=d, color=C["red"], label="điền sai — phải sửa")
    ax.bar(range(5), tr, 0.6, bottom=[a + b for a, b in zip(d, sa)], color="#d9d8d3", label="để trống — người chọn")
    for j, t in enumerate(ks):
        ax.text(j, 1.02, f"công {L[t]['cong_uoc_tinh']['r2']:.0f}", ha="center", fontsize=7, color=INK2)
    ax.set_xticks(range(5)); ax.set_xticklabels([TEN[t] for t in ks], rotation=20, fontsize=7.5); ax.set_title(ten, fontsize=9); ax.set_ylim(0, 1.1)
axs[0].set_ylabel("tỉ lệ box"); axs[0].legend(fontsize=7, frameon=False, loc="lower left")
luu(fig, "H7_luat_o17.png")
print("ok")
