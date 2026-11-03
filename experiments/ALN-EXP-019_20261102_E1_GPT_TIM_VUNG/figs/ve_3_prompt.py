"""Hình so 3 prompt trên 25 ảnh LineVue pilot, dải ×1 (QĐ 96 v2.2 · QĐ 97 v2.3 · QĐ 98 mở EXP-037) — đọc ket_qua_lv*.json.
    python experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/figs/ve_3_prompt.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
E = HERE.parent
BO = [("v2.2 (chính)", "ket_qua_lv.json", "#4C78A8"), ("mở EXP-037 (khám phá)", "ket_qua_lv_mo.json", "#F58518"),
      ("v2.3 (khám phá)", "ket_qua_lv_v23.json", "#54A24B")]
H = [(t, json.loads((E / f).read_text(encoding="utf-8"))["cau_hinh"]["x1"], c) for t, f, c in BO]

fig, ax = plt.subplots(1, 3, figsize=(16, 4.8))
chi = [("P @ IoU 0,5", lambda h: h["iou"]["p"]), ("R @ IoU 0,5", lambda h: h["iou"]["r"]), ("R ghép tâm", lambda h: h["tam"]["r"]),
       ("box GPT / ảnh ÷ 5", lambda h: h["box_gpt_moi_anh"] / 5)]
w = 0.26
for i, (t, h, c) in enumerate(H):
    v = [f(h) for _, f in chi]
    b = ax[0].bar([x + (i - 1) * w for x in range(len(chi))], v, w, label=t, color=c)
    ax[0].bar_label(b, labels=[f"{x:.2f}" if j < 3 else f"{h['box_gpt_moi_anh']:.1f}" for j, x in enumerate(v)], fontsize=8)
ax[0].set_xticks(range(len(chi)), [n for n, _ in chi], fontsize=9)
ax[0].set_ylim(0, 1)
ax[0].set_title("Tổng — 25 ảnh / 82 vết Andy (b3), dải ×1")
ax[0].legend(fontsize=8)
lop = ["long scratch", "crushed", "deposit", "welded strand"]
for i, (t, h, c) in enumerate(H):
    v = [h["r_theo_lop"][k]["tp"] / h["r_theo_lop"][k]["n"] for k in lop]
    b = ax[1].bar([x + (i - 1) * w for x in range(len(lop))], v, w, color=c)
    ax[1].bar_label(b, labels=[f"{h['r_theo_lop'][k]['tp']}/{h['r_theo_lop'][k]['n']}" for k in lop], fontsize=8)
ax[1].set_xticks(range(len(lop)), lop, fontsize=9)
ax[1].set_ylim(0, 1.1)
ax[1].set_title("R @ IoU 0,5 theo lớp Andy")
co = ["<20", "20-40", ">40"]
for i, (t, h, c) in enumerate(H):
    v = [h["r_theo_canh_ngan"][k]["tp"] / h["r_theo_canh_ngan"][k]["n"] for k in co]
    b = ax[2].bar([x + (i - 1) * w for x in range(len(co))], v, w, color=c)
    ax[2].bar_label(b, labels=[f"{h['r_theo_canh_ngan'][k]['tp']}/{h['r_theo_canh_ngan'][k]['n']}" for k in co], fontsize=8)
ax[2].set_xticks(range(len(co)), [f"cạnh ngắn {k} px" for k in co], fontsize=9)
ax[2].set_ylim(0, 1)
ax[2].set_title("R @ IoU 0,5 theo cỡ vết")
fig.suptitle("E1-LV — 3 prompt cùng 25 ảnh đã xem (v2.3 + mở = KHÁM PHÁ, không phải phép đo độc lập)", fontsize=11)
fig.tight_layout()
out = HERE / "lv_3_prompt.png"
fig.savefig(out, dpi=120)
print(out)
