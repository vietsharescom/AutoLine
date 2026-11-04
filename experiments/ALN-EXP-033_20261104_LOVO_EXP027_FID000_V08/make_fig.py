"""ALN-EXP-033 — hình kết quả từ lovo.json (không chấm lại gì).

    python experiments/ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08/make_fig.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "lovo.json").read_text(encoding="utf-8"))
T = d["tom_tat"]
TEN = {"u2_gpt_hydro1": "U2 (GPT + Hydro 1)", "p23_hydro1": "Hydro 1", "gpt_v23": "GPT v2.3",
       "p23_hydro7": "Hydro 7 (diag.)", "p23_coco": "COCO (diag.)"}
THU = ["u2_gpt_hydro1", "p23_hydro1", "gpt_v23", "p23_hydro7", "p23_coco"]
MAU = {"R": "#2a6fdb", "P": "#e07b39"}

fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.15, 1]})
for i, k in enumerate(THU):
    v, cong = T[k], T[k]["vai_tro"] == "cong"
    for j, (m, lo) in enumerate((("R_box_05", "do_nhay_R"), ("P_05", "do_nhay_P"))):
        y = i + (-0.14 if j == 0 else 0.14)
        c = MAU["R" if j == 0 else "P"]
        a.plot(v[lo], [y, y], color=c, lw=6, alpha=0.25 if cong else 0.12, solid_capstyle="butt")
        a.plot(v[m], y, "o", color=c, ms=8, alpha=1 if cong else 0.45)
        a.text(v[lo][1] + 0.01, y, f"{v[m]:.2f}", va="center", fontsize=9, color=c if cong else "#888")
    if k == "u2_gpt_hydro1":
        a.plot(v["R_tam"], i - 0.14, "x", color="#999", ms=8)
        a.text(v["R_tam"], i + 0.12, f"old gate number\n(centre-hit) {v['cu_r_tam']:.2f}", fontsize=8, color="#777", ha="center", va="top")
a.set_yticks(range(len(THU)), [TEN[k] for k in THU])
a.invert_yaxis()
a.set_xlim(0, 0.85)
a.set_xlabel("value on gold E3 (60 boxes · 20 images · 14 recording runs)")
a.set_title("(a) R box @ IoU 0.5 (blue) · P @ IoU 0.5 (orange)\ndot = all 14 runs · bar = range when one run is left out", fontsize=10)
a.grid(axis="x", alpha=0.3)
for s in ("top", "right"):
    a.spines[s].set_visible(False)

for k, c in (("u2_gpt_hydro1", "#2a6fdb"), ("p23_hydro1", "#6aa84f"), ("gpt_v23", "#a64d79")):
    rows = d["theo_seed"][k][0]["do_nhay"]["bang_14_luot"]
    b.plot(range(len(rows)), [r["dR"] for r in rows], "o-", color=c, ms=4, lw=1, label=f"{TEN[k]} (seed 0)")
b.axhspan(-0.10, 0.10, color="#eee", zorder=0)
b.axhline(0, color="#999", lw=0.8)
rows = d["theo_seed"]["u2_gpt_hydro1"][0]["do_nhay"]["bang_14_luot"]
b.set_xticks(range(len(rows)), [r["luot_bo"].replace("inspection_", "i").replace("old_video_", "ov").replace("_20240617", "") for r in rows], fontsize=8)
b.set_xlabel("recording run left out (i = inspection_ · ov = old_video_ · 20240617)")
b.set_ylabel("ΔR box @ 0.5 vs all 14 runs")
b.set_title("(b) Sensitivity per run — grey band = ±0.10 flag\n(not a 95 % CI; not a new-video test)", fontsize=10)
b.legend(fontsize=8, frameon=False, loc="lower left")
for s in ("top", "right"):
    b.spines[s].set_visible(False)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "f1_ket_qua.png", dpi=130)
print("ok figs/f1_ket_qua.png")
