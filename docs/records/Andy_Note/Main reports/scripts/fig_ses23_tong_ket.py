"""Hình SC-20261106-02 (tổng kết phiên 23): các bộ ảnh LineVue đang dùng — tên + mã + số ảnh + vai (theo sheet 9 DATASET_TABLE, QĐ 152 / 153).
    python "docs/records/Andy_Note/Main reports/scripts/fig_ses23_tong_ket.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
B = [("Pilot T11\npilot_t11", 25, "hoc"), ("E2\ne2", 10, "do"), ("Gold E3\ngold_e3", 20, "kiem"), ("Q4 EXP-032\nq4_exp032", 30, "kiem"),
     ("L01\nstage1_L01", 10, "hoc"), ("old_defect\nc39 (chưa vẽ)", 36, "hoc")]
MAU = {"hoc": "#256abf", "do": "#7f7f7f", "kiem": "#f28e2b"}
fig, ax = plt.subplots(figsize=(9, 3.4))
for i, (t, n, v) in enumerate(B):
    ax.bar(i, n, color=MAU[v])
    ax.text(i, n + 0.8, str(n), ha="center", fontsize=8)
ax.set_xticks(range(len(B)), [t for t, _, _ in B], fontsize=8)
ax.set_ylabel("ảnh")
ax.legend(handles=[Patch(color=MAU["hoc"], label="học"), Patch(color=MAU["do"], label="đo giờ (chưa cho học)"),
                   Patch(color=MAU["kiem"], label="kiểm nội bộ (không học)")], frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Phiên 23 — các bộ ảnh LineVue đang dùng: đều thuộc 1.782 ảnh phía train (QĐ 153); gold _09 / test _14 chưa đụng", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261106-02_SES23"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "bo_anh_linevue.png", dpi=130)
print("ok")
