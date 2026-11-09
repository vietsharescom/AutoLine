"""ALN-EXP-063 — vẽ hình từ ket_qua.json: (1) đường C0b thao tác ↔ R tâm, p23 vs moi, kèm điểm B0 / S3; (2) điểm RF trên vết theo nhóm."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
NG = ("0.01", "0.05", "0.10", "0.20", "0.30")
MAU = {"p23": "#2a6fdb", "moi": "#d9622b"}


def main():
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    (HERE / "figs").mkdir(exist_ok=True)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
    for ax, tap, ten in zip(axs, ("pilot", "q4"), ("Pilot OOF (seed 0 / 1)", "Q4 (seed 0 / 1 / 2)")):
        t = k[tap]["tom_ghep_seed_chung"]
        for mo in ("p23", "moi"):
            xs = [t[f"{mo}|C0b@{n}"]["thao_tac_anh"] for n in NG[2:]]
            ys = [t[f"{mo}|C0b@{n}"]["R_tam"] for n in NG[2:]]
            ax.plot(xs, ys, "-o", color=MAU[mo], label=f"{mo} C0b (t 0,10 / 0,20 / 0,30)")
            for cf, mk in (("B0", "s"), ("S3", "^")):
                v = t[f"{mo}|{cf}"]
                ax.plot(v["thao_tac_anh"], v["R_tam"], mk, ms=10, color=MAU[mo], markeredgecolor="black", label=f"{mo} {cf}")
        ax.set_title(ten)
        ax.set_xlabel("thao tác / ảnh (thấp = tốt)")
        ax.set_ylabel("R tâm (cao = tốt)")
        ax.grid(alpha=0.3)
    axs[0].legend(fontsize=7, loc="lower right")
    fig.suptitle("EXP-063 — nhãn QĐ 138 (moi) vs p23: đường dịch phải = cần nhiều thao tác hơn cho cùng R tâm")
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "exp063_duong_cong.png", dpi=130)
    plt.close(fig)

    d = k["pilot"]["diem_vet"]
    nhom = ["tat_ca", "lop138=crushed", "lop_cu=crushed", "vet_yeu_p23", "lop138=deposit"]
    fig, ax = plt.subplots(figsize=(8, 4))
    x = range(len(nhom))
    ax.bar([i - 0.2 for i in x], [d[n]["diem_p23_tb"] for n in nhom], 0.4, color=MAU["p23"], label="p23")
    ax.bar([i + 0.2 for i in x], [d[n]["diem_moi_tb"] for n in nhom], 0.4, color=MAU["moi"], label="moi")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{n}\n({d[n]['so_vet']} vết)" for n in nhom], fontsize=8)
    ax.set_ylabel("điểm RF cao nhất trên vết (TB)")
    ax.set_title("EXP-063 pilot — điểm RF trên vết thật tăng (nhưng điểm rác cũng tăng, Hình 1)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "exp063_diem_vet.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    main()
