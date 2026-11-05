"""Hình QĐ 135: GPT M1 trên pilot LineVue (T11, đã chạy — runs/ALN-044/m1/ket_qua.json). Chỉ đọc kết quả, không gọi API.
    python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/ve_m1_t11.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
d = json.loads((HERE.parents[1] / "runs" / "ALN-044" / "m1" / "ket_qua.json").read_text(encoding="utf-8"))
L = ["crushed", "long scratch", "deposit"]
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4))
n = [d["theo_lop"][k]["n"] for k in L]
ok = [d["theo_lop"][k].get("trung", 0) for k in L]
a.bar(range(3), n, color="#dddddd", label="boxes (Andy)")
a.bar(range(3), ok, color="#2a6fdb", label="GPT M1 correct")
for i in range(3):
    a.text(i, n[i] + 0.5, f"{ok[i]} / {n[i]}", ha="center", fontsize=10)
a.set_xticks(range(3), L)
a.set_title(f"(a) GPT M1 on LineVue pilot — {d['box_lop']['trung']} / {d['box_lop']['n']} correct (3 runs, T11)", fontsize=10)
a.legend(frameon=False, fontsize=8)
nh = d["nham_nhieu_nhat"][:5]
b.barh(range(len(nh)), [x[1] for x in nh], color="#e07b39")
b.set_yticks(range(len(nh)), [x[0] for x in nh])
b.invert_yaxis()
b.set_title("(b) Most frequent confusions — 'long scratch' for almost everything", fontsize=10)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "m1_t11_pilot.png", dpi=130)
print("ok")
