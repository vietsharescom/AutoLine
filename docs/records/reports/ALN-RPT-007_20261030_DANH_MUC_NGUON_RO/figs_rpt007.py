"""Hinh minh hoa cho ALN-RPT-007 §3d (Andy Tin #229: "nhin bang nay hoa mat neu khong co hinh minh hoa di kem").
Chi doc data/raw/cableinspect_ad (Hydro-Quebec CableInspect-AD, CC BY-NC-SA 4.0). Ghi vao figs/ canh tep nay.
Chay (tu goc repo): python docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/figs_rpt007.py
"""
import collections
import json
import pathlib
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "data/raw/cableinspect_ad"
OUT = pathlib.Path(__file__).resolve().parent / "figs"
OUT.mkdir(exist_ok=True)
NGUON = "Ảnh: Hydro-Québec CableInspect-AD (CC BY-NC-SA 4.0)"
NAME_RE = re.compile(r"(C\d+)_([AB])(\d+)_frame_(\d+)")


def load(c):
    d = json.load(open(RAW / f"cable_{c}.json", encoding="utf-8"))
    cat = {x["id"]: x["name"] for x in d["categories"]}
    img = {i["id"]: i["file_name"] for i in d["images"]}
    box = collections.defaultdict(list)  # file_name -> [(anomaly_id, lop, muc, bbox)]
    for a in d["annotations"]:
        at = a["attributes"]
        box[img[a["image_id"]]].append((at["anomaly_id"], cat[a["category_id"]], at["gradation"], a["bbox"]))
    return img, box


def fname(c, vid, frame):
    side_pass = vid.split("_")[1]
    return f"Cable_{c}/images/{side_pass[1:]}/{vid}_frame_{frame:06d}.png"


def show(ax, c, box, vid, frame, gid, title, crop=None):
    fn = fname(c, vid, frame)
    im = Image.open(RAW / fn).convert("RGB")
    ax.imshow(im)
    for g, lop, muc, (x, y, w, h) in box.get(fn, []):
        mine = g == gid
        ax.add_patch(mpatches.Rectangle((x, y), w, h, fill=False, lw=2.5 if mine else 1.2,
                                        ec="red" if mine else "yellow", ls="-" if mine else "--"))
        if mine:
            ax.text(x, max(0, y - 12), f"{g} {lop} / {muc}", color="red", fontsize=8,
                    bbox=dict(fc="white", alpha=0.7, lw=0))
    if crop:
        ax.set_xlim(crop[0], crop[2]); ax.set_ylim(crop[3], crop[1])
    ax.set_title(title, fontsize=9); ax.axis("off")


def save(fig, name, note):
    fig.text(0.01, -0.06, f"{note}  ·  {NGUON}" if note else NGUON, fontsize=7, color="#555")
    fig.savefig(OUT / name, dpi=110, bbox_inches="tight"); plt.close(fig)
    print("ok", name)


# R01 — khung lien nhau cua cung mot vet gan nhu giong het
img1, box1 = load(1)
fig, axs = plt.subplots(1, 3, figsize=(15, 3.6))
for ax, f in zip(axs, (18, 21, 24)):
    show(ax, 1, box1, "C01_A02", f, "001_00", f"C01_A02 khung {f} (cách 0,1 s)")
fig.suptitle("R01 — 3 khung liền nhau của cùng vết C1:001_00 (khung đỏ): gần như cùng một ảnh, chỉ dịch ngang", fontsize=11)
save(fig, "r01_khung_lien_nhau.png", "Khung vàng nét đứt = vết khác trong cùng ảnh")

# R03 — cung vet o ca 2 mat A / B
img2, box2 = load(2)
fr = collections.defaultdict(list)
for fn, L in box2.items():
    m = NAME_RE.search(fn)
    for g, *_ in L:
        if g == "047_00":
            fr[m.group(1) + "_" + m.group(2) + m.group(3)].append(int(m.group(4)))
va = sorted(v for v in fr if "_A" in v)[0]; vb = sorted(v for v in fr if "_B" in v)[0]
fa = sorted(fr[va])[len(fr[va]) // 2]; fb = sorted(fr[vb])[len(fr[vb]) // 2]
fig, axs = plt.subplots(1, 2, figsize=(14, 4))
show(axs[0], 2, box2, va, fa, "047_00", f"{va} khung {fa} — mặt A")
show(axs[1], 2, box2, vb, fb, "047_00", f"{vb} khung {fb} — mặt B")
fig.suptitle("R03 — cùng vết C2:047_00 thấy ở cả mặt A và mặt B (1 trong 5 vết như vậy) → khoá (cáp, mã vết) gộp 2 mặt", fontsize=11)
save(fig, "r03_hai_mat.png", "")

# R06 — so anh moi video: 2 video giu moi khung
cnt = collections.Counter()
for c in (1, 2, 3):
    for p in (RAW / f"Cable_{c}/images").rglob("*.png"):
        m = NAME_RE.search(p.name)
        if m:
            cnt[f"{m.group(1)}_{m.group(2)}{m.group(3)}"] += 1
vids = sorted(cnt)
fig, ax = plt.subplots(figsize=(13, 3.8))
cols = ["#d62728" if v in ("C01_A03", "C01_B03") else "#7f7f7f" for v in vids]
ax.bar(vids, [cnt[v] for v in vids], color=cols)
for i, v in enumerate(vids):
    ax.text(i, cnt[v] + 8, str(cnt[v]), ha="center", fontsize=8)
ax.set_ylabel("số ảnh"); ax.tick_params(axis="x", rotation=60, labelsize=8)
ax.set_title(f"R06 — số ảnh mỗi video (tổng {sum(cnt.values()):,}): đỏ = giữ MỌI khung (30 fps), xám = 1 / 3 khung (10 fps, như bài báo)", fontsize=10)
save(fig, "r06_anh_moi_video.png", "Đếm tệp trong data/raw")

# R09 — do net theo cap: so do cua EXP-010 (results/dieu_kien_anh.csv, 720 khung = 40 / video), khong do lai
import csv
rows = list(csv.DictReader(open(ROOT / "experiments/ALN-EXP-010_20261029_GROUP_EDA/results/dieu_kien_anh.csv", encoding="utf-8")))
by = {c: [r for r in rows if r["cap"] == str(c)] for c in (1, 2, 3)}
fig = plt.figure(figsize=(15, 6.2))
ax0 = fig.add_axes([0.05, 0.58, 0.9, 0.32])
vals = [[float(r["net_laplacian_dai_cap"]) for r in by[c]] for c in (1, 2, 3)]
ax0.boxplot(vals, orientation="horizontal", tick_labels=["cáp 1", "cáp 2", "cáp 3"], widths=0.6)
ax0.set_xscale("log"); ax0.set_xlabel("độ nét trong dải cáp (phương sai Laplacian, thang log) — càng lớn càng nét")
ax0.set_title("R09 — SỐ EXP-010, SAI ĐO Ở CÁP 2 (vùng đo rơi vào nền, CA-007): trung vị C1 " + " · ".join(
    f"C{c} {np.median(v):,.0f}".replace(",", ".") for c, v in zip((1, 2, 3), vals)).replace("C1 ", "", 1)
    + "  (240 khung / cáp)", fontsize=11)
for i, c in enumerate((1, 2, 3)):
    med = np.median([float(r["net_laplacian_dai_cap"]) for r in by[c]])
    r = min(by[c], key=lambda r: abs(float(r["net_laplacian_dai_cap"]) - med))  # khung gan trung vi nhat
    vid = "C0" + r["video"][1:]
    fn = fname(c, vid, int(r["khung"]))
    im = Image.open(RAW / fn).convert("L")
    w, h = im.size
    ax = fig.add_axes([0.05 + i * 0.31, 0.02, 0.28, 0.42])
    ax.imshow(im.crop((w // 2 - 300, h // 2 - 170, w // 2 + 300, h // 2 + 170)), cmap="gray"); ax.axis("off")
    ax.set_title(f"cáp {c} — {vid} khung {r['khung']} (độ nét {float(r['net_laplacian_dai_cap']):,.0f}, gần trung vị)".replace(",", "."), fontsize=9)
save(fig, "r09_do_net_theo_cap.png", "Ô cắt 600 × 340 px giữa ảnh, cùng tỉ lệ")

# R14 — dai xanh o day anh (MINH HOA, khong chung minh da che du bang dan)
fig, axs = plt.subplots(3, 1, figsize=(14, 6))
for ax, c, vid in zip(axs, (1, 2, 3), ("C01_A01", "C02_A01", "C03_A01")):
    files = sorted((RAW / f"Cable_{c}/images/01").glob(f"{vid}_frame_*.png"))
    im = Image.open(files[len(files) // 2]).convert("RGB")
    w, h = im.size
    ax.imshow(im.crop((0, int(h * 0.70), w, h))); ax.axis("off")
    ax.set_title(f"cáp {c} — 30 % dưới của {files[len(files) // 2].name}", fontsize=9)
fig.suptitle("R14 — dải xanh ở đáy ảnh che băng dán đánh dấu lỗi (bài báo tr. 16). CHƯA kiểm dải xanh che đủ ở MỌI ảnh → EXP-012", fontsize=11)
save(fig, "r14_dai_xanh.png", "Chỉ minh hoạ dải xanh trông thế nào — không phải bằng chứng đã che đủ")

# R36 — khoang ho: khung trong khoang theo doi nhung khong co box cua vet
fig, axs = plt.subplots(1, 3, figsize=(15, 3.6))
for ax, f, t in zip(axs, (53, 56, 59), ("có box", "KHÔNG có box (khoảng hở)", "có box")):
    show(ax, 2, box2, "C02_A01", f, "039_01", f"C02_A01 khung {f} — {t}")
fig.suptitle("R36 — vết C2:039_01: khung 56 nằm giữa 2 khung có box mà không có box (1 trong 6 / 494 cặp có khoảng hở).\n"
             "Ở 53 box sát mép trái, ở 59 box sát mép phải → khung 56 có thể vết ra khỏi tầm nhìn: \"không có box\" ≠ \"đã xác nhận sạch\"", fontsize=10)
save(fig, "r36_khoang_ho.png", "Khung đỏ = vết 039_01; vàng nét đứt = vết khác")
