"""ALN-EXP-010 v1.1 — redraw ALL figures in English (QĐ 21) from the official results; NO statistics are re-run.
Reads results/*.csv / *.json of the official run; LineVue L1–L3 and the C2:040_00 example read data/raw (read-only).
Also adds the LineVue figure planned in README §3 but missed by the official run, an S6 figure and a 3-pass example.
  python experiments/ALN-EXP-010_20261029_GROUP_EDA/ve_hinh_bo_sung.py
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
RES, FIG = EXP / "results", EXP / "figs"
sys.path.insert(0, str(ROOT / "experiments" / "ALN-EXP-000_20261029_EDA_0"))
from eda0 import LV_FR, LV_VID, clusters  # noqa: E402

GREEN, AMBER, BLUE, RED, GREY = "#2f6f5e", "#9a6a00", "#5b6fa8", "#c0504d", "#c8c8c8"


def rows(name):
    return list(csv.DictReader((RES / name).open(encoding="utf-8")))


def save(fig, name, note):
    fig.text(0.01, 0.01, note, fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIG / name, dpi=120)
    plt.close(fig)


def bar_int(vals, title, xl, yl, note, name):
    cnt = Counter(vals)
    xs = list(range(min(cnt), max(cnt) + 1))
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.bar(xs, [cnt.get(x, 0) for x in xs], width=0.85, color=GREEN)
    ax.set(title=title, xlabel=xl, ylabel=yl)
    save(fig, name, note)


def main():
    gs = rows("group_summary.csv")
    bar_int([int(r["so_lop"]) for r in gs], "S1 — How many classes does one defect group carry?", "classes per group", "groups",
            "→ FID-000: per-class scores count (group, class) pairs; multi-class groups make classes non-independent", "s1_lop_moi_nhom.png")
    bar_int([int(r["box"]) for r in gs], "S2 — How many boxes does one defect group need?", "boxes per group (one bar per value)", "groups",
            "→ FID-000: box-level scoring is dominated by a few long groups → score per group", "s2_box_moi_nhom.png")
    fpp = rows("frames_per_pass.csv")
    vids = [k for k in fpp[0] if k.startswith("C")]
    bar_int([int(r[v]) for r in fpp for v in vids if int(r[v]) > 0], "S3 — Within ONE video (side × pass), how many frames show a group?",
            "frames per (group, video)", "(group, video) pairs", "→ EXP-001: how many frames to keep per pass", "s3_khung_moi_luot.png")

    sp = rows("similarity_pairs.csv")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.hist([[int(r["hamming"]) for r in sp if r["loai"] == "trong_luot"], [int(r["hamming"]) for r in sp if r["loai"] == "giua_luot"]],
            bins=range(0, 66, 2), color=[GREEN, AMBER], label=["within pass (consecutive frames)", "across passes (same group, class)"])
    ax.set(title="S4 — Around the defect: are frames within a pass more alike than across passes?",
           xlabel="dHash Hamming distance, 64 bit (small = similar)", ylabel="pairs")
    ax.legend()
    save(fig, "s4_trong_vs_giua_luot.png", "→ EXP-001: thin frames within a pass; keep different passes (they show the defect differently)")

    s5 = rows("s5_nhom_theo_lop.csv")
    classes = [r["lop"] for r in s5]
    fig, ax = plt.subplots(figsize=(8, 3.8))
    bottom = np.zeros(len(s5))
    for n, col in zip((1, 2, 3), (GREEN, AMBER, BLUE)):
        vals = np.array([int(r[f"nhom_cap{n}"]) for r in s5])
        ax.bar(classes, vals, bottom=bottom, color=col, label=f"cable {n}")
        bottom += vals
    ax.axhline(30, color="red", ls="--", lw=1)
    ax.set(title="S5 — How many independent defect groups per class (by cable)?", ylabel="groups")
    ax.tick_params(axis="x", rotation=20, labelsize=8)
    ax.legend(fontsize=8)
    save(fig, "s5_nhom_theo_lop_cap.png", "→ QĐ 11 / FID-001: classes below the red line (30 groups) are not conclusive per class")

    pv = rows("pass_visibility.csv")
    lv_map = {"rõ": "clear", "một phần": "partial", "rất nhỏ": "very small", "không có": "absent"}
    cls6 = sorted({r["lop"] for r in pv})
    cnt = {c: Counter(lv_map[r["muc_thay"]] for r in pv if r["lop"] == c) for c in cls6}
    fig, ax = plt.subplots(figsize=(8, 3.8))
    bottom = np.zeros(len(cls6))
    for lv, col in zip(lv_map.values(), (GREEN, AMBER, RED, GREY)):
        vals = np.array([cnt[c].get(lv, 0) for c in cls6])
        ax.bar(cls6, vals, bottom=bottom, color=col, label=lv)
        bottom += vals
    ax.set(title="S6 — In each pass, is the defect seen clearly or only partly?", ylabel="(group, class, video)")
    ax.tick_params(axis="x", rotation=20, labelsize=8)
    ax.legend(fontsize=8)
    save(fig, "s6_muc_thay_theo_lop.png", "→ EXP-001: do not drop passes — some passes show a class only partly or not at all")

    sens = json.loads((RES / "split_sensitivity.json").read_text(encoding="utf-8"))["vung_dem"]
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.plot([s["vung_dem"] for s in sens], [s["so_cum"] for s in sens], "o-", color=GREEN)
    for s in sens:
        ax.annotate(f"largest {s['cum_lon_nhat']}", (s["vung_dem"], s["so_cum"]), fontsize=7, xytext=(3, 3), textcoords="offset points")
    ax.set(title="S7 — Merging groups by a frame buffer: how many independent clusters remain?",
           xlabel="buffer (frames, same video)", ylabel="clusters")
    save(fig, "s7_vung_dem.png", "→ FID-001: merge by shared frame only + drop train frames inside the ±15-frame buffer (Andy msg #118)")

    th = json.loads((RES / "thinning_compare.json").read_text(encoding="utf-8"))["phuong_an"]
    names = list(th)
    xs = np.arange(len(names))
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.bar(xs, [th[n]["khung_giu"] for n in names], 0.45, color=GREEN, label="frames kept")
    ax2 = ax.twinx()
    ax2.plot(xs, [th[n]["phu_box"] for n in names], "o-", color=AMBER, label="box coverage")
    ax2.plot(xs, [th[n]["phu_nhom_lop"] for n in names], "s--", color=BLUE, label="(group, class) coverage")
    ax2.set_ylim(0, 1.05)
    ax.set_xticks(xs, ["F0 all frames", "F1 1 frame / pass", "F2 2 frames / pass"])
    ax.set(title="S8 — Keeping fewer frames: how many boxes / classes are lost?", ylabel="frames kept")
    ax2.set_ylabel("coverage")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=8, loc="center right")
    save(fig, "s8_f0_f1_f2.png", "→ EXP-001: choose frames per pass with its own rule (defect coverage ≥ 99 % / 100 %, ≥ 50 % fewer frames); S8 only compares")

    # LineVue L1–L3 (planned in README §3, missed by the official run)
    lvv = defaultdict(list)
    for p in (ROOT / "data/raw/linevue").rglob("*.jpg"):
        lvv[LV_VID.search(p.name).group(1)].append((int(LV_FR.search(p.name).group(1)), p.parent.name))
    n_img, g_good, g_no = [], [], []
    for v, seq in lvv.items():
        if v == "old_defect_folder":
            continue
        seq.sort()
        an = [f for f, c in seq if c == "anomaly"]
        good = [f for f, c in seq if c == "good"]
        cl = defaultdict(list)
        for f, i in zip(an, clusters(an, 30)):
            cl[i].append(f)
        cls = [cl[i] for i in sorted(cl)]
        n_img += [len(c) for c in cls]
        for a, b in zip(cls, cls[1:]):
            (g_good if any(a[-1] < f < b[0] for f in good) else g_no).append(b[0] - a[-1])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    c1 = Counter(n_img)
    a1.bar(range(1, max(c1) + 1), [c1.get(x, 0) for x in range(1, max(c1) + 1)], width=0.85, color=AMBER)
    a1.set(title="L1 — How many images in one anomaly cluster?", xlabel="images per cluster", ylabel="clusters")
    bins = np.logspace(np.log10(30), np.log10(max(g_good + g_no) + 1), 25)
    a2.hist([g_good, g_no], bins=bins, stacked=True, color=[GREEN, GREY],
            label=[f"good images in between ({len(g_good)})", f"no good image in between ({len(g_no)})"])
    a2.set_xscale("log")
    a2.set(title="L3 — How far apart are two consecutive clusters?", xlabel="gap (frames, log scale)", ylabel="gaps")
    a2.legend(fontsize=8)
    save(fig, "lv_cum_va_khoang.png", "→ FID-002 / EXP-011: clusters are short but far apart; most gaps have no good image → few clean-cable samples between clusters")

    # Example: one defect group in 3 passes (public Hydro image)
    key = "C2:040_00"
    root = ROOT / "data/raw/cableinspect_ad"
    d = json.loads((root / "cable_2.json").read_text(encoding="utf-8"))
    im = {i["id"]: i["file_name"] for i in d["images"]}
    cat = {c["id"]: c["name"] for c in d["categories"]}
    per = defaultdict(list)
    for a in d["annotations"]:
        if a["attributes"]["anomaly_id"] == "040_00":
            per[im[a["image_id"]].split("/")[-1].split("_frame")[0]].append(a)
    fig, axes = plt.subplots(len(per), 2, figsize=(10, 2.6 * len(per)))
    for row, (vid, anns) in zip(axes, sorted(per.items())):
        a = min(anns, key=lambda a: abs(a["bbox"][0] + a["bbox"][2] / 2 - 960))
        img = cv2.cvtColor(cv2.imdecode(np.fromfile(str(root / im[a["image_id"]]), np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
        x, y, w, h = map(int, a["bbox"])
        full = img.copy()
        cv2.rectangle(full, (x, y), (x + w, y + h), (255, 0, 0), 6)
        cx, cy, s = x + w // 2, y + h // 2, max(w, h, 120) * 2
        x0, y0 = max(0, cx - s), max(0, cy - s // 2)
        crop = img[y0:cy + s // 2, x0:cx + s].copy()
        cv2.rectangle(crop, (x - x0, y - y0), (x - x0 + w, y - y0 + h), (255, 0, 0), 2)
        row[0].imshow(full)
        row[0].set_title(f"{im[a['image_id']].split('/')[-1]} — {cat[a['category_id']]}, box {w}×{h}", fontsize=9)
        row[1].imshow(crop)
        row[1].set_title("zoom around the expert box", fontsize=9)
        for ax in row:
            ax.axis("off")
    fig.suptitle(f"Same defect {key} in 3 passes: the cable rotates → defect face-on / at the edge / almost hidden", fontsize=11)
    save(fig, "vi_du_C2_040_00_3_luot.png", "→ S4 / S6: passes are not copies — FID-001 splits by group (all passes together); EXP-001 keeps every pass. "
         "Images: Hydro-Québec CableInspect-AD")
    print({"lv_clusters": len(n_img), "gaps_with_good": len(g_good), "gaps_without_good": len(g_no)})


if __name__ == "__main__":
    main()
