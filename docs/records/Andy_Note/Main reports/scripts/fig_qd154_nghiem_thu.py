"""Hình SC-20261106-03 (QĐ 154): bộ LineVue nào làm thước nghiệm thu — 5 bộ đã có đáp án + ~10 ảnh `_09` chấm điểm; màu = vai.
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd154_nghiem_thu.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
# (bộ, ảnh, vai) — số ảnh từ sheet 9 DATASET_TABLE; `_09` ~10 = kế hoạch FID-002 v0.6 §3.3
B = [("Pilot T11", 25, "hoc"), ("E2", 10, "hoc"), ("L01", 10, "hoc"),
     ("Gold E3", 20, "chinh"), ("Q4", 30, "phu"), ("_09 chấm điểm", 10, "moi")]
MAU = {"hoc": "#bab0ac", "chinh": "#256abf", "phu": "#76b7e5", "moi": "#f28e2b"}
fig, ax = plt.subplots(figsize=(10, 3.4))
for i, (b, n, v) in enumerate(B):
    ax.bar(i, n, color=MAU[v])
    ax.text(i, n + 0.6, ("~" if v == "moi" else "") + str(n), ha="center", fontsize=8)
ax.set_xticks(range(len(B)), [b for b, _, _ in B], fontsize=8)
ax.set_ylabel("ảnh")
ax.legend(handles=[Patch(color=MAU["hoc"], label="học / đã học — không làm thước"),
                   Patch(color=MAU["chinh"], label="thước chính (chưa train)"),
                   Patch(color=MAU["phu"], label="thước phụ (đã dùng chọn cấu hình)"),
                   Patch(color=MAU["moi"], label="video mới — Andy chấm điểm, không box")], frameon=False, fontsize=7, loc="upper left", bbox_to_anchor=(1.0, 1.0))
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("QĐ 154 — nghiệm thu LineVue: E3 + Q4 (đáp án đã có) + ~10 ảnh _09 chấm điểm; không vẽ gold _09", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261106-03_QD154"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "thuoc_nghiem_thu.png", dpi=130)
print("ok")
