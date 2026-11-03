"""Hình E1-HY (chẩn đoán, prompt v2.2, ×1): R theo lớp chuyên gia · P / R theo nhóm tiếp xúc · so LineVue cùng prompt."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
hy = json.loads((HERE.parent / "ket_qua_hy.json").read_text(encoding="utf-8"))["cau_hinh"]["x1"]
lv = json.loads((HERE.parent / "ket_qua_lv.json").read_text(encoding="utf-8"))["cau_hinh"]["x1"]
fig, axs = plt.subplots(1, 3, figsize=(13, 3.8), dpi=130)
lop = sorted(hy["r_theo_lop"], key=lambda k: -hy["r_theo_lop"][k]["tp"] / hy["r_theo_lop"][k]["n"])
axs[0].bar(range(len(lop)), [hy["r_theo_lop"][k]["tp"] / hy["r_theo_lop"][k]["n"] for k in lop], color="#54a24b")
axs[0].set_xticks(range(len(lop)), [f"{k.replace(' ', chr(10))}\n({hy['r_theo_lop'][k]['tp']}/{hy['r_theo_lop'][k]['n']})" for k in lop], fontsize=7)
axs[0].set_ylim(0, 1)
axs[0].set_title("Hydro: R @ IoU 0,5 theo lớp chuyên gia (×1)", fontsize=9)
g = ["chua_xem", "da_xem", "hon_hop"]
for i, (k, mau) in enumerate((("p", "#4c78a8"), ("r", "#e45756"))):
    axs[1].bar([j + i * 0.38 for j in range(3)], [hy["theo_nhom"][x][k] or 0 for x in g], 0.36, color=mau, label=k.upper())
axs[1].set_xticks([j + 0.19 for j in range(3)], [f"{x}\n({hy['theo_nhom'][x]['tp'] + hy['theo_nhom'][x]['fn']} vết)" for x in g], fontsize=8)
axs[1].set_ylim(0, 1)
axs[1].legend(fontsize=8)
axs[1].set_title("Hydro: theo nhóm Andy đã xem / chưa xem", fontsize=9)
ten = ["P", "R", "R tâm"]
a = [lv["iou"]["p"], lv["iou"]["r"], lv["tam"]["r"]]
b = [hy["tong_226"]["p"], hy["tong_226"]["r"], hy["tong_226"]["r_tam"]]
axs[2].bar([i - 0.2 for i in range(3)], a, 0.4, color="#f58518", label="LineVue (82 vết Andy)")
axs[2].bar([i + 0.2 for i in range(3)], b, 0.4, color="#54a24b", label="Hydro (389 vết chuyên gia)")
axs[2].set_xticks(range(3), ten)
axs[2].set_ylim(0, 1)
axs[2].legend(fontsize=7)
axs[2].set_title("Cùng prompt v2.2, ×1 — không so trực tiếp làm kết luận", fontsize=9)
fig.suptitle("E1-HY: chẩn đoán trên tập chuyên gia đã tuyển chọn — không phải test độc lập", fontsize=9, color="#b00")
fig.tight_layout()
fig.savefig(HERE / "hy_chan_doan.png")
print("ok")
