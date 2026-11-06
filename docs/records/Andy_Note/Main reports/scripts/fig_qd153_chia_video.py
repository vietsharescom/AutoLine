"""Hình SC-20261106-01 (QĐ 153): chia LineVue theo video — ảnh mỗi video tô theo vai (train · gold _09 · test _14), số ảnh từ sheet 7 DATASET_TABLE.
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd153_chia_video.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
V = [("19", 284), ("29", 255), ("20", 252), ("14", 226), ("09", 194), ("04", 173), ("05", 148), ("40", 138), ("15", 119), ("22", 107),
     ("47", 73), ("old1", 73), ("old2", 65), ("old3", 40), ("49", 22), ("old4", 22), ("46", 11)]
MAU = {"09": "#f28e2b", "14": "#e15759"}
fig, ax = plt.subplots(figsize=(10, 3.6))
for i, (v, n) in enumerate(V):
    ax.bar(i, n, color=MAU.get(v, "#256abf"))
    ax.text(i, n + 4, str(n), ha="center", fontsize=7)
ax.set_xticks(range(len(V)), [v if v.startswith("old") else f"ni_{v}" for v, _ in V], rotation=45, ha="right", fontsize=8)
ax.set_ylabel("ảnh")
from matplotlib.patches import Patch  # noqa: E402
ax.legend(handles=[Patch(color="#256abf", label="train 15 video · 1.782 ảnh (81 %)"), Patch(color="#f28e2b", label="gold _09 · 194 (8,7 %)"),
                   Patch(color="#e15759", label="test _14 · 226 (10,1 %)")], frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("QĐ 153 — LineVue chia theo trọn video (17 video · 2.202 ảnh); 5 bộ đã vẽ đều ở phía train", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261106-01_QD153"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "chia_theo_video.png", dpi=130)
print("ok")