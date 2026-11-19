"""Lớp LineVue Andy định nghĩa (QĐ 376: LONG_SCRATCH · ABRASION · DEPOSIT + OTHER) — tỉ lệ + ảnh mẫu thật (Andy Tin #2483).
Nguồn: (1) runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json — 345 box Andy XẾP LỚP (185 ảnh, QĐ 337 / 350)
(2) runs/STAGE1/nhan_tich_luy/{OP04,X141,X113V1,X113V2}.json — box Andy XÁC NHẬN (lớp máy, Andy đổi khi sai)
(3) ALN-RPT-049 — 917 ảnh, lớp do MÁY gọi (đối chiếu). Tham số --en: chữ tiếng Anh."""
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image  # noqa: E402

EN = "--en" in sys.argv
L = (lambda vi, en: en if EN else vi)
ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parents[1] / "figs" / ("lop_linevue_en.png" if EN else "lop_linevue.png")
LOP = ["LONG_SCRATCH", "ABRASION", "DEPOSIT"]
MAU = {"LONG_SCRATCH": "#2f6fdb", "ABRASION": "#fb8c00", "DEPOSIT": "#6d4c41", "OTHER": "#9aa0a6"}
MAP118 = {"long scratch": "LONG_SCRATCH", "abrasion": "ABRASION", "deposit": "DEPOSIT"}

e118 = json.loads((ROOT / "runs/ALN-EXP-118/cvat/exp118_cong_lop_khoa_20261115.json").read_text(encoding="utf-8"))
ds118 = {a["path"]: a for a in json.loads((ROOT / "runs/ALN-EXP-118/cvat/exp118_danh_sach_20261115.json").read_text(encoding="utf-8"))["anh"]}
c1 = Counter(MAP118[b["lop"]] for v in e118["anh"].values() for b in v["box"])
c2 = Counter()
for lo in ("OP04", "X141", "X113V1", "X113V2"):
    for a in json.loads((ROOT / f"runs/STAGE1/nhan_tich_luy/{lo}.json").read_text(encoding="utf-8"))["anh"]:
        for n in a["nhan"]:
            c2[n["lop"] if n["lop"] in LOP else "OTHER"] += 1
c3 = Counter({"LONG_SCRATCH": 3216 + 1468, "ABRASION": 858 + 320, "DEPOSIT": 243 + 643})   # RPT-049 §5 (vết good + anomaly)
NGUON = [(L(f"Andy xếp lớp\n(EXP-118 · {sum(c1.values())} box)", f"Andy-classified\n(EXP-118 · {sum(c1.values())} boxes)"), c1),
         (L(f"Andy xác nhận Stage 0 / 1\n({sum(c2.values())} box)", f"Andy-confirmed Stage 0 / 1\n({sum(c2.values())} boxes)"), c2),
         (L(f"Máy gọi lớp · 917 ảnh\n({sum(c3.values())} vết, đối chiếu)", f"Machine-classified · 917 imgs\n({sum(c3.values())} marks, reference)"), c3)]

# ảnh mẫu: mỗi lớp 2 box lớn nhất trên ảnh gốc (tệp nằm trong data/raw/linevue)
mau = {l: [] for l in LOP}
for p, v in e118["anh"].items():
    a = ds118.get(p)
    if not a or not a["tep"].startswith("data/raw/linevue/"):
        continue
    for b in v["box"]:
        mau[MAP118[b["lop"]]].append((b["bbox"][2] * b["bbox"][3], a["tep"], b["bbox"], a["video"]))
for l in LOP:
    mau[l] = sorted(mau[l], reverse=True)
    chon, vids = [], set()
    for x in mau[l]:
        if x[3] not in vids:
            chon.append(x)
            vids.add(x[3])
        if len(chon) == 2:
            break
    mau[l] = chon

fig = plt.figure(figsize=(18, 9))
gs = fig.add_gridspec(2, 4, width_ratios=[1.7, 1, 1, 1], wspace=0.15, hspace=0.25)
fig.suptitle(L("Lớp LineVue Andy định nghĩa (QĐ 376) — tỉ lệ và ảnh mẫu thật", "LineVue defect classes defined by Andy (DEC 376) — share and real examples"),
             fontsize=17, fontweight="bold")
a = fig.add_subplot(gs[:, 0])
for i, (ten, c) in enumerate(NGUON):
    tong, x = sum(c.values()), 0
    for l in LOP + ["OTHER"]:
        v = c.get(l, 0)
        if not v:
            continue
        p = v / tong
        a.barh(i, p, left=x, color=MAU[l], edgecolor="white")
        if p > 0.06:
            a.text(x + p / 2, i, f"{p:.0%}\n({v})", ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
        x += p
a.set_yticks(range(len(NGUON)), [n[0] for n in NGUON], fontsize=10.5)
a.invert_yaxis()
a.set_xlim(0, 1)
a.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "25 %", "50 %", "75 %", "100 %"])
a.spines[["top", "right"]].set_visible(False)
from matplotlib.patches import Patch
a.legend(handles=[Patch(color=MAU[l], label=l if l != "OTHER" else L("OTHER / chưa rõ", "OTHER / uncertain")) for l in LOP + ["OTHER"]],
         loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=4, fontsize=10, frameon=False)
a.set_title(L("Tỉ lệ từng lớp", "Share of each class"), fontsize=13, fontweight="bold", loc="left")

DN = {"LONG_SCRATCH": L("vạch / rãnh mảnh, liên tục, dọc sợi", "thin continuous line / groove along strand"),
      "ABRASION": L("mặt sợi sáng, xơ, phá vân", "bright, frayed strand surface"),
      "DEPOSIT": L("dấu tối, gọn (bám bẩn / cháy)", "dark compact mark (deposit / burn)")}
for j, l in enumerate(LOP):
    for k, (_, tep, bb, vid) in enumerate(mau[l]):
        ax = fig.add_subplot(gs[k, j + 1])
        im = Image.open(ROOT / tep).convert("RGB")
        x, y, w, h = bb
        le = max(w, h) * 0.6
        ax.imshow(im.crop((int(max(0, x - le)), int(max(0, y - le)), int(min(im.width, x + w + le)), int(min(im.height, y + h + le)))))
        ox, oy = max(0, x - le), max(0, y - le)
        ax.add_patch(plt.Rectangle((x - ox, y - oy), w, h, fill=False, ec=MAU[l], lw=2.5))
        ax.axis("off")
        if k == 0:
            ax.set_title(f"{l}\n{DN[l]}", fontsize=11, fontweight="bold", color=MAU[l])
        ax.text(0.02, 0.02, vid if len(vid) < 24 else "old_old_defect_folder", transform=ax.transAxes, fontsize=8, color="white", bbox=dict(fc="black", alpha=0.5, pad=1))
fig.text(0.01, 0.01, L("Nguồn: EXP-118 cổng lớp (Andy xếp lớp, QĐ 337 / 350) · kho nhãn Stage 1 (OP04 · X141 · X113 lô 1 / 2) · ALN-RPT-049 (917 ảnh, lớp máy) · "
                       "không dùng nhãn LineVue v1.5 (QĐ 92)",
                       "Sources: EXP-118 class gate (Andy-classified) · Stage 1 label store (OP04 · X141 · X113) · ALN-RPT-049 (917 images, machine classes) · "
                       "LineVue v1.5 labels not used (DEC 92)"), fontsize=9, color="#666")
OUT.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(OUT, dpi=125, bbox_inches="tight")
print(OUT, dict(c1), dict(c2))
