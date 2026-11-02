"""SC-20261102-03 (b): GPT M1 trên 90 box pilot — prompt cũ (ép chọn 7 lớp) vs prompt theo hồ sơ (được trả not_defect / out_of_scope / uncertain).
V0 — runs/ALN-044/m1/ket_qua.json + runs/ALN-044/m1_ho_so/ket_qua.json (ngoài git); số chép vào DEM, có tệp thì kiểm khớp."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
DEM = {"cu": {"gan_loi_vung_khong_loi": 6, "trung_andy": 44, "loi_that_goi_not_defect": 0},
       "moi": {"gan_loi_vung_khong_loi": 3, "trung_andy": 42, "loi_that_goi_not_defect": 3}}
for k, thu in (("cu", "m1"), ("moi", "m1_ho_so")):
    f = ROOT / "runs" / "ALN-044" / thu / "de_xuat.json"
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        kd = [v for v in d.values() if v["andy"] == "bat_dinh:khong_phai_loi"]
        assert sum(v["m1"]["status"] == "suggested" and v["m1"]["suggested_class"] not in ("not_defect", "out_of_scope") for v in kd) == DEM[k]["gan_loi_vung_khong_loi"]
        lop = [v for v in d.values() if not v["andy"].startswith("bat_dinh")]
        assert sum(v["m1"].get("suggested_class") == v["andy"] for v in lop) == DEM[k]["trung_andy"]
XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"
nhom = [("Vùng Andy cho là KHÔNG lỗi\nmà GPT vẫn gán lỗi (trên 7)", "gan_loi_vung_khong_loi"),
        ("Box lỗi GPT trùng lớp Andy\n(trên 82)", "trung_andy"),
        ("Box lỗi thật bị GPT\ngọi not_defect (trên 82)", "loi_that_goi_not_defect")]
fig, axs = plt.subplots(1, 3, figsize=(9, 3.4), dpi=150, facecolor=NEN)
for ax, (ten, k) in zip(axs, nhom):
    ax.set_facecolor(NEN)
    a, b = DEM["cu"][k], DEM["moi"][k]
    ax.bar([0, 1], [a, b], color=[CAM, XANH], width=0.6, edgecolor=NEN, linewidth=2)
    for x, v in ((0, a), (1, b)):
        ax.text(x, v + max(a, b) * 0.03 + 0.1, str(v), ha="center", fontsize=9, color=CHU)
    ax.set_xticks([0, 1], ["prompt cũ\n(ép 7 lớp)", "prompt mới\n(theo hồ sơ)"], fontsize=8, color=CHU)
    ax.set_title(ten, fontsize=8.5, color=CHU)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#d0cfca")
    ax.set_ylim(0, max(a, b) * 1.25 + 1)
fig.suptitle("Cho GPT quyền trả “không phải lỗi” → gán lỗi bừa giảm một nửa, gần như không mất box lỗi thật (V0, kiểm vận hành)",
             fontsize=9.5, color=CHU, x=0.01, ha="left")
fig.tight_layout()
fig.savefig(HERE / "gpt_truoc_sau.png", facecolor=NEN)