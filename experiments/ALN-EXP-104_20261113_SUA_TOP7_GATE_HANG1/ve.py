"""EXP-104 — hình từ ket_qua.json: (1) mặt R ↔ thao tác / ảnh 100 tổ hợp (pilot trong mẫu · Q4) · (2) nới top-k với gate 0,3: R tụt do gộp dài nối chuỗi."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    k = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
    g, c = k["goc"], k["chon_van_hanh"]
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.6))
    for a, (nhan, d) in zip(ax[:2], (("pilot (trong mẫu, 2 seed)", k["pilot_trong_mau"]["iou03"]), ("Q4 (chẩn đoán, 3 seed)", k["q4"]["iou03"]))):
        a.scatter([v["thao_tac_anh"] for v in d.values()], [v["R"] for v in d.values()], s=14, c="#9aa4b2", label="99 tổ hợp")
        a.scatter(d[g]["thao_tac_anh"], d[g]["R"], s=90, marker="s", c="#1f5fae", label="Hạng 1 hiện hành")
        a.scatter(d[c]["thao_tac_anh"], d[c]["R"], s=110, marker="*", c="#b42318", label=f"chọn: {c}")
        a.axhline(d[g]["R"] + 0.05, color="#2e7d32", ls="--", lw=0.8)
        a.axvline(d[g]["thao_tac_anh"] + 0.1, color="#2e7d32", ls="--", lw=0.8)
        a.set_xlabel("thao tác người / ảnh (kéo + xoá + vẽ thêm)")
        a.set_ylabel("Recall @IoU 0,3")
        a.set_title(nhan, fontsize=10)
        a.legend(fontsize=8, loc="lower right")
    p = k["pilot_trong_mau"]["iou03"]
    ks = ("7", "10", "15", "20", "khong")
    ax[2].plot(range(5), [p[f"g0.3_tkhong_k{x}"]["R"] for x in ks], "o-", c="#1f5fae", label="Recall pilot")
    ax[2].plot(range(5), [k["q4"]["iou03"][f"g0.3_tkhong_k{x}"]["R"] for x in ks], "o--", c="#6a3fb5", label="Recall Q4")
    ax2 = ax[2].twinx()
    ax2.bar(range(5), [p[f"g0.3_tkhong_k{x}"]["box_anh"] for x in ks], alpha=0.25, color="#b42318")
    ax2.set_ylabel("box cuối / ảnh (pilot, cột đỏ)")
    ax[2].set_xticks(range(5), ["7", "10", "15", "20", "∞"])
    ax[2].set_xlabel("giới hạn top-k (gate 0,3, không ngưỡng điểm)")
    ax[2].set_ylabel("Recall @IoU 0,3")
    ax[2].set_title("nới top-k: R tụt vì gộp dài nối chuỗi", fontsize=10)
    ax[2].legend(fontsize=8, loc="lower left")
    fig.suptitle("EXP-104 — 100 tổ hợp gate × ngưỡng điểm × top-k trên Hạng 1 (vạch xanh = ngưỡng ĐẠT: R +0,05 · thao tác ≤ +0,1)", fontsize=11)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "mat_r_thao_tac.png", dpi=120)


if __name__ == "__main__":
    main()
