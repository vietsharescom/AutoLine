"""So prompt v2.2 (lượt chính) vs v2.3 (KHÁM PHÁ trên 25 ảnh đã xem, QĐ 97) — ×1: P, R, R tâm, box / ảnh, R theo lớp."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
a = json.loads((HERE.parent / "ket_qua_lv.json").read_text(encoding="utf-8"))["cau_hinh"]["x1"]
b = json.loads((HERE.parent / "ket_qua_lv_v23.json").read_text(encoding="utf-8"))["cau_hinh"]["x1"]
fig, axs = plt.subplots(1, 3, figsize=(12, 3.6), dpi=130)
ten = ["P", "R", "R tâm", "F1"]
va = [a["iou"]["p"], a["iou"]["r"], a["tam"]["r"], a["iou"]["f1"]]
vb = [b["iou"]["p"], b["iou"]["r"], b["tam"]["r"], b["iou"]["f1"]]
x = range(len(ten))
axs[0].bar([i - 0.2 for i in x], va, 0.4, label="v2.2 (chính)", color="#4c78a8")
axs[0].bar([i + 0.2 for i in x], vb, 0.4, label="v2.3 (khám phá)", color="#e45756")
axs[0].set_xticks(list(x), ten)
axs[0].set_ylim(0, 1)
axs[0].legend(fontsize=8)
axs[0].set_title("×1 — IoU 0,5 (R tâm: chẩn đoán)", fontsize=9)
axs[1].bar([0, 1], [a["box_gpt_moi_anh"], b["box_gpt_moi_anh"]], color=["#4c78a8", "#e45756"])
axs[1].bar([0, 1], [a["iou"]["fp_anh"], b["iou"]["fp_anh"]], color="none", edgecolor="black", hatch="//", label="phần FP / ảnh")
axs[1].set_xticks([0, 1], ["v2.2", "v2.3"])
axs[1].legend(fontsize=8)
axs[1].set_title("Box GPT / ảnh (gạch = FP / ảnh)", fontsize=9)
lop = list(a["r_theo_lop"])
axs[2].bar([i - 0.2 for i in range(len(lop))], [a["r_theo_lop"][k]["tp"] / a["r_theo_lop"][k]["n"] for k in lop], 0.4, color="#4c78a8", label="v2.2")
axs[2].bar([i + 0.2 for i in range(len(lop))], [b["r_theo_lop"][k]["tp"] / b["r_theo_lop"][k]["n"] for k in lop], 0.4, color="#e45756", label="v2.3")
axs[2].set_xticks(range(len(lop)), [f"{k}\n(n {a['r_theo_lop'][k]['n']})" for k in lop], fontsize=7)
axs[2].set_ylim(0, 1)
axs[2].legend(fontsize=8)
axs[2].set_title("R theo lớp (×1)", fontsize=9)
fig.suptitle("Prompt v2.3 = KHÁM PHÁ trên 25 ảnh đã xem (QĐ 97) — không phải phép đo độc lập", fontsize=9, color="#b00")
fig.tight_layout()
fig.savefig(HERE / "lv_v22_vs_v23.png")
print("ok")
