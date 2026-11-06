"""Hình b1 (README §5): 13 cấu hình đầu vào SAM 3 trên 76 box pilot — trạng thái OBB + bề rộng OBB trung vị so với vết ~2,5 px (RPT-022 S5).
    python experiments/ALN-EXP-030_20261104_SAM3_MASK_VET_LV/make_fig_b1.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
t = json.loads((ROOT / "runs/ALN-EXP-030/b1/ket_qua.json").read_text(encoding="utf-8"))["tom_tat"]
ten = list(t)
nh = [x.replace("_s", " S").replace("_k", " k") for x in ten]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
g = [t[x]["generated"] for x in ten]
u = [t[x]["uncertain"] for x in ten]
a1.bar(nh, g, color="#1a9850", label="obb_generated")
a1.bar(nh, u, bottom=g, color="#f28e2b", label="obb_uncertain (hầu hết > 3 mảnh)")
a1.set_ylabel("số box (76)")
a1.set_title("Trạng thái OBB — phóng mạnh (C, S nhỏ) → mask vỡ mảnh", fontsize=9)
a1.legend(fontsize=7, frameon=False)
a2.bar(nh, [t[x]["rong_trung_vi"] for x in ten], color="#4e79a7")
a2.axhline(2.5, color="#d62728", ls="--", lw=1)
a2.text(len(ten) - 0.5, 3.2, "vết ~2,5 px (S5)", color="#d62728", fontsize=7, ha="right")
a2.set_ylabel("bề rộng OBB trung vị (px)")
a2.set_title("Mask rộng 17–21 px ở mọi cấu hình — SAM 3 tô dải sợi, không tô vệt xước", fontsize=9)
for a in (a1, a2):
    a.tick_params(axis="x", labelsize=7, rotation=60)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "b1_13_cau_hinh.png", dpi=130)
print("ok")
