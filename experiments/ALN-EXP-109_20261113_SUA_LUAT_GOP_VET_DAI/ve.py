"""EXP-109 — hình: R ↔ thao tác 32 cấu hình (pilot trong mẫu OOF · Q4), màu = biến thể gộp; + R vết dài ≥ 3 sợi theo biến thể (X0, k 7)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAU = {"V0": "#1f5fae", "V1": "#b42318", "V2a": "#e08a00", "V2b": "#f2c14e", "V3a": "#2e7d32", "V3b": "#7cb342", "V4": "#6a3fb5", "V5": "#00838f",
       "V6": "#c2185b"}


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    for a, (nhan, d) in zip(ax[:2], (("pilot (điểm out-of-fold)", k["pilot_oof_mot_tang"]), ("Q4 (chẩn đoán)", k["q4"]))):
        for c, v in d.items():
            bt, bo, kk = c.split("_")
            a.scatter(v["thao_tac_anh"], v["R"], s=70 if kk == "k7" else 35, c=MAU[bt], marker="o" if bo == "X0" else "^",
                      edgecolors="k" if c == "V0_X0_k7" else "none", linewidths=1.5)
        g = d["V0_X0_k7"]
        a.axhline(g["R"] + 0.05, color="#888", ls="--", lw=0.8)
        a.axvline(g["thao_tac_anh"] + 0.1, color="#888", ls="--", lw=0.8)
        a.set_xlabel("thao tác người / ảnh")
        a.set_ylabel("Recall @IoU 0,3")
        a.set_title(f"{nhan}: tròn = RF · tam giác = xếp hạng A · to = k 7", fontsize=9)
    for bt, m in MAU.items():
        ax[0].scatter([], [], c=m, label=bt)
    ax[0].legend(fontsize=7, ncol=3, loc="lower right")
    p = k["pilot_oof_mot_tang"]
    bts = list(MAU)
    ax[2].bar(range(len(bts)), [p[f"{b}_X0_k7"]["R_dai_ge3"] for b in bts], color=[MAU[b] for b in bts])
    ax[2].set_xticks(range(len(bts)), bts)
    ax[2].set_ylabel("Recall vết dài ≥ 3 sợi (pilot, RF, k 7)")
    ax[2].set_title("Luật gộp cũ (V0) không giúp vết dài — thấp nhất", fontsize=9)
    fig.suptitle("EXP-109 — 8 biến thể luật gộp vết dài × xếp hạng {RF, A} × k {7, 10} (ĐẠT = góc trên-trái 2 vạch xám; viền đen = Hạng 1)", fontsize=11)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "ket_qua.png", dpi=120)


if __name__ == "__main__":
    main()
