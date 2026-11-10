"""ALN-EXP-066 — hình: ROC RF / pixel P1 (2 seed) + phân bố P1 box dưới gate 0,3 (trúng vs rác). → figs/ket_qua.png"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_curve

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1] / "runs/ALN-EXP-066"
K = json.loads((RUNS / "ket_qua.json").read_text(encoding="utf-8"))
fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
for s, ls in (("0", "-"), ("1", "--")):
    rows = json.loads((RUNS / f"box_s{s}.json").read_text(encoding="utf-8"))
    y = np.array([r["y"] for r in rows])
    for key, col, ten in (("rf", "tab:gray", "điểm RF"), ("p1", "tab:red", "pixel P1")):
        f, t, _ = roc_curve(y, [r[key] for r in rows])
        a = K["seed"][s]["auc_rf" if key == "rf" else "auc_p1"]
        ax[0].plot(f, t, ls, color=col, label=f"{ten} seed {s} — AUC {a:.2f}")
ax[0].plot([0, 1], [0, 1], ":", color="0.6")
ax[0].set_xlabel("tỉ lệ box rác bị giữ"); ax[0].set_ylabel("tỉ lệ box trúng vết được giữ")
ax[0].set_title("Tách box trúng / rác: pixel P1 tốt hơn điểm RF\n(Δ gộp − RF +0,11 / +0,12, KTC 95 % video chạm 0 → CHƯA RÕ)")
ax[0].legend(fontsize=8)
rows = json.loads((RUNS / "box_s0.json").read_text(encoding="utf-8"))
d = [r for r in rows if r["rf"] < 0.3]
bins = np.linspace(0, 1, 21)
ax[1].hist([r["p1"] for r in d if r["y"] == 1], bins, alpha=0.6, color="tab:green", label="box trúng vết")
ax[1].hist([r["p1"] for r in d if r["y"] == 0], bins, alpha=0.6, color="tab:gray", label="box rác")
ax[1].axvline(0.4, color="k", ls=":")
p = K["seed"]["0"]["bang_phu"]
ax[1].set_title(f"Box RF dưới gate 0,3 (đang bị bỏ) — seed 0\nP1 ≥ 0,4: trúng {p['duoi_gate_trung_p1_ge_0_4']}/{p['duoi_gate_trung']} · rác {p['duoi_gate_rac_p1_ge_0_4']}/{p['duoi_gate_rac']}")
ax[1].set_xlabel("P1 = tỉ lệ tương phản lớn nhất trong box"); ax[1].set_ylabel("số box"); ax[1].legend(fontsize=8)
fig.suptitle("ALN-EXP-066 — điểm đo pixel v3 chấm lại box RF · pilot 23 ảnh · RF p23 OOF", fontsize=11)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs/ket_qua.png", dpi=100)
print(HERE / "figs/ket_qua.png")
