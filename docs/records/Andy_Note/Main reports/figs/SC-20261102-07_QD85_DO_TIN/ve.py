"""SC-20261102-07 (QĐ 85): độ tin theo nhãn GPT M1 gọi — đọc ma trận nhầm theo cột (EXP-017 ket_qua.json bao_them.ma_tran_m1, V0).
Ngưỡng hiển thị FID-007 v1.8 §3.8: đúng < 0,70 hoặc n < 15 → danh sách lớp ứng viên."""
import json
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
mt = json.loads(next((ROOT / "experiments").glob("ALN-EXP-017_*/ket_qua.json")).read_text(encoding="utf-8"))["bao_them"]["ma_tran_m1"]
col = defaultdict(Counter)
for that, row in mt.items():
    for goi, n in row.items():
        col[goi][that] += n
rows = sorted(((g, c[g] / sum(c.values()), sum(c.values())) for g, c in col.items() if g != "uncertain"), key=lambda r: r[1])
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150, facecolor=NEN)
ax.set_facecolor(NEN)
mau = [CAM if (p < 0.70 or n < 15) else XANH for _, p, n in rows]
ax.barh([r[0] for r in rows], [r[1] for r in rows], color=mau, edgecolor=NEN, linewidth=2)
for i, (g, p, n) in enumerate(rows):
    ax.text(p + 0.01, i, f"{p:.0%} ({round(p * n)} / {n})", va="center", fontsize=8, color=MAT)
ax.axvline(0.70, color=MAT, linewidth=0.8, linestyle="--")
ax.text(0.705, len(rows) - 0.45, "ngưỡng tạm 0,70", fontsize=7.5, color=MAT)
ax.set_xlim(0, 1.15)
ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#d0cfca")
ax.tick_params(axis="x", colors=MAT, labelsize=8)
ax.tick_params(axis="y", colors=CHU, labelsize=8.5)
ax.set_xlabel("khi GPT gọi nhãn này, chuyên gia Hydro cũng là nhãn đó (236 vết, V0)", fontsize=8, color=MAT)
ax.set_title("QĐ 85 — xanh: hiện 1 nhãn · cam: hiện danh sách lớp ứng viên cho người duyệt", fontsize=9.5, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "do_tin_theo_nhan.png", facecolor=NEN)
