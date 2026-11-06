"""Hình K3 (README §3.2, Andy xem ~5 phút): 20 vết pilot ngẫu nhiên (seed 20261105) × A / B / C (S_min 256, k_le 1,2) / E loang —
chồng mask (tím) + OBB (vàng) + box người vẽ (xanh). Đọc mask đã lưu ở b1 / b1e, không chạy lại SAM.
    python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_k3.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m3  # noqa: E402

COT = [("A", m3.RUNS / "b1/mask", "A"), ("B S256 k1,2", m3.RUNS / "b1/mask", "B_s256_k1.2"),
       ("C S256 k1,2", m3.RUNS / "b1/mask", "C_s256_k1.2"), ("E loang", m3.RUNS / "b1e/mask", "E")]
items, _ = m3.nap_pilot()
chon = sorted(np.random.default_rng(m3.SEED).choice(len(items), 20, replace=False))
fig, ax = plt.subplots(10, 8, figsize=(16, 21))
for n, i in enumerate(chon):
    it = items[i]
    img = np.asarray(Image.open(m3.KHO / it["path"]).convert("RGB"))
    x0, y0, x1, y1 = it["xyxy"]
    c = max(48.0, 1.15 * max(x1 - x0, y1 - y0)) / 2
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    vx0, vy0 = int(max(0, cx - c)), int(max(0, cy - c))
    vx1, vy1 = int(min(img.shape[1], cx + c)), int(min(img.shape[0], cy + c))
    for k, (ten, d, ma) in enumerate(COT):
        a = ax[n // 2, (n % 2) * 4 + k]
        m = np.load(d / f"{ma}__{it['id'].replace(':', '_')}.npz")["m"]
        r = m3.M.obb_robust(m, tuple(min(max(v, 0), lim) for v, lim in zip(it["xyxy"], (img.shape[1], img.shape[0]) * 2)))
        v = img[vy0:vy1, vx0:vx1].astype(float)
        mm = m[vy0:vy1, vx0:vx1]
        v[mm] = 0.55 * v[mm] + 0.45 * np.array([200, 0, 200])
        a.imshow(v.astype(np.uint8), extent=(vx0, vx1, vy1, vy0))
        a.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], color="#1a9850", lw=0.8)
        if r["obb"] is not None:
            q = np.array(r["obb"] + [r["obb"][0]])
            a.plot(q[:, 0], q[:, 1], color="#ffd700", lw=0.8, ls="-" if r["trang_thai"] == "obb_generated" else ":")
        rong = f"{r['rong_px']:.0f}px" if r["rong_px"] else "-"
        a.set_title(f"{it['id']} · {ten}\n{r['trang_thai'].split('_')[-1]} · rộng {rong}" if k == 0 else
                    f"{ten}\n{r['trang_thai'].split('_')[-1]} · rộng {rong}", fontsize=6.5)
        a.set_xlim(vx0, vx1)
        a.set_ylim(vy1, vy0)
        a.axis("off")
fig.suptitle("K3 — 20 vết pilot × A / B / C / E · tím = mask · vàng = OBB (chấm = uncertain) · xanh = box Andy vẽ", fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.985))
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "k3_20vet_ABCE.jpg", dpi=110)
print("ok", [items[i]["id"] for i in chon])
