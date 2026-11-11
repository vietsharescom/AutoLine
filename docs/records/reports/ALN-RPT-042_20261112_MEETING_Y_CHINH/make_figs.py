"""ALN-RPT-042 — 2 biểu đồ so sánh tốt nhất 4/11 ↔ hôm nay, batch Q4 (30 ảnh, 55 vết).
Số đọc nguyên từ ALN-RPT-041 so_sanh.json (không tính lại). → figs/f1_chi_so.png · figs/f2_cong.png
Màu: kiểm bằng dataviz validate_palette.js (#E8A33D, #D2453B, #1F6FD1 PASS; số in trên cột vì amber < 3:1).
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "ALN-RPT-041_20261112_SO_SANH_TOT_NHAT" / "so_sanh.json"
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)
D = json.loads(SRC.read_text(encoding="utf-8"))

AMBER, RED, BLUE = "#E8A33D", "#D2453B", "#1F6FD1"
INK, MUTED, GRID = "#1F2328", "#57606A", "#E5E7EB"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUTED,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})


def _truc(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def f1():
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
    ten = ["Precision", "Recall", "F1"]
    for ax, t in zip(axs, ("0.3", "0.5")):
        a, b = D[f"nov4_rf|{t}"], D[f"today|{t}"]
        x = range(len(ten))
        w = 0.36
        for dx, s, mau, nhan in ((-w / 2 - 0.01, a, AMBER, "4 Nov best (RF-DETR alone)"),
                                 (w / 2 + 0.01, b, BLUE, "Today best (RF-DETR + new rules)")):
            v = [s["P"], s["R"], s["F1"]]
            ax.bar([i + dx for i in x], v, w, color=mau, label=nhan)
            for i, y in zip(x, v):
                ax.text(i + dx, y + 0.012, f"{y:.2f}", ha="center", va="bottom", fontsize=9, color=INK)
        ax.set_xticks(list(x), ten)
        ax.set_title(f"IoU {t}" + (" (LineVue main score)" if t == "0.3" else ""), color=INK, fontsize=10.5)
        ax.set_ylim(0, 0.55)
        _truc(ax)
    axs[0].set_ylabel("score (higher = better)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, loc="lower center", ncol=2, fontsize=9.5)
    fig.suptitle("Batch Q4 (30 images, 55 defects): draft quality, last meeting vs today", color=INK, fontsize=11.5)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(FIG / "f1_chi_so.png", dpi=170)
    plt.close(fig)


def f2():
    hang = [("4 Nov best", D["nov4_rf|0.3"]), ("Today best", D["today|0.3"])]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6), gridspec_kw={"width_ratios": [1.7, 1]})
    nhan = [h[0] for h in hang] + ["Draw by hand\n(no draft)"]
    keo = [h[1]["keo_anh"] for h in hang] + [0]
    xoa = [h[1]["xoa_anh"] for h in hang] + [0]
    ve = [h[1]["ve_them_anh"] for h in hang] + [D["ve_tay_tu_dau"]]
    y = list(range(len(nhan)))[::-1]
    left = [0] * 3
    for v, mau, ten in ((keo, AMBER, "adjust a box"), (xoa, RED, "delete a wrong box"), (ve, BLUE, "draw a missed defect")):
        ax.barh(y, v, 0.55, left=left, color=mau, label=ten, edgecolor="white", linewidth=2)
        left = [l + vi for l, vi in zip(left, v)]
    tong_that = [h[1]["thao_tac_anh"] for h in hang] + [D["ve_tay_tu_dau"]]
    for yi, tong in zip(y, tong_that):
        ax.text(tong + 0.08, yi, f"{tong:.2f}", va="center", fontsize=10, color=INK, fontweight="bold")
    ax.set_yticks(y, nhan)
    ax.set_xlabel("reviewer actions per image (each action = 1)")
    ax.set_xlim(0, 6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    ax.set_title("Reviewer work", color=INK, fontsize=10.5)

    b = [h[1]["box_img"] for h in hang]
    ax2.bar([0, 1], b, 0.55, color=[AMBER, BLUE])
    for i, v in enumerate(b):
        ax2.text(i, v + 0.1, f"{v:.1f}", ha="center", fontsize=10, color=INK)
    ax2.axhline(55 / 30, color=MUTED, ls="--", lw=1)
    ax2.text(0.5, 55 / 30 + 0.12, "real defects 1.8 / image", fontsize=8, color=MUTED, ha="center")
    ax2.set_xticks([0, 1], [h[0] for h in hang])
    ax2.set_ylabel("draft boxes per image")
    ax2.set_ylim(0, 6.5)
    _truc(ax2)
    ax2.set_title("Boxes sent to the reviewer", color=INK, fontsize=10.5)
    fig.suptitle("Batch Q4 (IoU 0.3): what the draft costs the reviewer", color=INK, fontsize=11.5)
    fig.tight_layout()
    fig.savefig(FIG / "f2_cong.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    f1()
    f2()
    print("ok", FIG)
