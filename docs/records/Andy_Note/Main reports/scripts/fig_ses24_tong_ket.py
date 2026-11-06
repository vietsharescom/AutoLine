"""Hình SC-20261106-05 (tổng kết phiên 24): điểm Andy chấm mù trên 10 ảnh `_09` (cham_diem_09_v1.json) — số điểm lỗi / bat_dinh mỗi ảnh.
    python "docs/records/Andy_Note/Main reports/scripts/fig_ses24_tong_ket.py" """
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
d = json.loads((ROOT / "projects/autoline/split/linevue/cham_diem_09_v1.json").read_text(encoding="utf-8"))
ma = list(d["anh"])
loi = [sum(p["loai"] == "loi" for p in d["anh"][m]["diem"]) for m in ma]
bd = [sum(p["loai"] == "bat_dinh" for p in d["anh"][m]["diem"]) for m in ma]
fig, ax = plt.subplots(figsize=(9, 3.2))
ax.bar(ma, loi, color="#256abf", label=f"điểm lỗi ({sum(loi)})")
ax.bar(ma, bd, bottom=loi, color="#bab0ac", label=f"bat_dinh ({sum(bd)})")
for i, m in enumerate(ma):
    if d["anh"][m]["khong_loi"]:
        ax.text(i, 0.15, "không lỗi", ha="center", fontsize=7, rotation=90)
ax.set_ylabel("điểm")
ax.tick_params(axis="x", labelsize=8)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
ax.set_title("Phiên 24 — Andy chấm điểm mù 10 ảnh _09 (video model chưa thấy; CVAT task 57; khoá sha 377a930d…)", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261106-05_SES24"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "diem_andy_09.png", dpi=130)
print("ok")
