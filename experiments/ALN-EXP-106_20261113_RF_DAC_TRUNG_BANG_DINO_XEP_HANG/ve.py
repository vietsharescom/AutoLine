"""EXP-106 — hình: (1) precision@7 theo bộ xếp hạng (pilot OOF · Q4) · (2) R ↔ thao tác 12 cấu hình (pilot · Q4) · (3) chẩn đoán phụ gộp dài bật / tắt."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    cd = json.loads((HERE / "chan_doan_gop_dai.json").read_text(encoding="utf-8"))
    bo = ["X0", "LA", "LAB", "LAC", "LABC", "GABC"]
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    x = range(len(bo))
    ax[0].bar([i - 0.2 for i in x], [k["prec7_pilot_oof"][b] for b in bo], 0.4, color="#1f5fae", label="pilot (OOF)")
    ax[0].bar([i + 0.2 for i in x], [k["prec7_q4"][b] for b in bo], 0.4, color="#6a3fb5", label="Q4")
    ax[0].set_xticks(list(x), ["X0 RF", "A", "A+B", "A+C", "A+B+C", "A+B+C GB"], fontsize=8)
    ax[0].set_ylabel("precision@7 (tỉ lệ box trúng trong 7 box đầu)")
    ax[0].set_title("Chọn 7 box: A tốt hơn RF; B (BANG_CHINH) · C (DINO) không thêm", fontsize=9)
    ax[0].legend(fontsize=8)
    mau = {"X0": "#1f5fae", "LA": "#2e7d32", "LAB": "#e08a00", "LAC": "#00838f", "LABC": "#b42318", "GABC": "#6a3fb5"}
    for nhan, dd, mk in (("pilot", k["pilot_oof_mot_tang"], "o"), ("Q4", k["q4"], "^")):
        for c, v in dd.items():
            if c.endswith("_G1_k7"):
                b = c.split("_")[0]
                ax[1].scatter(v["thao_tac_anh"], v["R"], s=80, c=mau[b], marker=mk, label=f"{b} {nhan}")
    ax[1].set_xlabel("thao tác người / ảnh")
    ax[1].set_ylabel("Recall @IoU 0,3")
    ax[1].set_title("Chuỗi Hạng 1 (gate 0,3, k 7): tròn = pilot, tam giác = Q4", fontsize=9)
    ax[1].legend(fontsize=6, ncol=2)
    nhom = ["X0", "LA", "LABC"]
    for j, tap in enumerate(("pilot", "q4")):
        for gi, (gop, hat) in enumerate((("bat", ""), ("tat", "//"))):
            vals = [cd[f"{tap} {b} gop_dai={gop}"]["R"] for b in nhom]
            pos = [i + j * 4 + gi * 0.35 for i in range(3)]
            ax[2].bar(pos, vals, 0.35, color=[mau[b] for b in nhom], hatch=hat, edgecolor="k")
    ax[2].set_xticks([1.17, 5.17], ["pilot", "Q4"])
    ax[2].set_ylabel("Recall @IoU 0,3")
    ax[2].set_title("Chẩn đoán phụ: gộp dài bật (trơn) / tắt (gạch) — X0 · A · A+B+C", fontsize=9)
    fig.suptitle("EXP-106 — RF → đặc trưng A → số đo BANG_CHINH B → DINOv2-kNN C → xếp hạng (giữ 7 box)", fontsize=11)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "ket_qua.png", dpi=120)


if __name__ == "__main__":
    main()
