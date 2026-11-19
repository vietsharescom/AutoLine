"""So sánh CÙNG ĐIỀU KIỆN (Andy Tin #2476): tìm vết top-7 / ảnh (nháp B = cấu hình B, QĐ 310 / 311), GT người vẽ tay độc lập.
Tuần trước: EXP-119 README §3 cấu hình B — pilot 23 ảnh / 76 vết · Q4 30 ảnh / 55 vết (dự đoán OOF).
Tuần này: GE20 vẽ mù 16 ảnh / 37 vết — p23 + model mới (runs/GOOD_ENOUGH/ge20_cong1.json · ge20_p23_vs_ds_43ed5c66d8.json)."""
from math import sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figs" / "meeting_20261118_so_sanh.png"


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


# (nhãn, R@0,3, n vết, P@0,3, R@0,5, màu)
D = [("Tuần trước · pilot\n(EXP-119, 23 ảnh / 76 vết)", 40, 76, 0.26, 0.34, "#9aa0a6"),
     ("Tuần trước · Q4\n(EXP-119, 30 ảnh / 55 vết)", 0.52 * 55, 55, 0.15, 0.28, "#9aa0a6"),
     ("Tuần này · p23\n(GE20 vẽ mù, 16 ảnh / 37 vết)", 17, 37, 0.15, 0.14, "#2f6fdb"),
     ("Tuần này · model mới\n(GE20 vẽ mù, 16 ảnh / 37 vết)", 18, 37, 0.16, 0.22, "#1a7f37")]
fig, ax = plt.subplots(1, 3, figsize=(17, 6.2), gridspec_kw={"width_ratios": [1.5, 1, 1]})
fig.suptitle("Tìm vết LineVue — CÙNG điều kiện: top-7 box / ảnh · GT người vẽ tay độc lập", fontsize=16, fontweight="bold")
y = np.arange(len(D))
for i, (ten, k, n, p, r5, mau) in enumerate(D):
    r = k / n
    lo, hi = wilson(k, n)
    ax[0].barh(i, r, color=mau)
    ax[0].errorbar(r, i, xerr=[[r - lo], [hi - r]], fmt="none", ecolor="#222", capsize=5)
    ax[0].text(hi + 0.01, i, f"{r:.2f}".replace(".", ",") + f"  ({'≈' if k != int(k) else ''}{round(k)}/{n})  KTC {lo:.2f}–{hi:.2f}".replace(".", ","), va="center", fontsize=10)
    ax[1].barh(i, p, color=mau)
    ax[1].text(p + 0.01, i, f"{p:.2f}".replace(".", ","), va="center", fontsize=10.5)
    ax[2].barh(i, r5, color=mau)
    ax[2].text(r5 + 0.01, i, f"{r5:.2f}".replace(".", ","), va="center", fontsize=10.5)
ax[0].axvline(0.65, color="#c62828", ls="--", lw=1)
ax[0].text(0.655, -0.55, "mục tiêu 0,65", color="#c62828", fontsize=9.5)
for a, t, xm in zip(ax, ["Recall @IoU 0,3 (± KTC 95 %)", "Precision @IoU 0,3", "Recall @IoU 0,5 (box sát)"], [1.05, 0.5, 0.5]):
    a.set_title(t, fontsize=12.5, fontweight="bold", loc="left")
    a.set_xlim(0, xm)
    a.invert_yaxis()
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_yticks(y, [d[0] for d in D], fontsize=10)
ax[1].set_yticks(y, [])
ax[2].set_yticks(y, [])
fig.text(0.01, 0.01, "Đọc: Recall tuần này (0,46–0,49) nằm trong khoảng tin cậy của tuần trước (0,52–0,53) → KHÔNG khác có ý nghĩa với mẫu nhỏ. "
         "Khác rõ ở box sát (IoU 0,5: 0,28–0,34 → 0,14–0,22).\n"
         "Giả thuyết (chưa chứng minh): video _14 là ống kim loại, khác cáp. Nguồn: EXP-119 README §3 (cấu hình B) · runs/GOOD_ENOUGH/ · sổ cái SC-20261114-22 · SC-20261118-21 / 26.",
         fontsize=9.5, color="#444")
plt.tight_layout(rect=[0, 0.08, 1, 0.93])
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125)
print(OUT)
for ten, k, n, *_ in D:
    print(ten.replace("\n", " "), round(k / n, 3), [round(x, 2) for x in wilson(k, n)])
