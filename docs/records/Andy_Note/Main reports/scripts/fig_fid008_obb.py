"""Hình sổ cái SC-20261105-08: mask tổng hợp trong tests/test_mask_obb.py → OBB robust + trạng thái (ALN-FID-008 v0.2, QĐ 141).
    python "docs/records/Andy_Note/Main reports/scripts/fig_fid008_obb.py"
Không dùng dữ liệu thật — chỉ minh hoạ hành vi hàm thuần."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]
from autoline import mask_obb as M  # noqa: E402
from test_mask_obb import BOX, H, W, vach  # noqa: E402


def cham(m, y, x, s):
    m = m.copy()
    m[y:y + s, x:x + s] = True
    return m


CA = [("thẳng", vach(H, W, (930, 320), (930, 780), 3)),
      ("cong", vach(H, W, (930, 320), (940, 550), 3) | vach(H, W, (940, 550), (930, 780), 3)),
      ("đứt đoạn", vach(H, W, (930, 320), (930, 500), 3) | vach(H, W, (930, 540), (930, 780), 3)),
      ("2 vết song song", vach(H, W, (925, 320), (925, 780), 3) | vach(H, W, (935, 320), (935, 780), 3)),
      ("chấm xa trục (bỏ)", cham(vach(H, W, (930, 320), (930, 780), 3), 600, 952, 4)),
      ("rộng không đều", vach(H, W, (930, 320), (930, 550), 2) | vach(H, W, (930, 550), (930, 780), 8)),
      ("quá ngắn", vach(H, W, (930, 500), (930, 600), 7)),
      ("5 mảnh", np.any([vach(H, W, (930, y), (930, y + 60), 3) for y in (320, 420, 520, 620, 720)], 0))]
MAU = {"obb_generated": "#1a9850", "obb_uncertain": "#f28e2b", "fallback_original_box": "#d62728"}
fig, ax = plt.subplots(1, len(CA), figsize=(2.1 * len(CA), 6.2))
x0, y0, x1, y1 = BOX
for a, (ten, m) in zip(ax, CA):
    r = M.obb_robust(m, BOX)
    a.imshow(m[y0 - 20:y1 + 20, x0 - 40:x1 + 40], cmap="gray_r", extent=(x0 - 40, x1 + 40, y1 + 20, y0 - 20))
    a.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="#4e79a7", ls="--", lw=1))
    if r["obb"]:
        p = np.array(r["obb"] + [r["obb"][0]])
        a.plot(p[:, 0], p[:, 1], color=MAU[r["trang_thai"]], lw=1.6)
    a.set_title(f"{ten}\n{r['trang_thai'].replace('_', ' ')}", fontsize=8, color=MAU[r["trang_thai"]])
    a.set_xticks([]), a.set_yticks([])
    a.set_xlabel(f"dài {r['dai_px']:.0f} · rộng {r['rong_px']:.0f}" if r["dai_px"] else "", fontsize=7)
fig.suptitle("FID-008 obb_robust — mask tổng hợp (đen) · box nháp (xanh đứt) · OBB (màu = trạng thái)", fontsize=9)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-08_FID008/obb_robust_8_ca.png"
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=130)
print("ok", out)
