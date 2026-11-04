"""ALN-RPT-019 Appendix A — prompts as pictures: length / style vs result, and the structure of the prompt in use (v2.3).
Numbers (V0): finding regions = ALN-EXP-019 README §4 (LineVue pilot 25 images, IoU 0.5, P / R with 95 % CI by video);
naming = ALN-EXP-017 §4 (Hydro 236 expert defects, top-1 macro). Word counts are measured on the prompt files.
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_prompts.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = HERE / "figs"
E19 = ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG"
B1, B2, B3, GREY, INK, INK2 = "#2a78d6", "#eb6834", "#1baf7a", "#c9c8c2", "#0b0b0b", "#52514e"


def words(name):
    return len((E19 / name).read_text(encoding="utf-8").split())


fig, axs = plt.subplots(1, 3, figsize=(14, 4.4), gridspec_kw={"width_ratios": [4, 2.2, 3.6]})

# (a) finding regions: 3 prompts
ax = axs[0]
pr = [("open\n(short, generic)", "prompt_mo.txt", 0.32, (0.19, 0.44), 0.15, (0.09, 0.22)),
      ("v2.2\n(long, 'skip thin marks')", "prompt.txt", 0.42, (0.14, 0.64), 0.10, (0.03, 0.20)),
      ("v2.3 — in use\n(long, structured,\n'include narrow scratches')", "prompt_v23.txt", 0.20, (0.12, 0.27), 0.26, (0.16, 0.38))]
x = np.arange(3)
for off, k, c, lab in ((-0.18, 2, B1, "precision"), (0.18, 4, B2, "recall")):
    v = [p[k] for p in pr]
    lo = [p[k] - p[k + 1][0] for p in pr]
    hi = [p[k + 1][1] - p[k] for p in pr]
    ax.bar(x + off, v, 0.34, color=c, label=lab, yerr=[lo, hi], capsize=3, error_kw={"ecolor": INK2, "lw": 0.8})
    for a, b in zip(x + off, v):
        ax.text(a + 0.02, b / 2, f"{b:.2f}", ha="center", fontsize=9, color="white", fontweight="bold")
ax.set_xticks(x, [f"{p[0]}\n{words(p[1])} words" for p in pr], fontsize=8.5)
ax.set_ylim(0, 0.7)
ax.set_ylabel("IoU 0.5")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
ax.set_title("(a) Finding regions, LineVue pilot 25 images:\nwording moves the trade-off, it does not lift both", fontsize=10, loc="left")

# (b) naming: simple direct choice vs complex multi-step
ax = axs[1]
ax.bar([0, 1], [0.579, 0.252], 0.6, color=[B3, GREY])
for i, v in enumerate([0.579, 0.252]):
    ax.text(i, v + 0.015, f"{v:.2f}", ha="center", fontsize=10, fontweight="bold")
ax.axhline(0.143, ls="--", color=INK2, lw=0.8)
ax.text(0.5, 0.155, "always guess\n'spaced' 0.14", fontsize=7.5, color=INK2, ha="center", va="bottom")
ax.set_xticks([0, 1], ["M1 simple:\npick 1 of 7 classes", "M2 complex:\n12 yes / no questions\n→ rules → class"], fontsize=8.5)
ax.set_ylim(0, 0.7)
ax.set_ylabel("top-1 macro (Hydro, 236 defects)")
ax.set_title("(b) Naming: the direct question\nbeats the long reasoning chain", fontsize=10, loc="left")

# (c) structure of v2.3 (line counts of each block, from the file)
ax = axs[2]
blocks = [("1  What the image is", 2, GREY), ("2  Scope: only the conductor, ignore …", 4, B1), ("3  Method: scan end to end", 1, GREY),
          ("4  Report (include list)", 5, B3), ("5  Do not report (exclude list)", 4, B2), ("6  Do not name the class", 1, GREY),
          ("7  Box rule: one box per continuous damage", 3, B1), ("8  Output format: integers 0–1000, empty list", 2, GREY)]
y = 0
for n, k, c in blocks:
    ax.barh(-y - k / 2, 1, height=k * 0.92, color=c, alpha=0.85)
    ax.text(0.03, -y - k / 2, f"{n}   ({k} line{'s' if k > 1 else ''})", va="center", fontsize=8.5, color=INK)
    y += k
ax.set_xlim(0, 1)
ax.set_ylim(-y - 0.3, 0.3)
ax.set_axis_off()
ax.set_title(f"(c) Prompt in use (v2.3, {words('prompt_v23.txt')} words): fixed blocks,\n"
             "the include / exclude lists are what moved the score", fontsize=10, loc="left")

fig.suptitle("Prompts: length is not the lever — the include / exclude lists move the precision–recall point; a direct question beats a long chain",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.text(0.01, 0.005, "Whiskers = 95 % CI by video (EXP-019). Same 25 images for all three prompts, already seen while writing them → exploratory. "
         "Naming: EXP-017, pre-registered, Δ = −0.33 [−0.39; −0.26].", fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 0.95))
fig.savefig(F / "fA_prompts.png", dpi=150, facecolor="white")
plt.close(fig)
print("ok", {p[1]: words(p[1]) for p in pr})
