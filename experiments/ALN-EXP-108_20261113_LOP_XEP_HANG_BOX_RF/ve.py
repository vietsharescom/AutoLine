"""EXP-108 — hình: R ↔ thao tác 8 cấu hình chính (pilot OOF một tầng · Q4) + AUC trúng / rác + cỡ box top-7 theo bộ xếp hạng."""
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    d = pd.read_csv(HERE / "dac_trung_box.csv", encoding="utf-8-sig")
    p = d[d.tap == "pilot"].copy()
    p["X0"] = p.rf
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.6))
    mau = {"X0": "#1f5fae", "X1": "#b42318", "X2": "#2e7d32", "X3": "#6a3fb5"}
    for a, (nhan, dd) in zip(ax[:2], (("pilot (điểm out-of-fold theo video)", k["pilot_oof_mot_tang"]), ("Q4 (chẩn đoán)", k["q4"]))):
        for c, v in dd.items():
            if not c.endswith("_k7"):
                continue
            b, g = c.split("_")[:2]
            a.scatter(v["thao_tac_anh"], v["R"], s=90, c=mau[b], marker="o" if g == "G1" else "^", label=f"{b} {'gate 0,3' if g == 'G1' else 'không gate'}")
        g0 = dd["X0_G1_k7"]
        a.axhline(g0["R"] + 0.05, color="#888", ls="--", lw=0.8)
        a.axvline(g0["thao_tac_anh"] + 0.1, color="#888", ls="--", lw=0.8)
        a.set_xlabel("thao tác người / ảnh")
        a.set_ylabel("Recall @IoU 0,3")
        a.set_title(nhan, fontsize=10)
        a.legend(fontsize=7, loc="lower right")
    x = range(4)
    ax[2].bar([i - 0.2 for i in x], [k["auc_pilot_oof"][b] for b in mau], 0.4, color="#9aa4b2", label="AUC trúng / rác (pilot OOF)")
    top = {b: p.sort_values(b, ascending=False).groupby(["seed", "ma"]).head(7).dai_soi.median() for b in mau}
    ax2 = ax[2].twinx()
    ax2.bar([i + 0.2 for i in x], [top[b] for b in mau], 0.4, color=[mau[b] for b in mau], label="dài box top-7 (sợi, trung vị)")
    ax[2].set_xticks(list(x), ["X0 RF", "X1 pixel", "X2 logistic", "X3 GBoost"])
    ax[2].set_ylim(0.5, 0.75)
    ax[2].set_ylabel("AUC (cột xám)")
    ax2.set_ylabel("dài box top-7 / sợi (cột màu)")
    ax[2].set_title("AUC cao hơn RF nhưng top-7 không tốt hơn; X1 kéo box to", fontsize=10)
    fig.suptitle("EXP-108 — lớp xếp hạng lại box RF, giữ 7 box (vạch xám = ngưỡng ĐẠT: R +0,05 · thao tác ≤ +0,1)", fontsize=11)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "ket_qua.png", dpi=120)


if __name__ == "__main__":
    main()
