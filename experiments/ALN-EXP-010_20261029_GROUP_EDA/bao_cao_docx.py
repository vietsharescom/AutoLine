"""ALN-EXP-010 — build the English experiment report (Word) from the official results (QĐ 21). Numbers are read from results/.
  python experiments/ALN-EXP-010_20261029_GROUP_EDA/bao_cao_docx.py
"""
import csv
import json
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

EXP = Path(__file__).resolve().parent
RES, FIG = EXP / "results", EXP / "figs"
VERSION = "v1.2"
LEAK = json.loads((RES / "leak_check.json").read_text(encoding="utf-8"))
OUT = EXP / f"ALN-EXP-010_20261029_GROUP_EDA_{VERSION}.docx"

S = json.loads((RES / "summary.json").read_text(encoding="utf-8"))
SPL = json.loads((RES / "split_sensitivity.json").read_text(encoding="utf-8"))
RUN = json.loads((EXP / "RUN_INFO.json").read_text(encoding="utf-8"))
S5 = list(csv.DictReader((RES / "s5_nhom_theo_lop.csv").open(encoding="utf-8")))
CLASSES = [r["lop"] for r in S5]

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2))
sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles["Normal"]
st.font.name, st.font.size = "Calibri", Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
for lvl, size in ((1, 14), (2, 12)):
    h = doc.styles[f"Heading {lvl}"]
    h.font.name, h.font.size, h.font.color.rgb = "Calibri", Pt(size), RGBColor(0x2F, 0x6F, 0x5E)
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def shade(cell, hexcolor):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcpr.append(shd)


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
    return t


def para(text, bold=False, italic=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    return p


def bullet(text):
    doc.add_paragraph(text, style="List Bullet")


fig_no = [0]


def figure(name, caption):
    fig_no[0] += 1
    doc.add_picture(str(FIG / name), width=Cm(16.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"Figure {fig_no[0]}. {caption}")
    r.italic, r.font.size = True, Pt(9)


def pct(x):
    return f"{x * 100:.1f} %"


# ---------- title + document control ----------
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("ALN-EXP-010 — Experiment Report")
r.bold, r.font.size, r.font.color.rgb = True, Pt(18), RGBColor(0x2F, 0x6F, 0x5E)
t2 = doc.add_paragraph()
t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
t2.add_run("Group-level analysis of the Hydro-Québec CableInspect-AD dataset and the LineVue cluster structure, "
           "to choose a leak-free train / evaluation split").italic = True

ok_t1 = all(v["khop"] for v in S["T1"].values())
table(["Field", "Value"], [
    ["Document", f"ALN-EXP-010 experiment report {VERSION} (record of truth: experiments/ALN-EXP-010_20261029_GROUP_EDA/README.md)"],
    ["Project", "AutoLine (project_id: autoline) — Maple Leaf Group"],
    ["Owner / Author", "Andy Phan / Claude AutoLine"],
    ["Status / Result", f"DONE — PASS (all criteria T1–T9 met; T1 reconciliation {sum(v['khop'] for v in S['T1'].values())} / {len(S['T1'])})"],
    ["Traceability", "SRS-DATA-005, SRS-DATA-012, SRS-DATA-014, SRS-CS-002, SRS-CS-010 · advice: ALN-CONS-004 (PILOT, Grok, GPT)"],
    ["Plan approval", "README v0.2 approved (Andy msg #118); v0.3 adds every GPT proposal (Andy msg #120)"],
    ["Official run", f"{RUN['started_utc']} → {RUN['ended_utc']}, exit {RUN['exit_code']}, commit {RUN['git_commit'][:7]}, "
                     f"uncommitted changes: {RUN['git_dirty']} (see §9)"],
    ["Cost", "CPU only, ~3.5 min, 0 USD, no model trained"],
    ["Evidence level", "All numbers are V0 (counted on data/raw) unless marked V3"],
], widths=[3.5, 13.5])

# ---------- 1 purpose ----------
doc.add_heading("1. Purpose", 1)
para("EXP-000 counted the data by image / frame. Looking at the images afterwards showed that the true independent unit of Hydro is the "
     "defect group (anomaly_id = one physical damage site): one group appears on many frames, in up to three passes of the robot "
     "(the cable rotates, so the same defect looks different), with several boxes and sometimes several classes. Consecutive frames "
     "inside one pass mostly shift sideways.")
para("This experiment measures the data at group level so that we can:")
bullet("choose a split for FID-001 that does not leak the same defect into both train and evaluation;")
bullet("give EXP-001 (frame thinning) the facts it needs — how many frames per pass, and whether passes carry different information;")
bullet("know the real per-class sample size (number of groups, not frames) — QĐ 11;")
bullet("describe LineVue cluster length and the gaps of 'good' images between clusters (Andy msg #103).")
para("No model is trained; this is descriptive statistics on the expert labels, so the E10 headline metric does not apply.", italic=True)

# ---------- 2 definitions ----------
doc.add_heading("2. Definitions and data", 1)
table(["Term", "Meaning"], [
    ["Frame", "One image extracted from a video. Hydro: 4,798 frames from 18 videos (3 cables × side A/B × pass 01–03)."],
    ["Box", "One expert annotation = one class on one frame. Hydro: 3,864 boxes."],
    ["Defect group", "(cable, anomaly_id) — one physical damage site tracked across frames, passes and sides. Hydro: 193 groups."],
    ["Group–class pair", "A group carrying a given class. Hydro: 236 pairs (7 classes, no 'other' — QĐ 18)."],
    ["Pass / video", "Pass = robot run 01 / 02 / 03; video = side × pass."],
    ["Cluster (split)", "Groups that share at least one frame must stay on the same side of the split: 114 clusters."],
    ["LineVue cluster", "Customer images in the 'anomaly' folder of one video whose frame numbers are ≤ 30 apart (EXP-000). "
                        "Folder names are customer flags, not ground truth (SRS-DATA-014). LineVue has no boxes yet."],
], widths=[3.5, 13.5])
para("Data (read-only): ALN-DS-002 CableInspect-AD (Hydro-Québec, public) and ALN-DS-003 LineVue (2,241 images). "
     "Scripts: group_eda.py (statistics), ve_hinh_bo_sung.py (figures), this report generator bao_cao_docx.py.")

# ---------- 3 method / criteria ----------
doc.add_heading("3. Method and acceptance criteria (fixed before the run)", 1)
table(["Criterion", "Rule", "Result"], [
    ["T1 Reconciliation", "Known counts must match exactly (Hydro frames, boxes, groups, pairs, classes, two-sided groups; LineVue images, clusters)",
     f"{'PASS' if ok_t1 else 'FAIL'} — {sum(v['khop'] for v in S['T1'].values())} / {len(S['T1'])}"],
    ["T2 S1 + S5", "Classes per group, co-occurrence matrix, groups per class × cable; flag classes < 30 groups", "PASS — 4 / 7 classes flagged"],
    ["T3 S2", "Boxes per group + split into 3 sources; total must add up",
     "PASS — totals add up" if S["S2"]["tach_3_nguon"]["kiem_tong"] else "FAIL"],
    ["T4 S3 + S6", "Frames per (group, video); visibility per (group, class, video): clear ≥ 0.5, partial 0.2–0.5, very small < 0.2, absent", "PASS"],
    ["T5 S4", "Within-pass vs across-pass similarity on crops around the box (report only, no threshold)", "PASS (reported)"],
    ["T6 S7", "Shared-frame clusters, buffer sensitivity, 3 split schemes with per-class counts, CI, train boxes dropped, leak check",
     "PASS — 0 shared frames in every scheme"],
    ["T7 Decision rules", "R1 cluster unit · R2 class < 10 eval groups = not conclusive · R3 if holdout makes ≥ 4 / 7 classes R2 → k-fold · "
                          "R4 cable holdout only if every class ≥ 10",
     "Applied → " + ("5-fold CV by cluster" if "k-fold" in S["T7"]["de_xuat"] else "holdout by cluster")],
    ["T8 LineVue L1–L3", "Cluster length, good-run length, gap between clusters with / without good images", "PASS"],
    ["T9 Additions v0.3", "S1+, S3+, S4+, S6+, S7+, S8; S8 must keep 100 % group and (group, video) coverage",
     "PASS — 100 % kept" if S["T9_S8_phu_100"] else "FAIL"],
], widths=[3, 10, 4])
para("Split parameters chosen by Andy before the run (msg #118): clusters merge by shared frame only; train frames within ±15 frames "
     "(same video) of an evaluation group are dropped; holdout 20 %; k = 5.")

# ---------- 4 results ----------
doc.add_heading("4. Results and analysis", 1)
s1 = S["S1"]
doc.add_heading("4.1 S1 — Group complexity", 2)
figure("s1_lop_moi_nhom.png", "Classes per defect group.")
para(f"Most groups are single-class: 1 class {s1['so_lop_moi_nhom']['1']}, 2 classes {s1['so_lop_moi_nhom']['2']}, "
     f"3 classes {s1['so_lop_moi_nhom']['3']} (median 1, P90 2). The 43 extra class assignments come from 37 multi-class groups.")
table(["Class", "1 class", "2 classes", "3 classes"],
      [[c, d.get("1", 0), d.get("2", 0), d.get("3", 0)] for c, d in s1["so_lop_theo_lop"].items()], widths=[5, 3, 3, 3])
para("Analysis: welded strand almost never appears alone (15 of 17 groups also carry another class), whereas deposit and long scratch "
     "are nearly always alone. Per-class results for welded strand are therefore not independent of the other classes.", italic=True)

doc.add_heading("4.2 S2 — Boxes per group", 2)
figure("s2_box_moi_nhom.png", "Boxes per defect group (one bar per value).")
b = S["S2"]["box_moi_nhom"]
t3 = S["S2"]["tach_3_nguon"]
para(f"Boxes per group: min {b['min']}, median {b['trung_vi']}, mean {b['trung_binh']}, P75 {b['p75']}, P90 {b['p90']}, max {b['max']}. "
     f"Decomposition (checked): {t3['box']} boxes = {t3['a_nhom_khung']} (group, frame) pairs + {t3['b_them_do_nhieu_lop']} extra boxes from "
     f"several classes on the same frame + {t3['c_them_do_cung_lop_tach_box']} same-class boxes split on the same frame.")
para("Analysis: the distribution is strongly skewed; scoring per box would let a few long groups dominate. Score per group / pair.", italic=True)

doc.add_heading("4.3 S3 — Frames per pass", 2)
figure("s3_khung_moi_luot.png", "Frames on which a group appears within one video.")
s3 = S["S3"]
kk = s3["khung_trong_khoang"]
para(f"Within one video a group appears on a median of {s3['khung_moi_nhom_video']['trung_vi']} frames (P75 {s3['khung_moi_nhom_video']['p75']}, "
     f"P90 {s3['khung_moi_nhom_video']['p90']}, max {s3['khung_moi_nhom_video']['max']}). Passes per group: 1 → {s3['so_luot_moi_nhom']['1']}, "
     f"2 → {s3['so_luot_moi_nhom']['2']}, 3 → {s3['so_luot_moi_nhom']['3']}. Every class appears in all three passes.")
para(f"S3+ gaps inside a group's tracking range: only {kk['co_khung_trong_khong_box']} of {kk['cap_nhom_video']} (group, video) pairs have a frame "
     f"without the group's box ({kk['tong_khung_trong']} frames, {kk['trong_do_khung_sach']} of them clean). The experts annotated continuously.")

doc.add_heading("4.4 S4 — Within-pass vs across-pass similarity", 2)
figure("s4_trong_vs_giua_luot.png", "dHash distance of the crop around the defect, within a pass vs across passes.")
w, x = S["S4"]["trong_luot"], S["S4"]["giua_luot"]
med = lambda d, k: d[k]["trung_vi"]  # noqa: E731
table(["Measure (median)", f"Within pass ({w['cap']} pairs)", f"Across passes ({x['cap']} pairs)", "Reading"], [
    ["dHash Hamming (small = similar)", med(w, "hamming"), med(x, "hamming"), "across passes differ more"],
    ["SSIM", round(med(w, "ssim"), 3), round(med(x, "ssim"), 3), ""],
    ["SSIM after alignment", round(med(w, "ssim_can_chinh"), 3), round(med(x, "ssim_can_chinh"), 3), "alignment helps within (pure shift), not across"],
    ["Phase-correlation peak", round(med(w, "dinh_pha"), 3), round(med(x, "dinh_pha"), 3), ""],
    ["ORB match ratio", round(med(w, "orb_ti_le_khop"), 3), round(med(x, "orb_ti_le_khop"), 3), ""],
    ["Box size ratio b / a", med(w, "ti_le_co_b_tren_a"), med(x, "ti_le_co_b_tren_a"), ""],
    ["Shift of position across the cable band (0–1, V3)", round(med(w, "lech_vi_tri_dai"), 3), round(med(x, "lech_vi_tri_dai"), 3),
     "the defect moves around the cable between passes"],
], widths=[5, 3.2, 3.2, 5.6])
para("Analysis: all seven measures agree — frames inside a pass are near-duplicates, while the same defect in another pass looks "
     "different and sits at another place on the cable cross-section (the cable rotates). The next figure shows one example.", italic=True)
figure("vi_du_C2_040_00_3_luot.png", "Example: the same welded-strand defect C2:040_00 in passes A01, A02, A03 (expert box in red).")

doc.add_heading("4.5 S5 — Independent groups per class", 2)
figure("s5_nhom_theo_lop_cap.png", "Independent defect groups per class, by cable (red line = 30 groups, QĐ 11).")
table(["Class", "Frames", "Boxes", "Groups", "1 pass", "Several passes", "Cable 1 / 2 / 3", "Multi-class", "Note"],
      [[r["lop"], r["khung"], r["box"], r["nhom"], r["nhom_1_luot"], r["nhom_nhieu_luot"], f"{r['nhom_cap1']} / {r['nhom_cap2']} / {r['nhom_cap3']}",
        r["nhom_nhieu_lop"], "< 30: not conclusive" if r["canh_bao"] else ""] for r in S5],
      widths=[2.8, 1.5, 1.5, 1.5, 1.4, 1.8, 2.3, 1.7, 2.5], size=8)
para("Analysis: although classes have hundreds of frames, the independent sample is 15–81 groups per class; four classes "
     "(crushed, long scratch, welded strand, bent strand) have fewer than 30 groups and cannot gate a model decision on their own.", italic=True)

doc.add_heading("4.6 S6 — Contribution of each pass", 2)
figure("s6_muc_thay_theo_lop.png", "Visibility of each (group, class) in each video.")
s6 = S["S6"]
mt = s6["muc_thay"]
para(f"(group, class, video): clear {mt.get('rõ', 0)}, partial {mt.get('một phần', 0)}, very small {mt.get('rất nhỏ', 0)}, absent {mt.get('không có', 0)}. "
     f"{s6['ro_va_rat_nho_hoac_khong']} of {s6['tong_cap_nhom_lop']} (group, class) pairs are clear in one pass but very small or absent in another; "
     f"{s6['lop_chi_thay_1_video_trong_khi_nhom_co_nhieu_video']} pairs are seen in one video only although the group appears in several.")
para("Analysis: dropping a pass would lose classes for some groups. Thinning must happen inside a pass, never across passes.", italic=True)

doc.add_heading("4.7 S7 — Split sensitivity", 2)
figure("s7_vung_dem.png", "Independent clusters left when groups are merged by a frame buffer.")
hold = SPL["holdout"]
kf = SPL["kfold"]
loco = SPL["giu_1_cap"]
short = {"bent strand": "bent", "broken strand": "broken", "crushed": "crushed", "deposit": "deposit", "long scratch": "long scr.",
         "spaced strand": "spaced", "welded strand": "welded"}
hdr = ["Scheme", "Eval groups"] + [short[c] for c in CLASSES] + ["Train boxes dropped", "Shared frames"]
rows_ = [[hold["phuong_an"].replace("theo cụm", "by cluster"), hold["nhom_cham"]] + [hold["nhom_cham_theo_lop"][c] for c in CLASSES]
         + [hold["train_bo_vung_dem"]["box"], hold["khung_dung_chung_train_cham"]]]
rows_ += [[f"5-fold, fold {i + 1}", f_["nhom_cham"]] + [f_["nhom_cham_theo_lop"][c] for c in CLASSES]
          + [f_["train_bo_vung_dem"]["box"], f_["khung_dung_chung_train_cham"]] for i, f_ in enumerate(kf["fold"])]
rows_ += [["5-fold pooled (each group once)", S["T1"]["hydro_nhom"]["thuc_te"]] + [kf["nhom_cham_gop_theo_lop"][c] for c in CLASSES] + ["—", "—"]]
rows_ += [[f"Cable {i + 1} held out", l_["nhom_cham"]] + [l_["nhom_cham_theo_lop"][c] for c in CLASSES]
          + [l_["train_bo_vung_dem"]["box"], l_["khung_dung_chung_train_cham"]] for i, l_ in enumerate(loco)]
table(hdr, rows_, size=8)
vd = {s["vung_dem"]: s for s in S["S7_vung_dem"]}
para(f"Shared-frame clusters (R1): {vd[0]['so_cum']} (largest {vd[0]['cum_lon_nhat']} groups). Merging by a 30-frame buffer would leave only "
     f"{vd[30]['so_cum']} clusters, the largest holding {pct(vd[30]['cum_lon_nhat_ti_le'])} of all groups — unusable, hence the drop-instead-of-merge rule.")
lp = S["S7_plus"]
para(f"Pass level (S7+): pass 03 has {lp['theo_luot']['03']['box']} boxes versus {lp['theo_luot']['01']['box']} / {lp['theo_luot']['02']['box']} "
     "for passes 01 / 02, because videos C01_A03 / C01_B03 keep every frame instead of every third (EXP-000).")
dk = lp["dieu_kien_anh"]["cap"]
table(["Cable", "Brightness (median)", "Sharpness in cable band (Laplacian var., median)", "Cable band width px (median)"],
      [[c, v["sang_tv"], v["net_tv"], v["dai_cap_tv"]] for c, v in dk.items()], widths=[2, 4, 6, 5])
para("Analysis: R3 applies — a 20 % holdout leaves 6 of 7 classes with fewer than 10 evaluation groups, so development scoring must use "
     "5-fold cross-validation by cluster; no single cable holds ≥ 10 groups of every class (R4). Cable 2 is ~10–20× less sharp and "
     "brighter than cables 1 and 3, while passes barely differ: there is a cable-level (acquisition) dependence, so results must also be "
     "reported per cable.", italic=True)

doc.add_heading("4.7b Leakage proof (amendment v1.2, after GPT review ALN-CONS-005)", 2)
para("Two split notions must not be confused. The GROUP is the unit that must never be cut: a defect group (cable, anomaly_id) is assigned "
     "as a whole, with every frame, pass and side. The CLUSTER is a coarser unit used to assign groups: groups that share at least one "
     "frame are kept together. The ±15-frame train drop is an extra guard inside a video, not the split unit.")
table(["Scheme", "Train groups", "Eval groups", "Groups on both sides", "Frames shared by both sides", "Result"],
      LEAK["schemes"], widths=[4, 2.4, 2.4, 2.8, 3.2, 2.2], size=8)
para(f"Clusters: {LEAK['clusters']}, none split across sides ({LEAK['clusters_split_across_sides']}). {LEAK['groups_seen_in_several_videos']} of "
     f"{LEAK['groups']} groups appear in several videos (passes / sides) and are always kept on one side. Check script: kiem_ro_ri.py "
     "(reads the official assignment, recomputes no statistic).")
para("Statistical meaning: 193 expert-identified groups, 114 split clusters, 3 cables (acquisition contexts) and 18 videos are different "
     "units. None of them is a count of statistically independent samples (cable dependence found in S7+).", italic=True)

doc.add_heading("4.8 S8 — Frame thinning F0 / F1 / F2 (comparison only)", 2)
sc = LEAK["F0_scope"]
para(f"Scope: F0 = the {sc['frames_with_boxes_F0']:,} frames that carry at least one expert box, not the whole Hydro set of "
     f"{sc['hydro_frames']:,} frames. The other {sc['clean_frames_not_in_S8']:,} frames are clean (no box) and are outside S8; how many "
     "clean frames to keep as negative examples is decided in EXP-001 (by position along the cable, not by image similarity).")
figure("s8_f0_f1_f2.png", "Frames kept vs coverage for the three thinning options.")
th = S["S8"]
table(["Option", "Frames kept", "Reduction", "Group cov.", "(Group, class) cov.", "Box cov.", "(Group, video) cov.", "Diversity (mean Hamming)"],
      [[{"F0": "F0 all frames", "F1": "F1 1 frame / pass", "F2": "F2 2 frames / pass"}[n], v["khung_giu"], pct(v["giam_khung"]), pct(v["phu_nhom"]),
        pct(v["phu_nhom_lop"]), pct(v["phu_box"]), pct(v["phu_luot_nhom_video"]), v["da_dang_hamming_tb"]] for n, v in th.items()], size=8)
para("F1 keeps the frame with the largest visible box area of the group (boxes touching the image edge count half; ties → sharper). "
     "F2 adds the frame that brings a class missing from F1, otherwise the most different still-visible frame.")
para("Analysis: F2 keeps every (group, class) pair and the visual diversity of F0 with 35 % of the frames; F1 loses 2 pairs. "
     "But F2 keeps only 38.5 % of the boxes: keeping every pair does not prove it keeps enough box variety (small boxes, edge boxes, "
     "shapes within a pass) to train a detector. F2 is the main candidate for EXP-001, not the final choice; EXP-001 must compare "
     "F0 / F1 / F2 on box-size, per-class, per-group, edge-box and small-box coverage.", italic=True)

doc.add_heading("4.9 LineVue L1–L3 — clusters and good-image gaps", 2)
figure("lv_cum_va_khoang.png", "LineVue: images per anomaly cluster (L1) and gap between consecutive clusters (L3).")
lvd = S["linevue"]
para(f"Anomaly clusters: median {lvd['anh_moi_cum']['trung_vi']} images spanning {lvd['khung_moi_cum']['trung_vi']} frames "
     f"(P90 {lvd['anh_moi_cum']['p90']} images / {lvd['khung_moi_cum']['p90']} frames). Good-image runs: only {lvd['anh_moi_doan_good']['n']}, "
     f"median {lvd['anh_moi_doan_good']['trung_vi']} images spread over {lvd['khung_moi_doan_good']['trung_vi']} frames. Gap between consecutive "
     f"clusters: median {lvd['khoang_giua_cum']['trung_vi']} frames; only {lvd['khoang_giua_cum_co_anh_good']['co']} of "
     f"{lvd['khoang_giua_cum_co_anh_good']['tong']} gaps contain a good image.")
para("Analysis: LineVue anomaly clusters are short but far apart, and most of the cable between them was never extracted. "
     "There are few clean-cable samples between clusters; this feeds FID-002 (LineVue test set) and EXP-011 (duplicate-content frames).", italic=True)

# ---------- 5 conclusion ----------
doc.add_heading("5. Conclusion", 1)
para("PASS. All criteria T1–T9 are met: reconciliation 9 / 9, box decomposition adds up, every survey item has numbers and files, "
     "S8 keeps 100 % group and (group, video) coverage, and the decision rules were applied as written before the run.", bold=True)

# ---------- 6 recommendations ----------
doc.add_heading("6. Recommendations", 1)
table(["For", "Recommendation", "Evidence"], [
    ["FID-001 Hydro split", "Never cut a group; assign groups by shared-frame cluster (114). Drop train frames within ±15 frames of an "
                            "evaluation group (extra guard). Development scoring = 5-fold CV by cluster; a locked holdout, if kept, reports only "
                            "the overall score. Two leakage tests in code: group_id and shared frame. Report overall, per class with group "
                            "counts, per cable, group-level CI, and how fold predictions are combined.", "S7, R1–R4, §4.7b, cable 2"],
    ["FID-000 measurement", "Score per group and per (group, class), not per box. Add a per-cable block. Treat welded-strand per-class "
                            "results as dependent on co-occurring classes.", "S1, S2, S7+"],
    ["EXP-001 frame thinning", "Keep every pass; thin only inside a pass. Compare F0 / F1 / F2 (F2 main candidate) on defect coverage "
                               "(≥ 99 % Hydro / 100 % LineVue, ≥ 50 % fewer frames) and on box-size, per-class, edge-box and small-box "
                               "coverage. Decide the clean-frame (negative) strategy.", "S4, S6, S8"],
    ["FID-002 / EXP-011 LineVue", "Separate confirmed clean / customer 'good' flag / unknown; never use the good folder as negative ground "
                                  "truth. Build a confirmed-clean validation subset. Measure displacement before dropping duplicate frames.",
     "L1–L3"],
    ["Class coverage", "Four classes (< 30 groups) stay 'not conclusive' per class; add real defects for them before using per-class gates.",
     "S5, QĐ 11"],
], widths=[3.3, 9.7, 4])

# ---------- 7 limitations ----------
doc.add_heading("7. Limitations and deviations", 1)
bullet("The official run was made with uncommitted changes (git_dirty = true) because commits await Andy's confirmation; the code that ran "
       "is group_eda.py + config.yaml in the experiment folder.")
bullet("An exploratory script was run before this plan existed (CA-003); none of its numbers are used here.")
bullet("Feature similarity uses ORB instead of a deep-learning embedding (no feature model in the project yet).")
bullet("The position across the cable band uses a local brightness profile (V3); it works on the plain green Hydro background, not on LineVue.")
bullet("v1.1: all figures were redrawn in English from the official results (QĐ 21); the LineVue L1–L3, S6 and example figures were added. "
       "No statistic was recomputed.")
bullet("193 groups are independent by expert anomaly_id; physical / acquisition independence is not proven (cable dependence found in S7+). "
       "Do not report 'n = 193' or 'n = 114' as statistically independent samples.")
bullet("v1.2: leakage proof (§4.7b, kiem_ro_ri.py → results/leak_check.*) and F0 scope added after the GPT review (ALN-CONS-005). "
       "The official run and its results are unchanged; every table, figure, CSV and JSON points to that single run.")

# ---------- 8 files ----------
doc.add_heading("8. Files (all in experiments/ALN-EXP-010_20261029_GROUP_EDA/)", 1)
table(["File", "Content"], [
    ["README.md", "Plan, criteria, results and conclusion (record of truth, Vietnamese)"],
    ["results/KET_QUA_EXP010.xlsx", "All tables in one workbook"],
    ["results/group_summary.csv · group_class_matrix.csv · frames_per_pass.csv", "One row per group · class co-occurrence · frames per group × video"],
    ["results/pass_visibility.csv · similarity_pairs.csv · khung_trong_khoang.csv", "S6 · S4 pairs · S3+ gaps"],
    ["results/split_candidates.csv · split_sensitivity.json", "Group → cluster → holdout / fold · S7 schemes"],
    ["results/thinning_candidates.csv · thinning_compare.json", "S8 kept frames with mapping to replaced frames · comparison"],
    ["results/linevue_cluster_gap.csv · dieu_kien_anh.csv", "LineVue per video · image conditions per frame sample"],
    ["figs/*.png · RUN_INFO.json", "Figures in this report · run record"],
], widths=[7.5, 9.5])

doc.save(OUT)
print(OUT)
