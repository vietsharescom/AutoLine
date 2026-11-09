"""ALN-EXP-064 — vẽ hình từ ket_qua.json: (1) lý do lệch hình L1–L5; (2) T0 / T1 / T2 / T3 thao tác + P@0,3."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
K = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
F = HERE / "figs"
F.mkdir(exist_ok=True)
TEN_L = {"L1": "L1 máy vỡ mảnh", "L2": "L2 người gom vùng", "L3": "L3 máy ngắn hơn", "L4": "L4 máy mảnh hơn", "L5": "L5 khác"}
MAU_L = {"L1": "#c0392b", "L2": "#8e44ad", "L3": "#e67e22", "L4": "#f1c40f", "L5": "#95a5a6"}


def ly_do():
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    for y, tap in enumerate(("q4", "pilot")):
        d = K[tap]["ly_do"]
        trai = 0.0
        for L in ("L1", "L2", "L3", "L4", "L5"):
            v = d["ti_le"][L] or 0
            ax.barh(y, v, left=trai, color=MAU_L[L], label=TEN_L[L] if y == 0 else None)
            if v >= 0.05:
                ax.text(trai + v / 2, y, f"{v:.0%}", ha="center", va="center", fontsize=9, color="white")
            trai += v
    ax.set_yticks([0, 1])
    ax.set_yticklabels([f"Q4 ({K['q4']['ly_do']['tong_vet_x_seed']} vết × seed)", f"pilot ({K['pilot']['ly_do']['tong_vet_x_seed']})"])
    ax.set_xlim(0, 1)
    ax.set_xlabel("tỉ lệ vết đúng chỗ nhưng trượt IoU 0,3")
    ax.legend(fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.25))
    ax.set_title("EXP-064 — vì sao máy đúng chỗ mà trượt IoU 0,3: chủ yếu VỠ MẢNH + box ngắn", fontsize=10)
    fig.tight_layout()
    fig.savefig(F / "exp064_ly_do.png", dpi=130)
    plt.close(fig)


def bien_doi():
    k = K["k_chon_tren_pilot"]["k"]
    ten = [("T0", "T0 B0"), ("T1", "T1 oracle\nthay cỡ người"), ("T2", "T2 oracle\ngộp mảnh"), (f"T3@{k}", f"T3 phóng ×{k}\n(làm được)")]
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    for ax, chi, nhan in ((axs[0], "thao_tac_anh", "thao tác / ảnh (thấp = tốt)"), (axs[1], "P03", "P@0,3 (cao = tốt)")):
        for j, (tap, c) in enumerate((("pilot", "#2471a3"), ("q4", "#d35400"))):
            ys = [K[tap]["tom"][t][chi] for t, _ in ten]
            xs = [i + (j - 0.5) * 0.38 for i in range(len(ten))]
            ax.bar(xs, ys, 0.38, color=c, label=tap)
            for x, y in zip(xs, ys):
                ax.text(x, y + 0.02 * max(ys), f"{y:.2f}", ha="center", fontsize=8)
        ax.set_xticks(range(len(ten)))
        ax.set_xticklabels([n for _, n in ten], fontsize=8)
        ax.set_ylabel(nhan)
        ax.grid(axis="y", alpha=0.3)
    axs[0].legend()
    fig.suptitle("EXP-064 — trần lợi ích: gộp đúng mảnh (T2) / đúng cỡ (T1) lợi lớn; phóng box đều (T3) gần như không lợi", fontsize=10)
    fig.tight_layout()
    fig.savefig(F / "exp064_bien_doi.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    ly_do()
    bien_doi()
    print("ok")
