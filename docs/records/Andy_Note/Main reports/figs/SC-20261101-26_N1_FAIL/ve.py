"""SC-20261101-26: N1 — tỉ lệ gọi đúng lớp theo lớp, M1 vs M2 (V0 — experiments/ALN-EXP-017_…/ket_qua.json)."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
b = json.loads(next((ROOT / "experiments").glob("ALN-EXP-017_*/ket_qua.json")).read_text(encoding="utf-8"))
tl = b["bao_them"]["theo_lop"]
lops = sorted(tl, key=lambda l: -tl[l]["n"])
m1 = [tl[l]["m1"] / tl[l]["n"] for l in lops]
m2 = [tl[l]["m2"] / tl[l]["n"] for l in lops]
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"

fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = list(range(len(lops)))[::-1]
h = 0.36
ax.barh([v + h / 2 for v in y], m1, height=h, color=XANH, edgecolor=NEN, linewidth=2, label=f"M1 GPT chọn lớp — macro {b['chinh']['macro_m1']:.2f}".replace(".", ","))
ax.barh([v - h / 2 for v in y], m2, height=h, color=CAM, edgecolor=NEN, linewidth=2, label=f"M2 thuộc tính + luật G5 — macro {b['chinh']['macro_m2']:.2f}".replace(".", ","))
for v, a, c in zip(y, m1, m2):
    ax.text(a + 0.01, v + h / 2, f"{a:.0%}", va="center", fontsize=7.5, color=MAT)
    ax.text(c + 0.01, v - h / 2, f"{c:.0%}", va="center", fontsize=7.5, color=MAT)
ax.set_yticks(y, [f"{l} (n={tl[l]['n']})" for l in lops], fontsize=8.5, color=CHU)
ax.set_xlim(0, 1.05)
ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
ax.tick_params(axis="x", colors=MAT, labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
d = b["chinh"]["delta"]
ax.set_xlabel(f"tỉ lệ gọi đúng lớp chuyên gia (uncertain = sai) · Δ = {d['delta']:.2f} [{d['low']:.2f}; {d['high']:.2f}] → FAIL".replace(".", ","),
              fontsize=8, color=MAT)
ax.set_title("N1 — gọi tên trên 236 vết Hydro theo lớp (V0)", fontsize=10, color=CHU, loc="left")
ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.16), ncol=2, labelcolor=CHU)
fig.tight_layout()
fig.savefig(HERE / "n1_theo_lop.png", facecolor=NEN)
