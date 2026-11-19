"""Sơ đồ thiết kế kết hợp LineVue + Hydro — tiêu chuẩn 2 tầng · LineVue làm trước, Hydro sau (Andy Tin #2486 / #2487; QĐ 324 / 374 / 380).
Đề xuất định hướng — chưa là QĐ (giai đoạn 2 do Andy mở)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "ket_hop_linevue_hydro_en.png"
HY, LV, CH, XAM, DO = "#6a1b9a", "#1565c0", "#2e7d32", "#616161", "#c62828"

fig, a = plt.subplots(figsize=(18, 11.5))
a.set_xlim(0, 100)
a.set_ylim(0, 100)
a.axis("off")
fig.suptitle("Combined LineVue + Hydro design — two-tier standard", fontsize=21, fontweight="bold", y=0.985)


def hop(x, y, w, h, mau, tieu_de, noi_dung, fc="white", co=12.5, cn=10.6):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.6", fc=fc, ec=mau, lw=2.6))
    a.text(x + w / 2, y + h - 3.2, tieu_de, ha="center", va="center", fontsize=co, fontweight="bold", color=mau)
    a.text(x + w / 2, y + (h - 6) / 2, noi_dung, ha="center", va="center", fontsize=cn, linespacing=1.45)


def ten(x0, y0, x1, y1, mau="#444", nhan="", dx=0, dy=1.6):
    a.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=22, color=mau, lw=2.2))
    if nhan:
        a.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, nhan, ha="center", fontsize=9.8, color=mau, style="italic")


# nguồn
hop(1, 64, 27, 26, HY, "HYDRO — expert labels",
    "3,864 boxes · 976 masks · 7 classes\n+ rare: crushed · broken\nbent · spaced · welded\n\nSTRENGTH: defines WHAT the defect is\nWEAKNESS: no good images,\nnot the client", fc="#f6f0fa")
hop(72, 64, 27, 26, LV, "LINEVUE — client data",
    "590 good · 327 anomaly\n+ every box reviewer-confirmed\n3 main classes + OTHER\n\nSTRENGTH: CLIENT ACCEPTANCE LEVEL\nWEAKNESS: few anomalies,\nfew rare classes", fc="#eef4fc")
# tầng
hop(33, 72, 34, 18, HY, "TIER 1 · WHAT DEFECT IS IT (identification)",
    "Shared AutoLine class tree: 8 classes + OTHER (DEC 324)\nshape definitions · classifier (machine 0.744 > GPT 0.567)\n✔ in place — used as reference library", fc="#f6f0fa", cn=10.2)
hop(33, 46, 34, 20, LV, "TIER 2 · DOES THE CLIENT ACCEPT IT? (severity)",
    "Thresholds per CLIENT × CLASS × CABLE (A / B / C)\nmeasured in strand units: width · length · area · brightness\n3-zone rule: accept │ human decides │ defect\n✚ BEING BUILT — James to calibrate officially", fc="#eef4fc", cn=10.2)
ten(28.5, 80, 32.5, 80, HY, "defect definitions", dy=1.8)
ten(71.5, 74, 67.5, 60, LV, "good / anomaly", dx=3, dy=2.5)
ten(50, 71.5, 50, 66.6, "#444")
# luồng vận hành
hop(1, 25, 98, 15, CH, "OPERATING FLOW (shared by all sources)",
    "Cable image  →  cable profile (px / strand)  →  RF-DETR detection  →  feature measurement  →  TIER 1 classify  →  TIER 2 acceptance  →  human confirms  →  labels  →  retrain",
    fc="#f1f8f2", cn=11.2)
ten(50, 45.5, 50, 40.6, CH)
# lộ trình
GD = [(1, LV, "① PHASE 1 · LINEVUE (now · DEC 374)", "complete TIER 2 per cable type\n+ acceptance test on new cable videos (T45)", "#eef4fc"),
      (35, HY, "② PHASE 2 · HYDRO (next)", "bring Hydro into TIER 1: rare classes,\njoint detector training · leave-one-cable-out tests", "#f6f0fa"),
      (69, XAM, "③ NEW CLIENTS", "only add the client's own TIER 2\n(their good / anomaly) · TIER 1 reused", "#f4f4f4")]
for x, mau, t, s, fc in GD:
    hop(x, 3, 30, 15, mau, t, s, fc=fc, co=11.5, cn=10.2)
ten(31.3, 10.5, 34.7, 10.5, "#444")
ten(65.3, 10.5, 68.7, 10.5, "#444")
a.text(50, 20.6, "ROADMAP — LineVue first, Hydro next", ha="center", fontsize=13, fontweight="bold", color="#333")
fig.text(0.01, 0.005, "Hydro answers 'what defect' · LineVue answers 'does the client accept it'. Direction proposal — DEC 374 unchanged; phase 2 opened by Andy. "
         "Sources: DEC 324 · 374 · 376 · 380 · EXP-137 · EXP-140 · T50.", fontsize=9.5, color="#555")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT)
