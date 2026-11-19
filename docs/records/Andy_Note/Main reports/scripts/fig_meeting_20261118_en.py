"""English version of the 18/11/2026 meeting figure (Andy Tin #2472) — same numbers as fig_meeting_20261118.py
(RPT-054 · runs/STAGE1/lo_OP04/chi_so.json · runs/GOOD_ENOUGH/ · runs/STAGE2/ds_43ed5c66d8/ · ledger SC-20261118-19 … 27)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "meeting_20261118_en.png"
OK, BAD, OLD, NEW, AMB = "#1a7f37", "#c62828", "#9aa0a6", "#2f6fdb", "#b8860b"

fig = plt.figure(figsize=(18, 13))
gs = fig.add_gridspec(3, 2, height_ratios=[0.42, 1, 1], hspace=0.55, wspace=0.42)
fig.suptitle("AutoLine — LineVue · end-to-end pipeline test results (18 Nov 2026)", fontsize=19, fontweight="bold", y=0.985)

f = fig.add_subplot(gs[0, :])
f.set_xlim(0, 100)
f.set_ylim(2, 28)
f.axis("off")
STEPS = [("① STAGE 0\nCold start", "Detection 96 % · Class 75 %\n'Is-defect' flag not met", OK, "PARTLY MET"),
         ("② GOOD ENOUGH\nBlind GE20", "Recall 46 % (target 65)\nEffort 54.7 s (target 28)", AMB, "CALIBRATION PASS"),
         ("③ STAGE 1\nOperation batch OP04", "Effort −48 % · Class 90 %\nAuto-decision 64 %", AMB, "RUNNING"),
         ("④ STAGE 2\nRF-DETR retrain", "168 human boxes · 34 images\nRecall 46 → 49 / 60 %", AMB, "TRIAL TRAINING"),
         ("⑤ ACCEPTANCE\nNew cable video", "No new video yet (T45)\nJames to calibrate thresholds", BAD, "NOT YET")]
w, gap = 16.5, 4.0
for i, (name, nums, col, st) in enumerate(STEPS):
    x = 1 + i * (w + gap)
    f.add_patch(FancyBboxPatch((x, 4), w, 22, boxstyle="round,pad=0.4,rounding_size=1.5", fc="white", ec=col, lw=2.6))
    f.text(x + w / 2, 21.5, name, ha="center", va="center", fontsize=11.5, fontweight="bold")
    f.text(x + w / 2, 12.5, nums, ha="center", va="center", fontsize=10)
    f.text(x + w / 2, 6.3, st, ha="center", va="center", fontsize=9.5, color="white", fontweight="bold", bbox=dict(boxstyle="round,pad=0.3", fc=col, ec=col))
    if i < len(STEPS) - 1:
        f.add_patch(FancyArrowPatch((x + w + 0.6, 15), (x + w + gap - 0.6, 15), arrowstyle="-|>", mutation_scale=18, color="#555", lw=1.6))


def bars(a, labels, vals, tgt, title, unit="%", lower=None, note=None):
    lower = lower or [False] * len(vals)
    cols = [(OK if ((v <= t) if lo else (v >= t)) else BAD) if t is not None else NEW for v, t, lo in zip(vals, tgt, lower)]
    b = a.barh(labels, vals, color=cols)
    for r, v, t, lo, u in zip(b, vals, tgt, lower, unit if isinstance(unit, list) else [unit] * len(vals)):
        a.text(r.get_width(), r.get_y() + r.get_height() / 2, f" {v:g}{u}" + (f"  (target {'≤' if lo else '≥'} {t:g}{u})" if t is not None else ""),
               va="center", fontsize=10.5)
    a.set_title(title, fontsize=13, fontweight="bold", loc="left")
    a.invert_yaxis()
    a.spines[["top", "right"]].set_visible(False)
    a.set_xlim(0, max(vals + [t or 0 for t in tgt]) * 1.8)
    a.tick_params(axis="y", labelsize=10.5)
    if note:
        a.text(0, -0.17, note, transform=a.transAxes, fontsize=9.5, color="#555", va="top")


bars(fig.add_subplot(gs[1, 0]), ["Defect detection (IoU 0.3)", "Class accepted by reviewer", "Boxes with valid mask", "'Is-defect' flag — threshold 1", "'Is-defect' flag — threshold 2"],
     [96, 75, 100, 54, 15], [65, 70, None, 75, 75], "① STAGE 0 — EXP-141 (20 images, every box reviewed)",
     note="Detection + class MET · 'is-defect' flag NOT MET → 3-zone rule on brightness (DEC 380).\n⚠ 96 % is optimistic: the model had seen these videos.")
bars(fig.add_subplot(gs[1, 1]), ["Recall (IoU 0.3)", "Precision (IoU 0.3)", "Recall (IoU 0.5)"],
     [46, 16, 14], [65, None, None], "② GOOD ENOUGH — blind GE20 (16 images · 37 defects)",
     note="Gate 2 · reviewer effort 54.7 s / image (target ≤ 28 s).\nDEC 384: accepted as CALIBRATION PASS to proceed — thresholds to be calibrated by James.\n⚠ Video _14 is a metal tube, not a cable → process trial only, not acceptance.")
bars(fig.add_subplot(gs[2, 0]), ["Effort Stage 0 (s / image, 91–121)", "Effort Stage 1 OP04 (s / image)", "Correct class (%)", "Correct auto-decision (%)"],
     [106, 54.7, 90, 64], [28, 28, 70, 90], "③ STAGE 1 — batch OP04 (20 images, first real human labels)", unit=[" s", " s", "%", "%"],
     lower=[True, True, False, False],
     note="Effort: lower is better. ~48 % less effort than Stage 0 · 31 defects confirmed.\nCable A: 11 defects fell into the 'surely acceptable' zone.")
a = fig.add_subplot(gs[2, 1])
grp = ["GE20 blind\nRecall top-7 @0.3", "GE20 blind\nRecall @0.5", "GE20 blind\nRecall score≥0.3", "Per-video test set\nRecall @0.3", "Per-video test set\nPrecision @0.3"]
old, new = [46, 14, 24, 44, 68], [49, 22, 60, 54, 41]
y = np.arange(len(grp))
a.barh(y - 0.2, old, 0.38, color=OLD, label="p23 (current model)")
a.barh(y + 0.2, new, 0.38, color=NEW, label="New model (168 human boxes)")
for i, (o, n) in enumerate(zip(old, new)):
    a.text(o, i - 0.2, f" {o}%", va="center", fontsize=9.5, color="#444")
    a.text(n, i + 0.2, f" {n}%" + (" ↑" if n > o else " ↓"), va="center", fontsize=9.5, fontweight="bold", color=OK if n > o else BAD)
a.axvline(65, color=BAD, ls="--", lw=1)
a.text(66, 0.5, "recall\ntarget 65 %", color=BAD, fontsize=9, va="center")
a.set_yticks(y, grp, fontsize=9.8)
a.invert_yaxis()
a.set_xlim(0, 100)
a.spines[["top", "right"]].set_visible(False)
a.legend(loc="center right", bbox_to_anchor=(1.0, 0.62), fontsize=9.5, frameon=True)
a.set_title("④ STAGE 2 — RF-DETR retrained: old ↔ new", fontsize=13, fontweight="bold", loc="left")
a.text(0, -0.17, "New model finds more defects with tighter boxes — but more false alarms (precision 68 → 41 %).\nNot yet replacing p23 · needs more anomaly / cable B–C labels. Per-video set: ground truth from p23 proposals (favours p23).",
       transform=a.transAxes, fontsize=9.5, color="#555", va="top")
fig.text(0.01, 0.006, "Green = met · red = not met · sources: ALN-RPT-054 · runs/STAGE1/lo_OP04/chi_so.json · runs/GOOD_ENOUGH/ · runs/STAGE2/ds_43ed5c66d8/ · ledger SC-20261118-19…27",
         fontsize=9, color="#666")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT)
