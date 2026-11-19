"""Một hình tóm tắt tuần 12–18/11/2026 (Andy Tin #2480). Số thật:
công người: Stage 0 EXP-141 91–121 s / ảnh (RPT-054) → Stage 1 OP04 54,7 s (runs/STAGE1/lo_OP04/chi_so.json) ·
tìm vết top-7 GT vẽ tay: tuần trước Q4 p23 seed 0 = 0,44 (runs/GOOD_ENOUGH/q4_p23_vs_moi.json) · tuần này GE20 vẽ mù = 0,46 (ge20_cong1.json)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "meeting_20261118_tom_tat_en.png"
DAT, MUC, XAM, XANH, VANG = "#1a7f37", "#c62828", "#9aa0a6", "#2f6fdb", "#b8860b"

fig = plt.figure(figsize=(18, 8.2))
gs = fig.add_gridspec(1, 3, width_ratios=[1.45, 1, 1], wspace=0.35)
fig.suptitle("Week 12–18 Nov: AutoLine moved from EXPERIMENTS to OPERATION", fontsize=20, fontweight="bold", y=0.99)

# ① vòng lặp vận hành
a = fig.add_subplot(gs[0])
a.set_xlim(0, 100)
a.set_ylim(0, 100)
a.axis("off")
a.set_title("① Operating loop now runs end-to-end on real data", fontsize=14, fontweight="bold", loc="left")
O = [(2, 60, "MACHINE PROPOSES", "RF-DETR + SAM 3 + measure\n+ classify + 3-zone rule\n129 boxes · batch OP04"),
     (56, 60, "HUMAN CONFIRMS", "Reviewer checked 100 boxes\n31 defects · 65 acceptable\n54.7 s / image"),
     (29, 12, "RF-DETR RETRAINED", "168 human boxes · 34 images\npassed data-leak guard\n2 trial trainings")]
for x, y, t, s in O:
    a.add_patch(FancyBboxPatch((x, y), 42, 27, boxstyle="round,pad=0.6,rounding_size=2", fc="#f3f8ff", ec=XANH, lw=2.4))
    a.text(x + 21, y + 21, t, ha="center", va="center", fontsize=11.3, fontweight="bold", color=XANH)
    a.text(x + 21, y + 9.5, s, ha="center", va="center", fontsize=9.6)
    a.text(x + 40, y + 25, "✔", ha="center", va="center", fontsize=17, color=DAT, fontweight="bold")
for (x1, y1), (x2, y2), lbl in [((44.8, 73), (55.2, 73), "boxes + classes"), ((80, 59), (68, 40), "confirmed labels"), ((29, 26), (18, 59), "new model → next batch")]:
    a.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=22, color="#444", lw=2, connectionstyle="arc3,rad=-0.15"))
    a.text((x1 + x2) / 2 + (3 if x2 < x1 else 0), (y1 + y2) / 2 + 3, lbl, ha="center", fontsize=9.5, color="#444", style="italic")
a.text(50, 2, "Local · USD 0 · first full loop: propose → confirm → retrain → re-evaluate", ha="center", fontsize=10.5, color="#333")

# ② công người
b = fig.add_subplot(gs[1])
nh = ["Stage 0\n(experiment)", "Stage 1\n(operation OP04)"]
v = [106, 54.7]
r = b.bar(nh, v, color=[XAM, DAT], width=0.55)
b.errorbar([0], [106], yerr=[[106 - 91], [121 - 106]], fmt="none", ecolor="#222", capsize=6)
b.text(0, 125, "91–121 s", ha="center", fontsize=11)
b.text(1, 58, "54.7 s", ha="center", fontsize=13, fontweight="bold", color=DAT)
b.axhline(28, color=MUC, ls="--", lw=1.2)
b.text(-0.42, 30.5, "target 28 s", color=MUC, fontsize=10, ha="left")
b.annotate("", xy=(1, 62), xytext=(0.2, 100), arrowprops=dict(arrowstyle="-|>", color=DAT, lw=2.2))
b.text(0.85, 98, "−48 %", fontsize=18, fontweight="bold", color=DAT, ha="center")
b.set_ylim(0, 140)
b.set_ylabel("reviewer seconds / image", fontsize=11)
b.spines[["top", "right"]].set_visible(False)
b.set_title("② Reviewer effort cut by about half", fontsize=14, fontweight="bold", loc="left")
b.tick_params(axis="x", labelsize=11)

# ③ tìm vết
c = fig.add_subplot(gs[2])
nh = ["Last week\n(Q4, 55 defects)", "This week\n(blind, 37)", "Target"]
v = [0.44, 0.46, 0.65]
c.bar(nh, v, color=[XAM, VANG, "white"], edgecolor=[XAM, VANG, MUC], linewidth=[0, 0, 2], hatch=[None, None, "//"], width=0.55)
for i, x in enumerate(v):
    c.text(i, x + 0.02, f"{x:.2f}", ha="center", fontsize=14, fontweight="bold", color=MUC if i == 2 else "#222")
c.annotate("", xy=(1, 0.64), xytext=(1, 0.49), arrowprops=dict(arrowstyle="<->", color=MUC, lw=1.6))
c.text(1.08, 0.565, "gap\n0.19", color=MUC, fontsize=11, va="center")
c.set_ylim(0, 0.8)
c.set_ylabel("Recall: found by machine / drawn by human", fontsize=11)
c.spines[["top", "right"]].set_visible(False)
c.set_title("③ Defect detection below target", fontsize=14, fontweight="bold", loc="left")
c.tick_params(axis="x", labelsize=11)
c.text(0.0, -0.13, "Same conditions: top-7 boxes / image · independent hand-drawn GT.\nNeeded: more human labels (anomaly images, cable B / C)\n+ new cable videos from the client (T45).",
       transform=c.transAxes, fontsize=10, color="#333", va="top")

fig.text(0.01, 0.005, "Sources: ALN-RPT-054 · runs/STAGE1/lo_OP04/chi_so.json · runs/GOOD_ENOUGH/q4_p23_vs_moi.json · ge20_cong1.json · ledger SC-20261118-19…28 · DEC 380–386",
         fontsize=9, color="#666")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=130, bbox_inches="tight")
print(OUT)
