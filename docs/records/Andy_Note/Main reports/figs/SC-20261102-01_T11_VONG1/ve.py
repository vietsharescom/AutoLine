"""SC-20261102-01: T11 vòng 1 vẽ mù — số box theo lớp trên 25 ảnh LineVue (V0).

Số đếm chép từ runs/ALN-044/cvat/vong1_khoa_20261102_b2.json (sha 1354d48b9079…, ngoài git — dữ liệu khách);
có tệp đó thì đọc lại và kiểm khớp.
"""
import json
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
DEM = {"long scratch": 39, "crushed": 33, "deposit": 9, "welded strand": 1, "broken strand": 0, "bent strand": 0, "spaced strand": 0,
       "bat_dinh (không chắc / không phải lỗi)": 8}
f = ROOT / "runs" / "ALN-044" / "cvat" / "vong1_khoa_20261102_b2.json"
if f.exists():
    a = json.loads(f.read_text(encoding="utf-8"))["anh"].values()
    c = Counter(b["lop"] for r in a for b in r["box"])
    assert all(c[k] == v for k, v in DEM.items() if not k.startswith("bat_dinh")), c
    assert sum(len(r["bat_dinh"]) for r in a) == DEM["bat_dinh (không chắc / không phải lỗi)"]
XANH, XAM, MAT, CHU, NEN = "#2a78d6", "#c3c2b7", "#52514e", "#0b0b0b", "#fcfcfb"

ten = list(DEM)
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
y = list(range(len(ten)))[::-1]
ax.barh(y, [DEM[k] for k in ten], height=0.6, color=[XAM if k.startswith("bat_dinh") else XANH for k in ten], edgecolor=NEN, linewidth=2)
for v, k in zip(y, ten):
    ax.text(DEM[k] + 0.5, v, str(DEM[k]), va="center", fontsize=8, color=MAT)
ax.set_yticks(y, ten, fontsize=8.5, color=CHU)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.tick_params(axis="x", colors=MAT, labelsize=8)
ax.grid(axis="x", color="#e6e5e0", linewidth=0.6)
ax.set_axisbelow(True)
ax.set_xlabel("số box · 25 ảnh pilot (5 ảnh không lỗi) · Andy vẽ mù, chưa xem đề xuất GPT", fontsize=8, color=MAT)
ax.set_title("T11 vòng 1 — LineVue gần như chỉ có xước / crushed nhẹ / deposit (V0)", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "t11_vong1.png", facecolor=NEN)
