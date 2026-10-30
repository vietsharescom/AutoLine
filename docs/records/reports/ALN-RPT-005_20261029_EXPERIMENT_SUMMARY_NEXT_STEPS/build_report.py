"""ALN-RPT-005 — summary of experiments EXP-000 / EXP-010 (+ EXP-011 status) and next work. English (QĐ 21).
Numbers are read from the experiments' official results; figures from experiments/*/figs are embedded, one new LineVue figure is drawn here.
  python docs/records/reports/ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS/build_report.py
"""
import csv
import json
from pathlib import Path

import matplotlib
import numpy as np
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RPT = Path(__file__).resolve().parent
ROOT = RPT.parents[3]
E0 = ROOT / "experiments/ALN-EXP-000_20261029_EDA_0"
E10 = ROOT / "experiments/ALN-EXP-010_20261029_GROUP_EDA"
VERSION = "v0.1"
OUT = RPT / f"ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS_{VERSION}.docx"
(RPT / "figs").mkdir(exist_ok=True)

S10 = json.loads((E10 / "results/summary.json").read_text(encoding="utf-8"))
SPL = json.loads((E10 / "results/split_sensitivity.json").read_text(encoding="utf-8"))
S0 = json.loads((E0 / "results/summary.json").read_text(encoding="utf-8"))
SHARP = json.loads((E0 / "results/sharpness.json").read_text(encoding="utf-8"))["linevue_theo_video"]
OVL = json.loads((E0 / "results/overlap.json").read_text(encoding="utf-8"))
LVV = list(csv.DictReader((E10 / "results/linevue_cluster_gap.csv").open(encoding="utf-8")))


# ---------- new figure: LineVue per video ----------
def lv_figure():
    vids = [r for r in LVV if r["video"] != "old_defect_folder"]
    names = [r["video"].replace("new_inspection_", "ni_").replace("old_video_", "ov_") for r in vids]
    an = np.array([int(r["anomaly"]) for r in vids])
    gd = np.array([int(r["good"]) for r in vids])
    sh = [SHARP[r["video"]]["trung_vi"] for r in vids]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    a1.bar(names, an, color="#9a6a00", label="'anomaly' folder")
    a1.bar(names, gd, bottom=an, color="#2f6f5e", label="'good' folder")
    for i, r in enumerate(vids):
        a1.text(i, an[i] + gd[i] + 3, r["cum"], ha="center", fontsize=7)
    a1.set(title="LineVue — images per video by customer folder flag (number on top = anomaly clusters)", ylabel="images")
    a1.title.set_fontsize(10)
    a1.legend(fontsize=8)
    a2.bar(names, sh, color="#5b6fa8")
    a2.set_yscale("log")
    a2.set(title="LineVue — sharpness per video (median Laplacian variance, log scale)", ylabel="sharpness")
    a2.title.set_fontsize(10)
    a2.tick_params(axis="x", rotation=60, labelsize=8)
    fig.text(0.01, 0.01, "→ FID-000 / FID-002: report LineVue per video; videos differ ~16× in sharpness, like Hydro cable 2. "
             "No boxes yet → no defect-level evaluation possible", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(RPT / "figs/lv_per_video.png", dpi=120)
    plt.close(fig)
    return min(sh), max(sh)


sh_min, sh_max = lv_figure()

import sys  # noqa: E402
from collections import defaultdict  # noqa: E402

import cv2  # noqa: E402

sys.path.insert(0, str(E0))
from eda0 import LV_FR, LV_VID, clusters  # noqa: E402

LV_ROOT = ROOT / "data/raw/linevue"
LV = defaultdict(list)
for p_ in LV_ROOT.rglob("*.jpg"):
    LV[LV_VID.search(p_.name).group(1)].append((int(LV_FR.search(p_.name).group(1)), p_.parent.name, p_))
for v_ in LV:
    LV[v_].sort()


def short(v):
    return v.replace("new_inspection_", "ni_").replace("old_video_", "ov_")


def lv_timeline():
    vids = [v for v in sorted(LV) if v.startswith("new_inspection")]
    fig, ax = plt.subplots(figsize=(10, 5))
    for i, v in enumerate(vids):
        an = [f for f, c, _ in LV[v] if c == "anomaly"]
        gd = [f for f, c, _ in LV[v] if c == "good"]
        cl = defaultdict(list)
        for f, k in zip(an, clusters(an, 30)):
            cl[k].append(f)
        for fs in cl.values():
            ax.plot([fs[0], fs[-1] + 1], [i, i], color="#9a6a00", lw=7, solid_capstyle="butt", alpha=0.6)
        ax.scatter(gd, [i] * len(gd), s=6, color="#2f6f5e", marker="|")
        ax.scatter(an, [i] * len(an), s=4, color="#9a6a00", marker="|")
    ax.set_yticks(range(len(vids)), [short(v) for v in vids], fontsize=8)
    ax.set(title="LineVue — where along each video are the images? (orange bars = anomaly clusters, green ticks = 'good' images)",
           xlabel="frame number in the video")
    ax.title.set_fontsize(10)
    fig.text(0.01, 0.01, "→ FID-002 / EXP-011: images are short bursts far apart; long stretches of cable were never extracted; "
             "some videos have no 'good' image at all", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(RPT / "figs/lv_timeline.png", dpi=120)
    plt.close(fig)


def thumb(path, w=380):
    im = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_COLOR)
    return cv2.cvtColor(cv2.resize(im, (w, int(im.shape[0] * w / im.shape[1]))), cv2.COLOR_BGR2RGB)


def lv_samples(videos=("new_inspection_04", "new_inspection_09", "new_inspection_19", "new_inspection_29")):
    fig, axes = plt.subplots(len(videos), 2, figsize=(9, 2.5 * len(videos)))
    for row, v in zip(axes, videos):
        for ax, flag in zip(row, ("anomaly", "good")):
            items = [(f, p) for f, c, p in LV[v] if c == flag]
            f, p = items[len(items) // 2]
            ax.imshow(thumb(p))
            ax.set_title(f"{short(v)} · frame {f} · '{flag}' folder", fontsize=8)
            ax.axis("off")
    fig.suptitle("LineVue — sample images per video (customer folder flag, not ground truth; no expert boxes yet)", fontsize=10)
    fig.text(0.01, 0.005, "→ Different cable sizes, backgrounds and sharpness per video; a 'good' image is not confirmed clean "
             "(old project: 103 / 114 'good' images had defects)", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    fig.savefig(RPT / "figs/lv_samples.png", dpi=100)
    plt.close(fig)


def lv_cluster_sequence(video="new_inspection_09", n=6):
    an = [(f, p) for f, c, p in LV[video] if c == "anomaly"]
    ids = clusters([f for f, _ in an], 30)
    by = defaultdict(list)
    for (f, p), k in zip(an, ids):
        by[k].append((f, p))
    seq = max(by.values(), key=len)[:n]
    fig, axes = plt.subplots(2, 3, figsize=(10, 4.2))
    for ax, (f, p) in zip(axes.ravel(), seq):
        ax.imshow(thumb(p, 420))
        ax.set_title(f"{short(video)} · frame {f}", fontsize=8)
        ax.axis("off")
    fig.suptitle(f"LineVue — consecutive images of one anomaly cluster ({short(video)}): near-duplicates", fontsize=10)
    fig.text(0.01, 0.005, "→ EXP-011: measure the shift along the cable before dropping duplicates (70.7 % of adjacent pairs have dHash ≤ 6)",
             fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.03, 1, 0.95))
    fig.savefig(RPT / "figs/lv_cluster_sequence.png", dpi=100)
    plt.close(fig)


lv_timeline()
lv_samples()
lv_cluster_sequence()
LEAK = json.loads((E10 / "results/leak_check.json").read_text(encoding="utf-8"))
NEAR6 = round((0.75 - OVL["dhash_T4"]["lech_so_lvl_75"]) * 100, 1)

# ---------- docx helpers ----------
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2)
sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles["Normal"]
st.font.name, st.font.size = "Calibri", Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
for lvl, size in ((1, 14), (2, 12)):
    h = doc.styles[f"Heading {lvl}"]
    h.font.name, h.font.size, h.font.color.rgb = "Calibri", Pt(size), RGBColor(0x2F, 0x6F, 0x5E)
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def shade(cell, hexcolor):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    cell._tc.get_or_add_tcPr().append(shd)


def table(header, rows, widths=None, size=9):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(str(h))
        r.bold, r.font.size, r.font.color.rgb = True, Pt(size), RGBColor(0xFF, 0xFF, 0xFF)
        shade(c, "2F6F5E")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            cells[i].paragraphs[0].add_run(str(v)).font.size = Pt(size)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()


def para(text, bold=False, italic=False):
    r = doc.add_paragraph().add_run(text)
    r.bold, r.italic = bold, italic


def bullet(text):
    doc.add_paragraph(text, style="List Bullet")


n_fig = [0]


def figure(path, caption, width=16.5):
    n_fig[0] += 1
    doc.add_picture(str(path), width=Cm(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"Figure {n_fig[0]}. {caption}")
    r.italic, r.font.size = True, Pt(9)


# ---------- content ----------
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("ALN-RPT-005 — Experiment Summary and Next Steps")
r.bold, r.font.size, r.font.color.rgb = True, Pt(18), RGBColor(0x2F, 0x6F, 0x5E)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("AutoLine — automatic defect labelling for high-voltage cable inspection").italic = True
table(["Field", "Value"], [
    ["Document", f"ALN-RPT-005 {VERSION} (record: docs/records/reports/ALN-RPT-005_20261029_EXPERIMENT_SUMMARY_NEXT_STEPS/README.md)"],
    ["Owner / Author", "Andy Phan / Claude AutoLine — Maple Leaf Group"],
    ["Status", "DRAFT — for Andy's review"],
    ["Covers", "ALN-EXP-000 v1.0 (PASS) · ALN-EXP-010 v1.2 (PASS) · ALN-EXP-011 (approved, not yet run) · advice ALN-CONS-002…005"],
    ["Traceability", "SRS-DATA-005, SRS-DATA-012, SRS-DATA-014, SRS-CS-002, SRS-CS-010"],
    ["Evidence level", "Numbers are V0 (counted on data/raw, official runs) unless marked V3"],
], widths=[3.5, 13.5])

doc.add_heading("1. Purpose", 1)
para("Summarise what the experiments so far have established about the two datasets that AutoLine is built on — the public "
     "Hydro-Québec CableInspect-AD set (expert labels) and the LineVue customer images (no labels yet) — explain why LineVue has not been "
     "evaluated at defect level, and propose the next work in order, with dependencies and who must act.")

doc.add_heading("2. Experiments covered", 1)
table(["Code", "Question", "Status", "Result"], [
    ["ALN-EXP-000 EDA-0", "Independent unit, duplicates, formats, strand size of Hydro + LineVue", "DONE v1.0",
     "PASS — 12 / 12 counts reconciled; LineVue 107 anomaly clusters @ 30 frames; Hydro 193 defect groups; strand / band size INCONCLUSIVE for LineVue"],
    ["ALN-EXP-010 group-level EDA", "Hydro at defect-group level (S1–S8) + LineVue cluster / good-gap structure", "DONE v1.2",
     "PASS — 114 shared-frame clusters; 5-fold by cluster; cable 2 differs; passes differ; F2 thinning keeps 100 % (group, class)"],
    ["ALN-EXP-011 LineVue duplicate content", "Can frame-to-frame displacement along the cable be measured on LineVue to drop duplicate frames?",
     "APPROVED, not run", "— (needs Andy to check 30 image pairs, criterion T5)"],
], widths=[3.2, 5.3, 2.3, 6.2], size=8)

doc.add_heading("3. Hydro (CableInspect-AD) — what we now know", 1)
s5 = list(csv.DictReader((E10 / "results/s5_nhom_theo_lop.csv").open(encoding="utf-8")))
para(f"The dataset has {S10['T1']['hydro_khung']['thuc_te']:,} frames and {S10['T1']['hydro_box']['thuc_te']:,} boxes, but only "
     f"{S10['T1']['hydro_nhom']['thuc_te']} independent defect groups (one physical damage site each) and {S10['T1']['hydro_cap_nhom_lop']['thuc_te']} "
     "group–class pairs. Statistics, splits and confidence intervals must count groups, not frames.")
figure(E10 / "figs/s5_nhom_theo_lop_cap.png", "Independent defect groups per class, by cable (EXP-010 S5).")
table(["Class", "Groups", "Cable 1 / 2 / 3", "Status"],
      [[r["lop"], r["nhom"], f"{r['nhom_cap1']} / {r['nhom_cap2']} / {r['nhom_cap3']}", "not conclusive per class (< 30)" if r["canh_bao"] else "enough"]
       for r in s5], widths=[4, 2, 4, 7])
figure(E10 / "figs/vi_du_C2_040_00_3_luot.png", "One defect seen in three passes: the cable rotates, so the defect looks different in each pass (EXP-010).")
w, x = S10["S4"]["trong_luot"], S10["S4"]["giua_luot"]
bullet(f"Within one pass, consecutive frames are near-duplicates (aligned SSIM {w['ssim_can_chinh']['trung_vi']:.2f}); across passes the same "
       f"defect looks different (aligned SSIM {x['ssim_can_chinh']['trung_vi']:.2f}) and moves around the cable (position shift "
       f"{x['lech_vi_tri_dai']['trung_vi']:.2f} vs {w['lech_vi_tri_dai']['trung_vi']:.2f}).")
bullet(f"{S10['S6']['ro_va_rat_nho_hoac_khong']} of {S10['S6']['tong_cap_nhom_lop']} (group, class) pairs are clear in one pass but very small or absent in another.")
dk = S10["S7_plus"]["dieu_kien_anh"]["cap"]
bullet(f"Cable dependence: sharpness inside the cable band is {dk['1']['net_tv']:.0f} (cable 1), {dk['2']['net_tv']:.0f} (cable 2), "
       f"{dk['3']['net_tv']:.0f} (cable 3) — cable 2 is ~10–20× less sharp. Passes barely differ.")
th = S10["S8"]
figure(E10 / "figs/s8_f0_f1_f2.png", "Frame thinning options (EXP-010 S8, comparison only).")
bullet(f"F2 (2 frames per pass) keeps {th['F2']['khung_giu']} of {th['F0']['khung_giu']} frames ({th['F2']['giam_khung'] * 100:.0f} % fewer) with 100 % "
       f"group, (group, class) and (group, video) coverage; F1 loses 2 pairs.")
hold = SPL["holdout"]
para("Group split vs cluster split (GPT, ALN-CONS-005): the defect GROUP is never cut — all its frames, passes and sides go to one side. "
     "The CLUSTER (groups sharing a frame) is the unit used to assign groups. The ±15-frame train drop is an extra guard, not the split unit. "
     f"Leakage proof on the official assignment: {sum(r[-1] == 'PASS' for r in LEAK['schemes'])} / {len(LEAK['schemes'])} schemes PASS — "
     f"0 groups and 0 frames on both sides; {LEAK['groups_seen_in_several_videos']} groups seen in several videos always stay together. "
     "193 groups, 114 clusters, 3 cables and 18 videos are different units, none of them a count of statistically independent samples.",
     italic=True)
bullet(f"F0 scope: S8 works on the {LEAK['F0_scope']['frames_with_boxes_F0']:,} frames with boxes; the other {LEAK['F0_scope']['clean_frames_not_in_S8']:,} "
       "Hydro frames are clean and need their own negative-sample strategy in EXP-001. F2 keeps only 38.5 % of boxes, so it is the main "
       "candidate, not the final choice.")
bullet(f"Split: {S10['S7_vung_dem'][0]['so_cum']} clusters of groups that share frames must stay together. A 20 % holdout leaves "
       f"{len(hold['lop_R2_khong_ket_luan'])} of 7 classes with fewer than 10 evaluation groups → rule R3 → 5-fold cross-validation by cluster. "
       "No single cable can serve as a test set (rule R4). Leak check: 0 shared frames in every scheme.")

doc.add_heading("4. LineVue — what was evaluated, and why not at defect level", 1)
para("LineVue has not been evaluated at defect level because there is nothing to score against yet:", bold=True)
bullet("The 2,241 images have no boxes in AutoLine: the old LVL v1.5 labels were deliberately not imported (decision QĐ 10) because "
       "they did not follow the Hydro expert standard.")
bullet("The 'anomaly' / 'good' folders are customer flags, not ground truth (SRS-DATA-014); in the old project 103 of 114 'good' images "
       "turned out to contain defects.")
bullet("Any precision / recall on LineVue therefore needs a new, independent LineVue test set drawn by a person to the Hydro standard (FID-002).")
para("What has been measured on LineVue (structure only):", bold=True)
lvd = S10["linevue"]
table(["Measure", "Result", "Source"], [
    ["Images / videos", "2,241 images · 17 videos + 1 folder · 'anomaly' 1,250 · 'good' 991", "EXP-000 T1"],
    ["Anomaly clusters (≤ 30 frames apart)", f"107 · median {lvd['anh_moi_cum']['trung_vi']} images spanning {lvd['khung_moi_cum']['trung_vi']} frames", "EXP-000 T2 · EXP-010 L1"],
    ["Gap between consecutive clusters", f"median {lvd['khoang_giua_cum']['trung_vi']:.0f} frames; only {lvd['khoang_giua_cum_co_anh_good']['co']} / "
     f"{lvd['khoang_giua_cum_co_anh_good']['tong']} gaps contain a good image → clusters are not proven to be separate defects", "EXP-010 L3"],
    ["Near-duplicate consecutive images", f"{NEAR6} % of {OVL['dhash_T4']['cap_lien_ke']:,} adjacent pairs at dHash ≤ 6", "EXP-000 T4"],
    ["Sharpness per video", f"median {sh_min:,.0f} – {sh_max:,.0f} (~{sh_max / sh_min:.0f}× range) — videos differ like Hydro cable 2", "EXP-000 T7"],
    ["Cable band / strand size", "INCONCLUSIVE — brightness cannot separate cable, grass and metal bracket", "EXP-000 T5"],
    ["Frame overlap", f"phase correlation locks on the static bracket (good pairs {OVL['tom_tat']['linevue_good']['gap_khung']['trung_vi']:.0f} frames apart "
     f"still 'match' with {OVL['tom_tat']['linevue_good']['dx_tuyet_doi']['trung_vi']:.0f} px shift) → EXP-011 masks static parts", "EXP-000 T6"],
], widths=[4.2, 9.3, 3.5], size=8)
figure(RPT / "figs/lv_samples.png", "LineVue sample images: one 'anomaly' and one 'good' image from four videos.", 15)
figure(RPT / "figs/lv_timeline.png", "LineVue: position of every image along its video (anomaly clusters and good images).")
figure(RPT / "figs/lv_cluster_sequence.png", "LineVue: six consecutive images of one anomaly cluster.")
figure(RPT / "figs/lv_per_video.png", "LineVue per video: folder flags with cluster counts (top) and sharpness (bottom).")
figure(E10 / "figs/lv_cum_va_khoang.png", "LineVue cluster size and gap between clusters (EXP-010 L1 / L3).")
para("Three label states must be kept apart in FID-002 (GPT, ALN-CONS-005): confirmed clean (checked by a person, no defect), "
     "customer 'good' flag (folder only, not ground truth), and unlabelled / unknown. The 'good' folder must never be used as negative "
     "ground truth.", bold=True)
doc.add_heading("4b. LineVue experiments proposed (to evaluate LineVue step by step)", 2)
table(["Code", "Question", "Output", "Needs"], [
    ["EXP-011 (approved)", "Can displacement along the cable be measured to find duplicate-content frames?", "Duplicate-frame marks, % reduction per video",
     "CPU · Andy checks 30 pairs"],
    ["EXP-001 (LineVue part)", "How many frames can be dropped while keeping 100 % of anomaly clips?", "Kept-frame list for drawing", "EXP-011, FID-003"],
    ["FID-002 test set", "Which held-out videos; how many images for a useful CI; draw every kept frame with a cross-frame defect id",
     "LineVue gold (positive) + label states", "Andy drawing hours"],
    ["Confirmed-clean subset (new)", "How often does a model fire on cable that a person has confirmed clean?", "False-positive rate on clean cable",
     "Andy confirms a sample of 'good' images"],
    ["Per-video dependence", "Does quality drop on blurry videos (ni_19 / 20 / 22)?", "Scores per video", "FID-002 + a model"],
    ["EXP-004 thin slice", "First precision / recall on LineVue: baseline A, zero-shot, Hydro-only model", "P / R / F1 @ IoU 0.5 per class, per video",
     "FID-002 first 30–50 images"],
], widths=[3.2, 6, 4.3, 3.5], size=8)
para("Path to a real LineVue evaluation: EXP-011 (measure displacement, mark duplicate frames) → FID-003 (cable band + normalisation) → "
     "EXP-001 (thin frames, F2 as default comparator) → FID-002 (choose held-out videos, Andy draws every kept frame with a defect id that "
     "follows the defect across frames, like anomaly_id) → first precision / recall on LineVue.", italic=True)

doc.add_heading("5. External advice received", 1)
table(["Record", "Source", "Main point taken"], [
    ["ALN-CONS-002", "PILOT", "Split by group; add Coverage Recall beside defect recall; LineVue split by video"],
    ["ALN-CONS-003", "GPT", "Keep Hydro / LineVue separate until evidence; add a Hydro-only model arm; per-video reporting; refuse runs on a dirty git tree"],
    ["ALN-CONS-004", "PILOT · Grok · GPT", "Group-level survey S1–S8 → became EXP-010; missing piece added by Claude: groups sharing frames"],
    ["ALN-CONS-005", "PILOT · GPT", "Cable dependence → report overall + per cable; F2 = main candidate, not final (box coverage 38.5 %); "
                                    "group split ≠ cluster split, two leakage tests; explain F0 scope; LineVue: confirmed clean ≠ good flag"],
], widths=[3, 3, 11])

doc.add_heading("6. Proposed next work (in order)", 1)
table(["#", "Work", "Why / input", "Who", "Cost", "Needs first"], [
    ["1", "Commit the current work (QĐ 20 / 21, CONS-002…005, EXP-010, EXP-011 plan, reports)", "EXP-010 ran on uncommitted code", "Andy confirms", "—", "—"],
    ["2", "N7: run_exp refuses an uncommitted tree (with --allow-dirty + reason)", "Traceability (GPT, CONS-003)", "Claude", "small", "#1"],
    ["3", "Run EXP-011 (LineVue displacement / duplicate frames)", "Pipeline step for new customers", "Claude + Andy checks 30 pairs", "CPU, ~10 min Andy", "#1"],
    ["4", "FID-000 v0.2 measurement: score per group / (group, class); Coverage Recall; overall + per cable + per video; answer 6 open questions", "EXP-010, CONS-002…005", "Claude writes, Andy approves", "doc", "—"],
    ["5", "FID-001 Hydro split: groups never cut, assigned by 114 clusters, 5-fold by cluster, ±15-frame train drop, two leakage tests "
          "(group_id, shared frame), per-cable report, immutable manifest", "EXP-010 S7, §4.7b, GPT P0", "Claude, Andy approves", "code + test", "#4"],
    ["6", "FID-003 normalisation + LineVue cable band (mask static parts)", "EXP-000 T5 / T6, EXP-011", "Claude", "code", "#3"],
    ["7", "EXP-001 frame thinning: F0 / F1 / F2 (F2 main candidate) + box-size / class / edge / small-box coverage + clean-frame strategy",
     "EXP-010 S8, GPT P1", "Claude, Andy approves plan", "CPU", "#5, #6"],
    ["8", "FID-002 LineVue test set: held-out videos, Andy draws every kept frame with a cross-frame defect id; label states confirmed clean / "
          "good flag / unknown; confirmed-clean subset", "Only way to evaluate LineVue", "Andy draws", "Andy hours", "#7 (prepare in parallel)"],
    ["9", "EXP-004 thin slice: baseline A + zero-shot + Hydro-only model on the first 30–50 LineVue test images", "First LineVue precision / recall", "Claude", "GPU", "#8"],
], widths=[0.7, 5.2, 3.6, 2.6, 2.2, 2.7], size=8)

doc.add_heading("7. Decisions needed from Andy", 1)
bullet("Confirm commit of the current work (#1).")
bullet("Confirm the reading of QĐ 21 (reports and figures in English; internal records and chat in Vietnamese) and whether to write 'QĐ n' or 'Decision n' in English reports.")
bullet("Approve the order in §6, especially running EXP-011 now and FID-000 v0.2 before FID-001.")
bullet("Hydro-only model arm for EXP-004: import an LVL Hydro checkpoint (needs approval) or train a short one after FID-005 / 006.")

doc.add_heading("8. Risks", 1)
bullet("Four Hydro classes have fewer than 30 groups: per-class conclusions stay 'not conclusive' until more real defects are added.")
bullet("Cable / video acquisition differences (cable 2, LineVue videos ~16× sharpness range) can make an overall score hide a weak condition.")
bullet("LineVue cannot be scored until FID-002 is drawn; the drawing effort depends on how much EXP-001 can thin.")
bullet("Uncommitted runs weaken traceability until N7 is in place.")

doc.save(OUT)
print(OUT, "figs:", n_fig[0])
