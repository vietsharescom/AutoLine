"""ALN-RPT-019 (meeting with James) — English figures. Every number below is copied from a run / README named next to it (V0);
LVL numbers are the old Andy standard (QĐ 128, not comparable with Hydro-standard results).
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_figs.py
"""
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = HERE / "figs"
F.mkdir(exist_ok=True)
B1, B2, B3, GREY, INK, INK2 = "#2a78d6", "#eb6834", "#1baf7a", "#c9c8c2", "#0b0b0b", "#52514e"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(F / name, dpi=150, facecolor="white")
    plt.close(fig)


def title(ax, t, s=None):
    ax.set_title(t, loc="left", fontsize=12, fontweight="bold", color=INK, pad=18 if s else 8)
    if s:
        ax.text(0, 1.02, s, transform=ax.transAxes, fontsize=9, color=INK2)


# --- 1. LVL phase: same drafts, different answer key -> different F1 (LVL-EXP-048, figure f1_rulers)
fig, ax = plt.subplots(figsize=(8, 3.6))
src = ["GPT strip", "Qwen A11", "Anomaly maps (old)"]
v1, va = [0.44, 0.19, 0.41], [0.42, 0.42, 0.36]
x = np.arange(3)
ax.bar(x - 0.18, v1, 0.34, color=GREY, label="answer key v1 (built from machine proposals)")
ax.bar(x + 0.18, va, 0.34, color=B1, label="answer key A (+59 defects Andy added)")
for i in range(3):
    ax.text(i - 0.18, v1[i] + 0.01, f"{v1[i]:.2f}", ha="center", fontsize=9)
    ax.text(i + 0.18, va[i] + 0.01, f"{va[i]:.2f}", ha="center", fontsize=9)
ax.set_xticks(x, src)
ax.set_ylabel("F1 (IoU 0.3)")
ax.set_ylim(0, 0.55)
ax.legend(frameon=False, fontsize=8.5, loc="upper right")
title(ax, "Old phase: the score moved with the answer key, not with the model", "LineVue, old Andy standard (incl. mold) — not comparable · LVL-EXP-048")
save(fig, "f1_lvl_ruler.png")

# --- 0. Before vs today (centre-hit recall, the one rule available in both phases)
# before: LVL-EXP-053 §9 (GPT 0.15–0.18, GPT + maps 0.23) · LVL-EXP-056 §4g (RF-DETR 0.45–0.52) — answer key GT3 v1.3 incl. mold
# today: ALN-EXP-027 (gold E3, Hydro standard, no mold): GPT v2.3 0.550 · RF-DETR Hydro 1 0.567 · merged U2 0.722 (mean of 3 seeds)
# before (GT3 v1.3, 254 defects): GPT IoU 0.3 0.098–0.110 · IoU 0.5 0.07 (LVL-EXP-053 score.json / e10) ·
#   RF-DETR IoU 0.3 0.165–0.287 · IoU 0.5 0.079–0.197 (LVL-EXP-056 analysis.json, GT3 R0-full_last / R1-tile_last)
# today (gold E3, 60 defects, EXP-027 mean of 3 seeds): GPT r03 0.367 · r05 0.283 · RF-DETR Hydro 1 r03 0.422 · r05 0.283
# Andy (phiên 21): both panels on box overlap only (IoU 0.3 / 0.5), line chart before → today; range = band, line = upper end
fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.3), sharey=True)
for ax, (rule, rows) in zip(axs, (
        ("box overlap IoU ≥ 0.3", (("GPT (zero-shot)", (0.098, 0.110), 0.367, B1), ("RF-DETR (trained)", (0.165, 0.287), 0.422, B2))),
        ("box overlap IoU ≥ 0.5 (main metric)", (("GPT (zero-shot)", (0.07, 0.07), 0.283, B1), ("RF-DETR (trained)", (0.079, 0.197), 0.283, B2))))):
    for k, (name, (lo, hi), tod, c) in enumerate(rows):
        ax.plot([0, 1], [hi, tod], "-o", color=c, lw=2, label=name)
        if hi > lo:
            ax.vlines(0, lo, hi, color=c, lw=6, alpha=0.35)
        bt = f"{lo:.2f}" if hi == lo else f"{lo:.2f}–{hi:.2f}"
        ax.text(-0.06, (lo + hi) / 2, bt, ha="right", va="center", fontsize=9, color=c)
        dy = 0.015 * (1 if k == 0 else -1) if rows[0][2] == rows[1][2] else 0  # equal end points: GPT above, RF-DETR below
        ax.text(1.06, tod + dy, f"{tod:.2f}", ha="left", va="center", fontsize=9.5, fontweight="bold", color=c)
    ax.set_xticks([0, 1], ["28 Oct\nown labels incl. mold\n24 images · 254 defects", "today\nHydro standard, no mold\nblind gold E3 · 60 defects"],
                  fontsize=8.5)
    ax.set_xlim(-0.45, 1.35)
    ax.set_title(rule, fontsize=10.5, loc="left")
axs[0].set_ylim(0, 0.5)
axs[0].set_ylabel("share of defects found (recall)")
axs[0].legend(frameon=False, fontsize=8.5, loc="upper left")
fig.suptitle("Defects found by GPT and RF-DETR: before vs today, box-overlap rules only", x=0.01, ha="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.005, "different answer keys → read as a trend · ranges = several prompts / models of that time · drafts per image: GPT ≈ 2 → 3.7 · "
         "RF-DETR 10 → 6.0", fontsize=8.5, color=INK2)
save(fig, "f00_before_today.png")

# --- 0b. Lenient vs strict rule, schematic (IoU = overlap area / union area)
def _iou(a, b):
    ix = max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    return i / (a[2] * a[3] + b[2] * b[3] - i)


cases = [("A  piece of a long defect", (1, 0.5, 1.2, 8), (1.05, 3.4, 1.0, 2.0)),
         ("B  box too big", (1.6, 2, 0.8, 4), (0.4, 1.2, 3.2, 5.6)),
         ("C  box matches", (1, 1, 1.4, 6), (1.05, 1.4, 1.35, 5.4))]
fig, axs = plt.subplots(1, 3, figsize=(10, 4.2))
for ax, (t, g, p) in zip(axs, cases):
    ax.add_patch(plt.Rectangle(g[:2], g[2], g[3], fill=False, ec="#1baf7a", lw=3, label="defect (answer key)"))
    ax.add_patch(plt.Rectangle(p[:2], p[2], p[3], fill=False, ec="#d62828", lw=2.5, ls="--", label="draft box"))
    cx, cy = p[0] + p[2] / 2, p[1] + p[3] / 2
    ax.plot(cx, cy, "o", color="#d62828")
    v = _iou(g, p)
    ok_l = g[0] <= cx <= g[0] + g[2] and g[1] <= cy <= g[1] + g[3]
    ax.set_title(t, fontsize=10, loc="left")
    ax.text(0.1, -0.9, f"lenient (centre inside): {'HIT' if ok_l else 'miss'}\nstrict IoU = {v:.2f} → {'HIT' if v >= 0.5 else 'miss'}",
            fontsize=9.5, va="top")
    ax.set_xlim(0, 4)
    ax.set_ylim(-2.2, 9)
    ax.set_aspect("equal")
    ax.axis("off")
axs[2].legend(loc="upper right", fontsize=8.5, frameon=False, bbox_to_anchor=(1.05, 1.0))
fig.suptitle("Lenient rule: the draft's centre (dot) falls inside the defect. Strict rule: the boxes overlap by IoU ≥ 0.5",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.text(0.01, 0.01, "IoU = overlap area ÷ area covered by both boxes. Long thin defects (A) pass the lenient rule but fail the strict one.",
         fontsize=8.5, color=INK2)
save(fig, "f00b_rules.png")

# --- 1b. Results on 28 Oct: GPT vs RF-DETR on the blind answer key GT3 v1.3 (24 images, 254 defects, mold counted as a defect)
# same scoring for all: centre-hit 1-to-1, one class 'defect' · GPT / maps: LVL-EXP-053 §9 · RF-DETR: LVL-EXP-056 §4g (K = 10, last ckpt)
src = ["GPT\n(plain prompt)", "GPT\n+ class card", "anomaly maps\n+ Qwen", "GPT + maps\n(merged)", "RF-DETR\n7-class, strip tiles",
       "RF-DETR\n1-class, full image"]
P = [1.00, 1.00, 0.70, 0.80, 0.48, 0.55]
R = [0.15, 0.18, 0.14, 0.23, 0.45, 0.52]
F1 = [2 * p * r / (p + r) for p, r in zip(P, R)]
fig, ax = plt.subplots(figsize=(11, 4.2))
x = np.arange(len(src))
for off, v, c, n in ((-0.27, P, B1, "precision"), (0, R, B2, "recall"), (0.27, F1, B3, "F1")):
    ax.bar(x + off, v, 0.26, color=c, label=n)
    for a, b in zip(x + off, v):
        ax.text(a, b + 0.015, f"{b:.2f}", ha="center", fontsize=8.5)
ax.set_xticks(x, src, fontsize=9)
ax.set_ylim(0, 1.12)
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.62, 0.9))
ax.axvspan(3.5, 5.5, color="#1baf7a", alpha=0.07)
ax.text(4.5, 1.06, "trained detector", ha="center", fontsize=9, color=INK2)
ax.text(1.5, 1.06, "zero-shot / no LineVue training", ha="center", fontsize=9, color=INK2)
title(ax, "LineVue, 28 Oct: GPT is precise but finds few defects; a detector trained on LineVue finds about half",
      "blind answer key: 24 images · 254 defects (mold counted as a defect — old label standard) · same scoring for every source")
save(fig, "f0_lvl_end.png")

# --- 2. Classes: Hydro vs LineVue (Hydro: 236 (group, class) pairs, EXP-017 units; LineVue: boxes pilot T11 + E3 + Q4, Hydro rules)
cls = ["long scratch", "crushed", "deposit", "welded", "broken", "bent", "spaced"]
hy = [24, 29, 39, 17, 31, 15, 81]
lv = [39 + 24 + 22, 33 + 26 + 26, 9 + 7 + 7, 1 + 3 + 0, 0, 0, 0]
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for ax, v, c, t in ((axs[0], hy, B1, "Hydro-Québec (expert labels)\nphysical defects (group × class), n = 236"),
                    (axs[1], lv, B2, "LineVue (Andy, Hydro rules)\nboxes in pilot + E3 + Q4, n = 197")):
    ax.barh(cls[::-1], v[::-1], color=c)
    for i, n in enumerate(v[::-1]):
        ax.text(n + 1, i, str(n), va="center", fontsize=9)
    ax.set_title(t, fontsize=10, color=INK, loc="left")
fig.suptitle("Two datasets, two different defect mixes", x=0.01, ha="left", fontsize=12, fontweight="bold")
save(fig, "f2_class_mix.png")

# --- 3. Defect size in strand widths (EXP-016, medians, range midpoint) + strand width
size = {"broken": 1.7, "crushed": 3.0, "welded": 4.3, "deposit": 5.9, "bent": 9.8, "spaced": 15.8, "long scratch": 21.3}
fig, ax = plt.subplots(figsize=(8, 3.6))
k = list(size)
ax.barh(k, [size[c] for c in k], color=[B2 if c in ("long scratch", "crushed", "deposit", "welded") else B1 for c in k])
for i, c in enumerate(k):
    ax.text(size[c] + 0.3, i, f"{size[c]:.1f}", va="center", fontsize=9)
ax.set_xlabel("median defect length, in strand widths (Hydro expert boxes)")
title(ax, "Defect length varies 12x between classes; LineVue's two main classes sit at both ends",
      "orange = classes present in LineVue · 1 strand ≈ 36 px in Hydro, ≈ 73 px in LineVue (≈ 2×) · EXP-016, LVL-EXP-046")
save(fig, "f3_defect_size.png")

# --- 4. (moved to make_group.py — class vs group pictures, v0.5)

# --- 5. GPT region finding: prompts move along one P–R line (EXP-019)
fig, ax = plt.subplots(figsize=(6.5, 4.3))
pts = [("prompt v2.2", 0.10, 0.42), ("open prompt", 0.15, 0.32), ("prompt v2.3", 0.26, 0.20)]
ax.plot([p[1] for p in pts], [p[2] for p in pts], "--", color=GREY)
for n, r, p in pts:
    ax.scatter(r, p, s=80, color=B2, zorder=3)
    ax.annotate(n, (r, p), xytext=(6, 4), textcoords="offset points", fontsize=9)
ax.scatter(0.30, 0.42, s=80, color=B1, zorder=3)
ax.annotate("Hydro (prompt v2.2)", (0.30, 0.42), xytext=(6, 4), textcoords="offset points", fontsize=9)
ax.set_xlabel("recall (IoU 0.5)")
ax.set_ylabel("precision (IoU 0.5)")
ax.set_xlim(0, 0.45)
ax.set_ylim(0, 0.5)
title(ax, "GPT zero-shot: prompts trade precision for recall", "LineVue pilot 25 images (orange) · Hydro 258 frames (blue) · EXP-019")
save(fig, "f5_gpt_prompts.png")

# --- 6. GPT naming per class (EXP-017 Hydro M1; T11 LineVue)
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6), gridspec_kw={"width_ratios": [7, 3]})
hc = ["long scratch", "spaced", "welded", "deposit", "broken", "crushed", "bent"]
hok, hn = [22, 68, 11, 23, 18, 10, 2], [24, 81, 17, 39, 31, 29, 15]
axs[0].barh(hc[::-1], [a / b for a, b in zip(hok, hn)][::-1], color=B1)
for i, (a, b) in enumerate(list(zip(hok, hn))[::-1]):
    axs[0].text(a / b + 0.02, i, f"{a}/{b}", va="center", fontsize=9)
axs[0].set_xlim(0, 1.15)
axs[0].set_title("Hydro, expert boxes (macro 0.58)", fontsize=10, loc="left")
lc, lok, ln = ["long scratch", "deposit", "crushed"], [38, 5, 0], [39, 9, 33]
axs[1].barh(lc[::-1], [a / b for a, b in zip(lok, ln)][::-1], color=B2)
for i, (a, b) in enumerate(list(zip(lok, ln))[::-1]):
    axs[1].text(a / b + 0.02, i, f"{a}/{b}", va="center", fontsize=9)
axs[1].set_xlim(0, 1.3)
axs[1].set_title("LineVue pilot (54 %)", fontsize=10, loc="left")
fig.suptitle("GPT names Hydro classes moderately, but fails on LineVue 'crushed' (25 / 33 → long scratch)", x=0.01, ha="left",
             fontsize=11.5, fontweight="bold")
save(fig, "f6_gpt_naming.png")

# --- 7. Detector: Hydro initialisation (EXP-026) + Stage-0 gate on gold E3 (EXP-027)
fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8))
axs[0].bar(["COCO", "Hydro 7-class", "Hydro 1-class"], [0.44, 0.53, 0.56], color=[GREY, B1, B1])
for i, v in enumerate([0.44, 0.53, 0.56]):
    axs[0].text(i, v + 0.01, f"{v:.2f}", ha="center")
axs[0].set_ylim(0, 0.7)
axs[0].set_ylabel("recall (IoU 0.3), mean of 3 seeds")
axs[0].set_title("RF-DETR learns from ~20 LineVue images per fold;\nHydro start beats COCO in every seed (pilot, 5-fold)", fontsize=10, loc="left")
srcs = ["RF-DETR\nHydro 1", "GPT v2.3", "GPT + RF-DETR\n(merged)"]
# EXP-027 ket_qua.json nhanh.*: r03 · r05 · p (mean of 3 seeds) — Andy (phiên 21): box-overlap rules only, no centre-hit
r3, r5, p3 = [0.422, 0.367, 0.517], [0.283, 0.283, 0.378], [0.226, 0.328, 0.237]
x = np.arange(3)
axs[1].bar(x - 0.27, r3, 0.26, color=B3, label="recall, IoU 0.3")
axs[1].bar(x, r5, 0.26, color=B1, label="recall, IoU 0.5 (main)")
axs[1].bar(x + 0.27, p3, 0.26, color=B2, label="precision, IoU 0.3")
for xs, vs in ((x - 0.27, r3), (x, r5), (x + 0.27, p3)):
    for a, b in zip(xs, vs):
        axs[1].text(a, b + 0.01, f"{b:.2f}", ha="center", fontsize=8)
axs[1].set_xticks(x, srcs)
axs[1].set_ylim(0, 0.85)
axs[1].legend(frameon=False, fontsize=8, loc="upper left")
axs[1].set_title("Blind gold E3 (20 images, 60 defects):\nmerging two sources finds the most defects", fontsize=10, loc="left")
save(fig, "f7_detector_gate.png")

# --- 8. Precision work (EXP-032): boxes to delete, pilot vs new batch Q4
fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.6))
for ax, (t, a, b, ra, rb) in zip(axs, (("pilot 23 images (seed 0, chosen here)", 88, 48, 0.421, 0.421),
                                        ("new batch Q4, 30 images (locked, one run, 3 seeds)", 81.0, 57.7, 0.170, 0.164))):
    ax.bar(["merged draft (U2)", "locked config\n(top 7 + filters)"], [a, b], color=[GREY, B3])
    ax.text(0, a + 1, f"{a:.0f}", ha="center")
    ax.text(1, b + 1, f"{b:.0f}  ({(b - a) / a:+.0%})", ha="center")
    ax.set_ylabel("boxes a reviewer must delete")
    ax.set_title(f"{t}\nrecall IoU 0.5: {ra:.2f} → {rb:.2f}", fontsize=9.5, loc="left")
fig.suptitle("Cheap filtering removes about 30 % of the boxes a person must delete, without losing defects", x=0.01, ha="left",
             fontsize=11.5, fontweight="bold")
save(fig, "f8_precision.png")

# --- 9. Box size drawn by the labeller, per batch (EXP-032 §4.5)
fig, ax = plt.subplots(figsize=(8, 3.2))
for i, (n, p) in enumerate((("pilot (82)", "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json"), ("gold E3 (60)", "runs/ALN-135/cvat/e3_khoa_20261103.json"),
                            ("batch Q4 (55)", "runs/ALN-135/cvat/q4_khoa_20261104.json"))):
    d = json.loads((ROOT / p).read_text(encoding="utf-8"))["anh"]
    v = np.array([max(b["bbox"][2], b["bbox"][3]) for x in d.values() for b in x["box"]])
    ax.boxplot([v], positions=[i], widths=0.5, orientation="horizontal")
    ax.text(np.median(v), i + 0.35, f"median {np.median(v):.0f} px · {np.mean(v > 400):.0%} longer than 400 px", ha="center", fontsize=8.5)
ax.set_yticks([0, 1, 2], ["pilot (82)", "gold E3 (60)", "batch Q4 (55)"])
ax.set_xlabel("long side of the labeller's box (px, 1920 × 1080 image)")
title(ax, "Same labeller, longer boxes in Q4 → IoU 0.5 recall halves (0.17) while centre-hit stays 0.82")
save(fig, "f9_box_size.png")

# --- LVL English figures reused as-is (read-only copy, QĐ 128)
LVL = Path(r"D:\LineVue_Label\docs\records\reports\LVL-RPT-030_20261025_MEETING_ISSUES_LINEVUE\figs")
for a, b in (("fig3_class_mix.png", "l1_lvl_class_mix.png"), ("fig1_gt3_precision_recall.png", "l2_lvl_gt3.png"),
             ("fig6_gpt_strip.png", "l3_lvl_gpt_strip.png"), ("fig2_customer_folders.png", "l4_lvl_customer_folders.png")):
    shutil.copyfile(LVL / a, F / b)
print("ok")
