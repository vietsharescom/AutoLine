"""SC-20261102-15: ALN-RPT-011 — tỉ lệ diện tích box chuyên gia được giữ sau tô nền, theo lớp (box_keep.csv, 3.864 box, V0)."""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
rows = list(csv.DictReader(open(ROOT / "docs/records/reports/ALN-RPT-011_20261102_NGHIEM_THU_FID003_CHUAN_HOA_HYDRO/box_keep.csv", encoding="utf-8")))
lop = sorted({r["lop"] for r in rows})
XANH, CAM, DO, CHU, MAT, NEN = "#2a78d6", "#eb6834", "#d64b2a", "#0b0b0b", "#52514e", "#fcfcfb"
a = [sum(float(r["keep"]) >= 0.9 for r in rows if r["lop"] == l) for l in lop]
b = [sum(0.5 <= float(r["keep"]) < 0.9 for r in rows if r["lop"] == l) for l in lop]
c = [sum(float(r["keep"]) < 0.5 for r in rows if r["lop"] == l) for l in lop]
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
ax.barh(lop, a, color=XANH, label="giữ ≥ 90 %")
ax.barh(lop, b, left=a, color=CAM, label="50–90 %")
ax.barh(lop, c, left=[x + y for x, y in zip(a, b)], color=DO, label="< 50 % (xem tận mắt T2c)")
for i, l in enumerate(lop):
    ax.text(a[i] + b[i] + c[i] + 10, i, f"{a[i] + b[i] + c[i]}", va="center", fontsize=8, color=MAT)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.tick_params(colors=CHU, labelsize=8.5)
ax.set_xlabel("số box chuyên gia Hydro", fontsize=8, color=MAT)
ax.legend(frameon=False, fontsize=8, loc="lower right")
ax.set_title("RPT-011 — box được giữ sau tô nền (4.798 ảnh): chỉ broken strand có box < 50 % (62)", fontsize=9.5, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "box_giu_theo_lop.png", facecolor=NEN)
