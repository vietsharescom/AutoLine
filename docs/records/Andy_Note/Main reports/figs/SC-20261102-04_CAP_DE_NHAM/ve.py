"""SC-20261102-04: ma trận nhầm lẫn GPT M1 trên 236 vết Hydro (EXP-017 N1, V0 — ket_qua.json bao_them.ma_tran_m1) — hàng = lớp chuyên gia,
cột = GPT gọi; ô = % của hàng. Đường chéo = đúng. Ô ngoài chéo đậm = cặp dễ nhầm."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
r = json.loads(next((ROOT / "experiments").glob("ALN-EXP-017_*/ket_qua.json")).read_text(encoding="utf-8"))
mt = r["bao_them"]["ma_tran_m1"]
LOP = ["broken strand", "welded strand", "bent strand", "spaced strand", "crushed", "long scratch", "deposit"]
COT = LOP + ["uncertain"]
M = np.array([[mt.get(a, {}).get(b, 0) for b in COT] for a in LOP], float)
n = M.sum(1)
P = M / n[:, None]
CHU, MAT, NEN = "#0b0b0b", "#52514e", "#fcfcfb"
fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=150, facecolor=NEN)
ax.imshow(P, cmap="Blues", vmin=0, vmax=1, aspect="auto")
for i in range(len(LOP)):
    for j in range(len(COT)):
        if M[i, j]:
            ax.text(j, i, f"{int(M[i, j])}", ha="center", va="center", fontsize=8, color="#ffffff" if P[i, j] > 0.55 else CHU)
ax.set_xticks(range(len(COT)), [c.replace(" strand", "") for c in COT], fontsize=8, color=CHU, rotation=20)
ax.set_yticks(range(len(LOP)), [f"{l.replace(' strand', '')} (n={int(k)})" for l, k in zip(LOP, n)], fontsize=8, color=CHU)
ax.set_xlabel("GPT gọi là (M1, đa số 3 lượt)", fontsize=8.5, color=MAT)
ax.set_ylabel("lớp chuyên gia Hydro", fontsize=8.5, color=MAT)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xticks(np.arange(-.5, len(COT)), minor=True)
ax.set_yticks(np.arange(-.5, len(LOP)), minor=True)
ax.grid(which="minor", color=NEN, linewidth=2)
ax.tick_params(which="minor", length=0)
ax.set_title("GPT trên 236 vết Hydro — cặp nhầm nhiều: bent→spaced · broken→bent · crushed→long scratch (V0)",
             fontsize=9, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "ma_tran_nham_hydro.png", facecolor=NEN)