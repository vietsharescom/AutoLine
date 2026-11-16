"""Hình EXP-134 v1.1 — recall theo lớp: A0_cũ (tham khảo) · A · B · máy EXP-118; + % lỗi thật bị gọi NON_DEFECT. Đọc runs/ALN-EXP-134/v11/cham.json."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[3]
k = json.loads((ROOT / "runs/ALN-EXP-134/v11/cham.json").read_text(encoding="utf-8"))
L = ["LONG_SCRATCH", "DEPOSIT", "ABRASION"]
tk = k["tham_khao"]["A0_cu_va_may_EXP118_218_box"]
s = {"A0_cũ (tham khảo)": [tk[x]["gpt_cu"] / tk[x]["n"] for x in L],
     "A (Class Card v2)": [k["nhanh"]["A"][x]["recall"] for x in L],
     "B (+ Feature Card)": [k["nhanh"]["B"][x]["recall"] for x in L],
     "Máy EXP-118": [tk[x]["may_exp118"] / tk[x]["n"] for x in L]}
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [3, 1.2]})
w = 0.2
for i, (t, v) in enumerate(s.items()):
    ax[0].bar([j + (i - 1.5) * w for j in range(3)], v, w, label=t)
ax[0].set_xticks(range(3)); ax[0].set_xticklabels(L); ax[0].set_ylim(0, 1); ax[0].set_ylabel("recall (đúng / nhãn Andy v5)")
ax[0].set_title(f"EXP-134 v1.1 · 222 box · macro-F1 A {k['nhanh']['A']['macro_f1']} → B {k['nhanh']['B']['macro_f1']} (B−A KTC {k['ktc95_video']['B-A']})", fontsize=10)
ax[0].legend(fontsize=8)
ax[1].bar(["A", "B"], [k["nhanh"]["A"]["non_defect_tren_loi_that"], k["nhanh"]["B"]["non_defect_tren_loi_that"]], color="#c0504d")
ax[1].set_ylim(0, 1); ax[1].set_title("lỗi thật bị gọi NON_DEFECT", fontsize=10)
plt.tight_layout()
plt.savefig(Path(__file__).with_name("v11_recall_theo_lop.png"), dpi=130)
print("ok")
