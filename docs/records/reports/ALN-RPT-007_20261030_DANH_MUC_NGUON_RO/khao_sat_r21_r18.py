"""Khao sat R21 + R18 cua ALN-RPT-007 (QD 28, Andy Tin #233). Chi doc data/raw/linevue/. Khong co nguong chon theo ket qua:
R21 = anh trung y het (sha256) va gan trung (dHash 64 bit, Hamming <= 4 — nguong T4 da dung o EXP-000) cat ngang 2 video gold
       du kien new_inspection_09 / _14 voi video khac.
R18 = 3 danh sach 39 anh (khac co · PNG mang duoi .jpg · old_defect_folder) co phai cung mot tap khong.
Chay (tu goc repo): python docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/khao_sat_r21_r18.py
"""
import collections
import hashlib
import json
import pathlib
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data/raw/linevue"
HERE = pathlib.Path(__file__).resolve().parent
GOLD = {"new_inspection_09", "new_inspection_14"}
VID_RE = re.compile(r"^(?:val|train|test)?_?(anomaly|normal|good)_(.+?)_(?:unspecified|f\d)")


def video(name):
    v = VID_RE.match(name).group(2)
    return v.replace("_cable_deform", "")  # 2 anh new_inspection_22_cable_deform thuoc video 22


def dhash(img, n=8):
    g = np.asarray(img.convert("L").resize((n + 1, n)), dtype=np.int16)
    return int("".join("1" if b else "0" for b in (g[:, 1:] > g[:, :-1]).flatten()), 2)


files = sorted(p for p in RAW.rglob("*.jpg"))
info = []
for p in files:
    b = p.read_bytes()
    im = Image.open(p)
    info.append({"file": str(p.relative_to(RAW)).replace("\\", "/"), "name": p.name, "video": video(p.name),
                 "sha": hashlib.sha256(b).hexdigest(), "fmt": im.format, "size": im.size,
                 "dh": dhash(im), "is_png": b[:8] == b"\x89PNG\r\n\x1a\n"})
print("anh:", len(info))

# R21a — trung y het
by_sha = collections.defaultdict(list)
for r in info:
    by_sha[r["sha"]].append(r)
dup = [g for g in by_sha.values() if len(g) > 1]
dup_rows = [{"sha": g[0]["sha"][:12], "videos": sorted({r["video"] for r in g}), "files": [r["file"] for r in g]} for g in dup]
cross_gold_exact = [d for d in dup_rows if set(d["videos"]) & GOLD and len(set(d["videos"])) > 1]
print("nhom trung sha:", len(dup), "ban thua:", sum(len(g) - 1 for g in dup), "cat ngang gold:", len(cross_gold_exact))

# R21b — gan trung (dHash <= 4) giua anh video gold va anh video khac
gold = [r for r in info if r["video"] in GOLD]
other = [r for r in info if r["video"] not in GOLD]
og = np.array([r["dh"] for r in other], dtype=np.uint64)
near = []
for r in gold:
    x = np.bitwise_xor(og, np.uint64(r["dh"]))
    d = np.array([bin(int(v)).count("1") for v in x])
    for j in np.where(d <= 4)[0]:
        near.append({"gold": r["file"], "other": other[j]["file"], "other_video": other[j]["video"], "hamming": int(d[j])})
print("cap gan trung gold <-> video khac (dHash <= 4):", len(near))

# R18 — 3 danh sach 39 anh
sizes = collections.Counter(r["size"] for r in info)
main_size = sizes.most_common(1)[0][0]
odd_size = {r["file"] for r in info if r["size"] != main_size}
png_jpg = {r["file"] for r in info if r["is_png"]}
old_def = {r["file"] for r in info if r["video"] == "old_old_defect_folder"}
r18 = {"co_chinh": list(main_size), "khac_co": len(odd_size), "png_duoi_jpg": len(png_jpg), "old_defect_folder": len(old_def),
       "khac_co_giao_png": len(odd_size & png_jpg), "khac_co_giao_old": len(odd_size & old_def), "png_giao_old": len(png_jpg & old_def),
       "ca_ba_trung_nhau": odd_size == png_jpg == old_def,
       "old_defect_trung_sha_voi_video_khac": sorted({v for d in dup_rows if any("old_defect" in f for f in d["files"]) for v in d["videos"]} - {"old_old_defect_folder"})}
print("R18:", r18)

out = {"so_anh": len(info), "R21_trung_y_het": {"nhom": len(dup), "ban_thua": sum(len(g) - 1 for g in dup), "danh_sach": dup_rows,
                                                 "cat_ngang_video_gold": cross_gold_exact},
       "R21_gan_trung_gold_dhash_le_4": {"so_cap": len(near), "cap": near[:200]}, "R18": r18}
(HERE / "khao_sat_r21_r18.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# Hinh: R21 — moi nhom trung sha: video nao; R18 — so do Venn dang bang
fig, axs = plt.subplots(1, 2, figsize=(15, 4.6), gridspec_kw={"width_ratios": [1.4, 1]})
ax = axs[0]
vids = sorted({v for d in dup_rows for v in d["videos"]})
for i, d in enumerate(dup_rows):
    for v in d["videos"]:
        ax.scatter(vids.index(v), i, s=80, c="#d62728" if v in GOLD else "#1f77b4")
    if len(d["videos"]) > 1:
        ax.plot([vids.index(v) for v in d["videos"]], [i] * len(d["videos"]), c="#999", lw=1)
ax.set_xticks(range(len(vids))); ax.set_xticklabels([v.replace("new_inspection_", "ni_").replace("old_old_", "old_")[:22] for v in vids], rotation=40, ha="right", fontsize=8)
ax.set_yticks(range(len(dup_rows))); ax.set_yticklabels([d["sha"] for d in dup_rows], fontsize=7)
ax.set_title(f"R21 — {len(dup_rows)} nhóm ảnh trùng y hệt (sha256): nằm ở video nào\n"
             f"đỏ = video gold dự kiến · cắt ngang gold: {len(cross_gold_exact)} nhóm · gần trùng gold↔video khác (dHash ≤ 4): {len(near)} cặp", fontsize=10)
ax = axs[1]; ax.axis("off")
rows = [["Danh sách", "Số ảnh"], ["khác cỡ (≠ %d × %d)" % tuple(main_size), r18["khac_co"]], ["PNG mang đuôi .jpg", r18["png_duoi_jpg"]],
        ["old_defect_folder", r18["old_defect_folder"]], ["khác cỡ ∩ PNG", r18["khac_co_giao_png"]], ["khác cỡ ∩ old_defect", r18["khac_co_giao_old"]],
        ["PNG ∩ old_defect", r18["png_giao_old"]], ["cả 3 là cùng một tập?", "CÓ" if r18["ca_ba_trung_nhau"] else "KHÔNG"]]
t = ax.table(cellText=rows, loc="center", cellLoc="left"); t.scale(1, 1.6); t.set_fontsize(10)
ax.set_title("R18 — 3 danh sách \"39 ảnh lạ\" có trùng nhau không", fontsize=10)
fig.text(0.01, -0.04, "Chỉ đọc data/raw/linevue (dữ liệu khách LineVue, không phát hành ra ngoài) · khao_sat_r21_r18.py", fontsize=7, color="#555")
fig.savefig(HERE / "figs/r21_r18_khao_sat.png", dpi=110, bbox_inches="tight")
print("ok figs/r21_r18_khao_sat.png")
