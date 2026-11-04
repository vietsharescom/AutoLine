"""Hình ALN-EXP-027: R ghép tâm / R @ 0,3 / P theo nhánh trên gold E3 (TB 3 seed) + ngưỡng cổng ô 5. Chỉ đọc ket_qua.json."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent
k = json.loads((HERE.parent / "ket_qua.json").read_text(encoding="utf-8"))["nhanh"]
ten = {"p23_coco": "RF-DETR COCO", "p23_hydro7": "RF-DETR Hydro 7", "p23_hydro1": "RF-DETR Hydro 1", "gpt_v23": "GPT v2.3",
       "u2_gpt_hydro1": "Gộp GPT + Hydro 1", "p23e2_hydro1": "Hydro 1 + E2 (phụ)"}
ks = list(ten)
fig, ax = plt.subplots(figsize=(11, 4.6))
w = 0.26
for i, (m, lab, c) in enumerate([("r_tam", "R ghép tâm", "#1f5fae"), ("r03", "R @ IoU 0,3", "#2e7d32"), ("p", "P @ IoU 0,3", "#b36b00")]):
    xs = [j + (i - 1) * w for j in range(len(ks))]
    ax.bar(xs, [k[x][m] for x in ks], w, label=lab, color=c)
    for x, v in zip(xs, [k[x][m] for x in ks]):
        ax.text(x, v + 0.01, f"{v:.2f}", ha="center", fontsize=7)
ax.axhline(0.70, ls="--", c="#1f5fae", lw=1)
ax.axhline(0.40, ls="--", c="#2e7d32", lw=1)
ax.text(len(ks) - 0.5, 0.71, "YES: R tâm ≥ 0,70", fontsize=8, ha="right", color="#1f5fae")
ax.text(len(ks) - 0.5, 0.41, "YES: R @ 0,3 ≥ 0,40", fontsize=8, ha="right", color="#2e7d32")
ax.set_xticks(range(len(ks)), [ten[x] for x in ks], fontsize=9)
ax.set_ylim(0, 0.85)
ax.set_title("ALN-EXP-027 — nháp Stage 0 trên gold E3 (20 ảnh / 60 vết, TB 3 seed với RF-DETR)")
ax.legend(fontsize=8, loc="upper left")
fig.tight_layout()
fig.savefig(HERE / "exp027_ket_qua.png", dpi=130)
print(HERE / "exp027_ket_qua.png")
