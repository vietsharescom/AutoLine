"""Hình SC-20261106-04 (QĐ 155): gần trùng GIỮA các video LineVue — phân bố Hamming nhỏ nhất (dHash 256 bit) từ mỗi ảnh tới ảnh khác video.
Đọc runs/ALN-FID-002/gan_trung_video.json (python -m autoline.split.linevue gan_trung).
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd155_gan_trung_video.py" """
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
d = json.loads((ROOT / "runs/ALN-FID-002/gan_trung_video.json").read_text(encoding="utf-8"))
ty = d["ty_le_min_hamming_khac_video_le"]
fig, ax = plt.subplots(figsize=(8, 3.2))
xs = list(ty)
vals = [100 * ty[k] for k in xs]
top = max(max(vals), 1.0) * 1.3
ax.bar(xs, vals, color="#256abf")
ax.set_ylim(0, top)
for i, k in enumerate(xs):
    ax.text(i, 100 * ty[k] + top * 0.02, f"{100 * ty[k]:.1f} %", ha="center", fontsize=8)
ax.set_xlabel("ngưỡng Hamming (bit / 256)")
ax.set_ylabel("% ảnh có ảnh khác video gần hơn ngưỡng")
ax.spines[["top", "right"]].set_visible(False)
ax.set_title(f"QĐ 155 — gần trùng giữa {d['so_video']} video LineVue ({d['so_anh']} ảnh): min {d['min']} · trung vị {d['trung_vi']:.0f} bit "
             "(trong cùng video: 96 % ≤ 20 bit ở 1–3 khung)", fontsize=8)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261106-04_QD155"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "gan_trung_giua_video.png", dpi=130)
print("ok")
