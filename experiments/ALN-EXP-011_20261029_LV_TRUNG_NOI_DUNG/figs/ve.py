"""ALN-EXP-011 figs (v1.1, Andy #626, CA-021): vẽ bù từ results/ lượt chính thức — KHÔNG chạy lại, KHÔNG đổi số (V0). Không dùng ảnh khách.

  python experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/figs/ve.py
→ t1_t4_va_t3.png: trái = T1–T4 so ngưỡng (results/tong_hop.json) · phải = phân bố sai lệch bộ ba T3 (results/bo_ba.csv) so ngưỡng 10 %.
"""
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
th = json.loads((RES / "tong_hop.json").read_text(encoding="utf-8"))
bo = list(csv.DictReader((RES / "bo_ba.csv").open(encoding="utf-8")))
sl = [float(r["sai_lech"]) for r in bo if r["sai_lech"] not in ("", "nan")]
dat = sum(r["dat"] == "True" for r in bo) / len(bo)
assert abs(dat - th["T3"]["ti_le_dat"]) < 1e-3, (dat, th["T3"]["ti_le_dat"])   # khớp số README

XANH, CAM, MAT, CHU, NEN = "#2a78d6", "#eb6834", "#52514e", "#0b0b0b", "#fcfcfb"
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=150, facecolor=NEN, gridspec_kw={"width_ratios": [1.1, 1]})
muc = [("T1 Hydro: dịch dọc trung vị (px)", th["T1"]["dich_doc_trung_vi_px"], "380–480 px", th["T1"]["dat"]),
       ("T2 LineVue ghép được", th["T2"]["ti_le"], "≥ 80 %", th["T2"]["dat"]),
       ("T3 bộ ba tự nhất quán", th["T3"]["ti_le_dat"], "≥ 80 %", bool(th["T3"]["dat"])),
       ("T4 cặp nghi bám vật đứng yên", th["T4"]["ti_le_nghi_bam"], "≤ 5 %", bool(th["T4"]["dat"]))]
for ax in (a, b):
    ax.set_facecolor(NEN)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(colors=MAT, labelsize=8)
a.axis("off")
for i, (ten, v, nguong, ok) in enumerate(muc):
    y = 0.85 - i * 0.22
    gt = f"{v:.0f} px" if "px" in ten else f"{v:.1%}".replace(".", ",")
    a.text(0.0, y, ten, fontsize=9, color=CHU, transform=a.transAxes)
    a.text(0.0, y - 0.09, f"{gt}   (ngưỡng {nguong})", fontsize=9, color=MAT, transform=a.transAxes)
    a.text(0.93, y - 0.04, "ĐẠT" if ok else "KHÔNG", fontsize=9, color=XANH if ok else CAM, weight="bold", transform=a.transAxes, ha="right")
a.set_title("EXP-011 — T1 + T3 không đạt → KHÔNG ĐẠT (V0)", fontsize=10, color=CHU, loc="left")
b.hist([min(x, 1.0) for x in sl], bins=40, color=CAM, edgecolor=NEN)
b.axvline(0.10, color=CHU, linestyle="--", linewidth=1)
b.text(0.11, b.get_ylim()[1] * 0.9, f"ngưỡng 10 % — đạt {dat:.1%}".replace(".", ","), fontsize=8, color=CHU)
b.set_xlabel("T3: |dịch(a→c) − dịch(a→b) − dịch(b→c)| / |dịch(a→c)| (cắt ở 100 %)", fontsize=8, color=MAT)
b.set_ylabel(f"số bộ ba (n = {len(bo)})", fontsize=8, color=MAT)
b.set_title("Độ dịch không cộng nhất quán", fontsize=10, color=CHU, loc="left")
fig.tight_layout()
fig.savefig(HERE / "t1_t4_va_t3.png", facecolor=NEN)
print("[EXP-011 figs] đã vẽ t1_t4_va_t3.png", len(bo), round(dat, 4))
