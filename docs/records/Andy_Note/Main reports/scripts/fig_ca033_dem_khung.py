"""Hình SC-20261105-20 (CA-033): % cặp khung gần trùng (dHash ≤ 20 bit) theo khoảng cách khung trong cùng video — LineVue vs Hydro (số in từ scratchpad dem_khung.py, 05/11, V2).
    python "docs/records/Andy_Note/Main reports/scripts/fig_ca033_dem_khung.py" """
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
NHAN = ["1–3", "4–6", "7–12", "13–20", "21–30", "31–60", "61–120", "121–300", "301–1.000", "> 1.000"]
LV = [96, 86, 61, 44, 29, 17, 12, 5, 1, 0]
HY = [32, 24, 19, 18, 14, 12, 11, 10, 5, None]
fig, ax = plt.subplots(figsize=(9, 3.6))
x = range(len(NHAN))
ax.plot(list(x), LV, "o-", color="#256abf", label="LineVue (17 video)")
ax.plot([i for i, v in enumerate(HY) if v is not None], [v for v in HY if v is not None], "s-", color="#e15759", label="Hydro (18 video)")
ax.axvline(4, color="#9c9c9c", ls="--", lw=1)
ax.text(4.1, 80, "đệm 30 khung (E3)", fontsize=8, color="#52514e")
ax.set_xticks(list(x), NHAN, fontsize=8)
ax.set_xlabel("khoảng cách khung trong cùng video")
ax.set_ylabel("% cặp gần trùng (≤ 20 bit)")
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("LineVue cần ~300 khung để còn ≤ 5 % gần trùng; Hydro gần như không giảm (cả video giống nhau) — CA-033", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-20_CA033"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "gan_trung_theo_khoang_khung.png", dpi=130)
print("ok")