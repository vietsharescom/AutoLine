"""Vẽ hình EXP-062 từ ket_qua.json (không tính lại)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
K = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))
F = HERE / "figs"
F.mkdir(exist_ok=True)
BUOC = ("raw_input", "gate", "iom", "iom_topk", "u2", "mask", "gop_dai")
TEN_BUOC = ["thô", "gate", "IoMin", "top-7", "U2", "mask", "gộp dài"]


def duong_cong():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax, tap in zip(axs, ("pilot", "q4")):
        tom = K[tap]["tom"]
        mau = {"p23": "#2471a3", "p33": "#e67e22", "p33ak": "#27ae60", "p23ak": "#8e44ad"}
        for mo, c in mau.items():
            pts = sorted((v["thao_tac_anh"], v["R_tam"], k.split("@")[1]) for k, v in tom.items() if k.startswith(f"{mo}|C0b@"))
            pts = [p for p in pts if p[0] <= 12]
            if not pts:
                continue
            ax.plot([p[0] for p in pts], [p[1] for p in pts], "o-", color=c, lw=1.6 if mo == "p23" else 1, alpha=1 if mo == "p23" else 0.6,
                    label=f"{mo} — RF trước rule (C0b)")
            if mo == "p23":
                for x, y, t in pts:
                    ax.annotate(t, (x, y), textcoords="offset points", xytext=(4, -10), fontsize=7, color=c)
        for k, mk, lb in (("p23|C1", "s", "C1 RF + rule, không GPT"), ("p23|C2", "*", "C2 = B0 (GPT + RF)"), ("p23|C3", "D", "C3 = S3")):
            v = tom[k]
            ax.plot(v["thao_tac_anh"], v["R_tam"], mk, ms=11, color="#c0392b" if k.endswith("C2") else "#555", label=lb)
        vt = K[tap]["vet_moi_anh"]
        ax.axvline(vt, color="grey", ls="--")
        ax.text(vt, 0.05, f" vẽ tay = {vt:.1f} vết / ảnh", color="grey", fontsize=8)
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 1.02)
        ax.set_xlabel("thao tác người / ảnh (trái = tốt)")
        ax.set_ylabel("recall theo tâm (trên = tốt)")
        ax.set_title(f"{tap}: {K[tap]['so_anh']} ảnh · {K[tap]['so_vet']} vết · {len(K[tap]['seeds'])} seed", fontsize=10)
        ax.grid(alpha=0.3)
    axs[0].legend(fontsize=7, loc="lower right")
    fig.suptitle("EXP-062 — đường cong RF trước rule (nhãn số = ngưỡng điểm) so với B0 / C1 / S3", fontsize=11)
    fig.tight_layout()
    fig.savefig(F / "exp062_duong_cong.png", dpi=120)
    plt.close(fig)


def so_thay_doi():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.5))
    for ax, tap in zip(axs, ("pilot", "q4")):
        n = len(K[tap]["seeds"])
        st = K[tap]["so_trang_thai"]
        rows = {s: [sum(st.get(f"C2|{b}", {}).get(s, {}).values()) / n for b in BUOC] for s in ("dai_dien_iou", "lech_hinh", "mat_han")}
        x = range(len(BUOC))
        bot = [0] * len(BUOC)
        for s, c, lb in (("dai_dien_iou", "#27ae60", "đại diện IoU 0,3"), ("lech_hinh", "#f5b041", "đúng chỗ, lệch hình"), ("mat_han", "#c0392b", "mất hẳn")):
            ax.bar(x, rows[s], bottom=bot, color=c, label=lb)
            for i, v in enumerate(rows[s]):
                if v >= 2:
                    ax.text(i, bot[i] + v / 2, f"{v:.0f}", ha="center", va="center", fontsize=8)
            bot = [a + b for a, b in zip(bot, rows[s])]
        gop = [sum(st.get(f"C2|{b}", {}).get("bi_gop", {}).values()) / n for b in BUOC]
        ax.plot(x, gop, "k^--", label="trong đó bị gộp (≥ 2 vết / box)")
        ax.set_xticks(list(x))
        ax.set_xticklabels(TEN_BUOC)
        ax.set_ylabel("số vết (TB / seed)")
        ax.set_title(f"{tap}: {K[tap]['so_vet']} vết — pipeline B0 (C2)", fontsize=10)
    axs[0].legend(fontsize=7, loc="lower left")
    fig.suptitle("EXP-062 — sổ thay đổi đại diện từng bước: top-7 / gate làm mất hẳn, IoMin / U2 làm lệch hình", fontsize=11)
    fig.tight_layout()
    fig.savefig(F / "exp062_so_thay_doi.png", dpi=120)
    plt.close(fig)


def c0a_c0b():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    for ax, tap in zip(axs, ("pilot", "q4")):
        tom = K[tap]["tom"]
        for loai, c in (("C0a", "#8e44ad"), ("C0b", "#2471a3")):
            pts = sorted((v["thao_tac_anh"], v["R_tam"], k.split("@")[1]) for k, v in tom.items() if k.startswith(f"p23|{loai}@"))
            pts = [p for p in pts if 0.10 <= float(p[2]) <= 0.40]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], "o-", color=c,
                    label="C0a — không NMS" if loai == "C0a" else "C0b — NMS 0,5 giữa ô (đã lưu)")
            for x, y, t in pts:
                ax.annotate(t, (x, y), textcoords="offset points", xytext=(4, -10), fontsize=7, color=c)
        v = tom["p23|C2"]
        ax.plot(v["thao_tac_anh"], v["R_tam"], "*", ms=13, color="#c0392b", label="B0")
        ax.set_xscale("log")
        ax.set_xlabel("thao tác người / ảnh (thang log, trái = tốt)")
        ax.set_ylabel("recall theo tâm")
        ax.set_title(f"{tap}: cùng ngưỡng → R tâm gần bằng, C0a thừa ~3× box", fontsize=10)
        ax.grid(alpha=0.3)
    axs[0].legend(fontsize=8, loc="lower right")
    fig.suptitle("EXP-062 §4.8 — NMS 0,5 giữa ô không làm mất vết, chỉ bỏ box trùng", fontsize=11)
    fig.tight_layout()
    fig.savefig(F / "exp062_c0a_c0b.png", dpi=120)
    plt.close(fig)


def co_box():
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    nhom, ngan, dai = [], [], []
    for tap in ("pilot", "q4"):
        co = K[tap]["co_box"]
        for k, ten in (("nguoi", "người vẽ"), ("may_B0", "máy B0")):
            nhom.append(f"{tap}\n{ten}")
            ngan.append(co[k]["canh_ngan_tv"])
            dai.append(co[k]["canh_dai_tv"])
    x = range(len(nhom))
    ax.bar([i - 0.2 for i in x], ngan, 0.4, color="#5d6d7e", label="cạnh ngắn (trung vị, px)")
    ax.bar([i + 0.2 for i in x], dai, 0.4, color="#e67e22", label="cạnh dài (trung vị, px)")
    for i, (a, b) in enumerate(zip(ngan, dai)):
        ax.text(i - 0.2, a + 4, f"{a:.0f}", ha="center", fontsize=8)
        ax.text(i + 0.2, b + 4, f"{b:.0f}", ha="center", fontsize=8)
    ax.set_xticks(list(x))
    ax.set_xticklabels(nhom, fontsize=8)
    ax.set_ylabel("px")
    ax.set_title("EXP-062 — cỡ box: máy ngắn ~½ người ở Q4 → đúng chỗ vẫn trượt IoU 0,3", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(F / "exp062_co_box.png", dpi=120)
    plt.close(fig)


if __name__ == "__main__":
    duong_cong()
    so_thay_doi()
    c0a_c0b()
    co_box()
    print("ok")
