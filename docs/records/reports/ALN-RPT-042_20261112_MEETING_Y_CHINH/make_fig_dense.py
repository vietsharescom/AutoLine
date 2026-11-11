"""ALN-RPT-042 — hình ví dụ vùng xước dày đặc: cắt 2 ô Q19 / Q21 từ hình EXP-078 (máy B0, Q4) và ghi chú tiếng Anh.
Nguồn: experiments/ALN-EXP-078_…/figs/anh_b0_q4.png (ve_anh.py). Không chạy lại model. → figs/f3_dense_example.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SRC = next((ROOT / "experiments").glob("ALN-EXP-078_*/figs/anh_b0_q4.png"))
im = Image.open(SRC).convert("RGB")
# ô hàng dưới của hình EXP-078 (1260 × 780): Q19 cột 1 · Q21 cột 2 (bỏ dòng tiêu đề tiếng Việt)
O = [("Q19 — answer key: 2 defects · machine: 10 boxes", (9, 452, 417, 682)),
     ("Q21 — answer key: 3 defects · machine: 9 boxes", (426, 452, 834, 682))]

fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
for ax, (t, box) in zip(axs, O):
    ax.imshow(im.crop(box))
    ax.set_title(t, fontsize=10)
    ax.axis("off")
fig.text(0.5, 0.02, "green = labeller's box · blue = machine box that matches · yellow = machine box off-shape (adjust) · "
         "red = extra machine box (delete) · magenta dashed = missed", ha="center", fontsize=8.5, color="#57606A")
fig.tight_layout(rect=(0, 0.06, 1, 1))
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "f3_dense_example.png", dpi=170)
print("ok")
