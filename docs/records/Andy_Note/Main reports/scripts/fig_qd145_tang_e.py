"""Hình SC-20261105-12 (QĐ 145): 76 box pilot (box người vẽ) — σₙ (MAD trong box) và d_max của luật loang FID-008 v0.4 §3.6;
đường 3σₙ = ngưỡng gieo. Mô tả lý do phân tầng E ở EXP-030 b2 (README v0.6 §3.4 số phụ 3). Pilot đã xem ở b1e — không chọn gì.
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd145_tang_e.py\""""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(next((ROOT / "experiments").glob("ALN-EXP-030_*"))))
import m3  # noqa: E402

items, _ = m3.nap_pilot()
s, d, anh = [], [], {}
for it in items:
    if it["path"] not in anh:
        anh = {it["path"]: np.asarray(Image.open(m3.KHO / it["path"]).convert("RGB"))}
    _, meta = m3.M.loang(anh[it["path"]], it["xyxy"])
    s.append(meta["sigma_n"])
    d.append(meta["d_max"])
s, d = np.array(s), np.array(d)
gieo = d >= m3.M.NGUONG["lg_gieo"] * s
fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.scatter(s[gieo], d[gieo], s=18, color="#1a9850", label=f"gieo được ({gieo.sum()})")
ax.scatter(s[~gieo], d[~gieo], s=18, color="#d62728", label=f"không gieo ({(~gieo).sum()})")
x = np.linspace(0, s.max() * 1.05, 50)
ax.plot(x, 3 * x, color="#555", ls="--", lw=1)
ax.text(x[-1], 3 * x[-1], "d_max = 3σₙ", fontsize=8, ha="right", va="bottom")
for v in (15, 40):
    ax.axvline(v, color="#999", lw=0.6, ls=":")
ax.set_xlabel("σₙ = 1,4826 × MAD trong box (mức xám)")
ax.set_ylabel("d_max trên 3 mặt cắt gieo (mức xám)")
ax.set_title("Loang (E) trên 76 box pilot: σₙ lớn (vân sợi) → khó gieo\nvạch chấm = ranh tầng σₙ 15 / 40 (số phụ 3, README v0.6)", fontsize=9)
ax.legend(fontsize=8, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-12_QD145/e_sigma_dmax_76box.png", dpi=130)
print("ok", int(gieo.sum()), "gieo /", len(s), "· σₙ trung vị", round(float(np.median(s)), 1))