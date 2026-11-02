"""SC-20261102-16 (S1 / EXP-018 thử khô): box chuyên gia Hydro rơi khỏi ô 512 theo lớp (V0, 3.560 box sau bỏ vùng đệm)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent
L = ["long scratch", "spaced strand", "crushed", "broken strand", "deposit", "bent strand", "welded strand"]
roi = [180, 166, 30, 17, 1, 0, 0]; tong = [495, 1199, 376, 514, 558, 142, 276]
p = [r / t for r, t in zip(roi, tong)]
fig, ax = plt.subplots(figsize=(7.5, 3.3), dpi=150, facecolor="#fcfcfb")
ax.barh(L[::-1], p[::-1], color=["#d64b2a" if x > 0.05 else "#2a78d6" for x in p[::-1]])
for i, (r, t, x) in enumerate(zip(roi[::-1], tong[::-1], p[::-1])):
    ax.text(x + 0.005, i, f"{r} / {t} ({x:.1%})", va="center", fontsize=8)
ax.axvline(0.05, color="#52514e", ls="--", lw=0.8)
ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
ax.set_xlim(0, 0.45)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_title("S1 B1: box rơi khỏi ô 512 — 393 / 394 do box dài cắt qua ranh ô", fontsize=9.5, loc="left")
fig.tight_layout(); fig.savefig(HERE / "box_roi_theo_lop.png")