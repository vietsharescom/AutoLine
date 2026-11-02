"""ALN-EXP-017 figs (v1.3, Andy #621): vẽ lại từ ket_qua.json lượt chính thức — KHÔNG chạy lại, KHÔNG đổi số (V0).

  python experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/figs/ve.py
→ n1_theo_lop.png · ma_tran_nham_m1.png · m2_ly_do_uncertain.png (cùng thư mục — AIMS E1).
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
KQ = json.loads((HERE.parent / "ket_qua.json").read_text(encoding="utf-8"))
BT = KQ["bao_them"]
XANH, CAM, MAT, CHU, NEN, LUOI = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb", "#e6e5e0"


def _khung(ax):
    ax.set_facecolor(NEN)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#d0cfca")
    ax.tick_params(axis="x", colors=MAT, labelsize=8)
    ax.grid(axis="x", color=LUOI, linewidth=0.6)
    ax.set_axisbelow(True)


def theo_lop():
    tl = BT["theo_lop"]
    lops = sorted(tl, key=lambda l: -tl[l]["n"])
    m1 = [tl[l]["m1"] / tl[l]["n"] for l in lops]
    m2 = [tl[l]["m2"] / tl[l]["n"] for l in lops]
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150, facecolor=NEN)
    _khung(ax)
    y = list(range(len(lops)))[::-1]
    h = 0.36
    ax.barh([v + h / 2 for v in y], m1, height=h, color=XANH, edgecolor=NEN, linewidth=2,
            label=f"M1 GPT chọn lớp — macro {KQ['chinh']['macro_m1']:.2f}".replace(".", ","))
    ax.barh([v - h / 2 for v in y], m2, height=h, color=CAM, edgecolor=NEN, linewidth=2,
            label=f"M2 thuộc tính + luật G5 — macro {KQ['chinh']['macro_m2']:.2f}".replace(".", ","))
    for v, a, c in zip(y, m1, m2):
        ax.text(a + 0.01, v + h / 2, f"{a:.0%}", va="center", fontsize=7.5, color=MAT)
        ax.text(c + 0.01, v - h / 2, f"{c:.0%}", va="center", fontsize=7.5, color=MAT)
    ax.set_yticks(y, [f"{l} (n={tl[l]['n']})" for l in lops], fontsize=8.5, color=CHU)
    ax.set_xlim(0, 1.05)
    ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
    d = KQ["chinh"]["delta"]
    ax.set_xlabel(f"tỉ lệ gọi đúng lớp chuyên gia (uncertain = sai) · Δ = {d['delta']:.2f} [{d['low']:.2f}; {d['high']:.2f}] → FAIL"
                  .replace(".", ","), fontsize=8, color=MAT)
    ax.set_title("N1 — gọi tên trên 236 vết Hydro theo lớp (V0)", fontsize=10, color=CHU, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.16), ncol=2, labelcolor=CHU)
    fig.tight_layout()
    fig.savefig(HERE / "n1_theo_lop.png", facecolor=NEN)
    plt.close(fig)


def ma_tran():
    mt = BT["ma_tran_m1"]
    lop = ["broken strand", "welded strand", "bent strand", "spaced strand", "crushed", "long scratch", "deposit"]
    cot = lop + ["uncertain"]
    m = np.array([[mt.get(a, {}).get(b, 0) for b in cot] for a in lop], float)
    n = m.sum(1)
    p = m / n[:, None]
    fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=150, facecolor=NEN)
    ax.imshow(p, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i in range(len(lop)):
        for j in range(len(cot)):
            if m[i, j]:
                ax.text(j, i, f"{int(m[i, j])}", ha="center", va="center", fontsize=8, color="#ffffff" if p[i, j] > 0.55 else CHU)
    ax.set_xticks(range(len(cot)), [c.replace(" strand", "") for c in cot], fontsize=8, color=CHU, rotation=20)
    ax.set_yticks(range(len(lop)), [f"{l.replace(' strand', '')} (n={int(k)})" for l, k in zip(lop, n)], fontsize=8, color=CHU)
    ax.set_xlabel("GPT gọi là (M1, đa số 3 lượt)", fontsize=8.5, color=MAT)
    ax.set_ylabel("lớp chuyên gia Hydro", fontsize=8.5, color=MAT)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(np.arange(-.5, len(cot)), minor=True)
    ax.set_yticks(np.arange(-.5, len(lop)), minor=True)
    ax.grid(which="minor", color=NEN, linewidth=2)
    ax.tick_params(which="minor", length=0)
    ax.set_title("M1 ma trận nhầm — cặp nhầm nhiều: bent→spaced · broken→bent · crushed→long scratch (V0)",
                 fontsize=9, color=CHU, loc="left")
    fig.tight_layout()
    fig.savefig(HERE / "ma_tran_nham_m1.png", facecolor=NEN)
    plt.close(fig)


def ly_do_m2():
    ld = BT["ly_do_m2"]
    k = sorted(ld, key=lambda x: ld[x])
    fig, ax = plt.subplots(figsize=(7, 3.0), dpi=150, facecolor=NEN)
    _khung(ax)
    ax.barh(k, [ld[x] for x in k], color=CAM, edgecolor=NEN, linewidth=2)
    for i, x in enumerate(k):
        ax.text(ld[x] + 0.6, i, str(ld[x]), va="center", fontsize=8, color=MAT)
    ax.tick_params(axis="y", colors=CHU, labelsize=8.5)
    ax.set_xlabel(f"số vết M2 không gọi được tên (tổng {sum(ld.values())} / {KQ['so_don_vi']})", fontsize=8, color=MAT)
    ax.set_title("M2 — vì sao không gọi được tên (V0)", fontsize=10, color=CHU, loc="left")
    fig.tight_layout()
    fig.savefig(HERE / "m2_ly_do_uncertain.png", facecolor=NEN)
    plt.close(fig)


if __name__ == "__main__":
    theo_lop()
    ma_tran()
    ly_do_m2()
    print("[EXP-017 figs] đã vẽ 3 hình")
