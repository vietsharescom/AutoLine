"""Hình sổ cái SC-20261105-09 (QĐ 142): tỉ lệ box xoay theo lớp — chuyên gia Hydro (3 cáp) vs pilot Andy (nhãn bản ALN-176).
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd142_xoay.py"
Góc quy về [0°, 45°] (xoay 90° = box thẳng đổi cạnh); "xoay" = góc > 0,5°."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]


def goc(r):
    r = (r or 0) % 90
    return min(r, 90 - r)


hy = {}
for f in ("cable_1.json", "cable_2.json", "cable_3.json"):
    d = json.loads((ROOT / "data/raw/cableinspect_ad" / f).read_text(encoding="utf-8"))
    cn = {c["id"]: c["name"] for c in d["categories"]}
    for x in d["annotations"]:
        hy.setdefault(cn[x["category_id"]], []).append(goc(x.get("attributes", {}).get("rotation")))
an = {}
for v in json.loads((ROOT / "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json").read_text(encoding="utf-8"))["anh"].values():
    for b in v["box"]:
        an.setdefault(b["lop"], []).append(goc(b.get("rotation")))
lop = sorted(hy, key=lambda c: -len(hy[c]))
ty = lambda v: 100 * sum(g > 0.5 for g in v) / len(v) if v else 0  # noqa: E731
tat_hy = [g for v in hy.values() for g in v]
tat_an = [g for v in an.values() for g in v]
fig, ax = plt.subplots(figsize=(9, 4))
x = range(len(lop) + 1)
nh = ["TẤT CẢ"] + lop
v1 = [ty(tat_hy)] + [ty(hy[c]) for c in lop]
v2 = [ty(tat_an)] + [ty(an.get(c, [])) for c in lop]
ax.bar([i - 0.2 for i in x], v1, 0.4, color="#4e79a7", label=f"Hydro chuyên gia ({len(tat_hy)} box)")
ax.bar([i + 0.2 for i in x], v2, 0.4, color="#f28e2b", label=f"Pilot Andy ({len(tat_an)} box)")
for i, c in enumerate(nh):
    n = len(tat_an) if i == 0 else len(an.get(c, []))
    ax.text(i + 0.2, v2[i] + 1, f"n={n}", ha="center", fontsize=7, color="#555")
ax.set_xticks(list(x), [c.replace(" strand", "") for c in nh], fontsize=8)
ax.set_ylabel("% box xoay (> 0,5°)")
ax.set_title("QĐ 142 — Hydro gần như không xoay box (4,5 %) → số chính so box thẳng (AABB)", fontsize=9)
ax.legend(fontsize=8, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-09_QD142/ty_le_box_xoay.png"
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=130)
print("ok", round(ty(tat_hy), 1), round(ty(tat_an), 1))
