"""Hình ALN-RPT-020: lô thử Stage 1 L01 — phút / ảnh (active · idle) + thao tác theo loại + lý do loại bỏ. Chỉ đọc runs/STAGE1/lo_L01.
    python docs/records/reports/ALN-RPT-020_20261104_NGHIEM_THU_FID009_PHAN_A/ve.py"""
import collections
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
D = HERE.parents[3] / "runs" / "STAGE1" / "lo_L01"
tg = json.loads((D / "thoi_gian.json").read_text(encoding="utf-8"))
tt = json.loads((D / "thao_tac.json").read_text(encoding="utf-8"))
am = json.loads((D / "mau_am.json").read_text(encoding="utf-8"))
anh = sorted(tg["theo_anh"])
fig, (a, b, c) = plt.subplots(1, 3, figsize=(15, 4.2), gridspec_kw={"width_ratios": [1.5, 1.2, 0.8]})
act = [tg["theo_anh"][f]["active_s"] / 60 for f in anh]
idl = [tg["theo_anh"][f]["idle_s"] / 60 for f in anh]
a.bar(range(len(anh)), act, color="#2a6fdb", label="active")
a.bar(range(len(anh)), idl, bottom=act, color="#cccccc", label="idle (gap > 120 s)")
a.set_xticks(range(len(anh)), [f.split("-")[-1] for f in anh])
a.set_xlabel("image (L01-xx)")
a.set_ylabel("minutes")
a.set_title(f"(a) Time per image — active {tg['active_s'] / 60:.1f} min vs CVAT working_time {tg['working_time_cvat_s'] / 60:.1f} min "
            f"({tg['T5_lech']:+.1%}, T5 {'PASS' if tg['T5'] == 'DAT' else 'FAIL'})", fontsize=9)
a.legend(fontsize=8, frameon=False)
ten = {"gan_lop": "assign class", "sua_hinh": "fix shape", "xoa": "reject", "them": "add (missed)", "giu_nguyen": "keep as is",
       "doi_lop": "change class", "danh_bat_dinh": "mark uncertain"}
k = [x for x in ("gan_lop", "sua_hinh", "xoa", "them", "giu_nguyen", "doi_lop", "danh_bat_dinh")]
b.barh(range(len(k)), [tt["dem"][x] for x in k], color="#6aa84f")
for i, x in enumerate(k):
    b.text(tt["dem"][x] + 0.5, i, str(tt["dem"][x]), va="center", fontsize=9)
b.set_yticks(range(len(k)), [ten[x] for x in k])
b.invert_yaxis()
b.set_title("(b) Actions on 69 machine boxes (10 images)", fontsize=9)
ly = collections.Counter(x["ly_do"] for x in am)
c.barh(range(len(ly)), list(ly.values()), color="#e07b39")
c.set_yticks(range(len(ly)), list(ly))
c.invert_yaxis()
c.set_title("(c) Reject reasons", fontsize=9)
for ax in (a, b, c):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "figs" / "l01_ket_qua.png", dpi=130)
print("ok")
