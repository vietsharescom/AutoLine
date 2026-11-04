# ALN-RPT-019 — Meeting with James: LineVue × AutoLine integration — what we learned and what comes next
ID: ALN-RPT-019 | Version: v0.19 | Status: DRAFT | Date: 2026-11-04
Truy vết: SRS-CS-002, SRS-S1-004 · QĐ 107 (purpose) · QĐ 119 (automated labelling, human checks) · QĐ 128 (old LVL numbers allowed in §1, labelled) · EXP-000 / 010 / 016 / 017 / 019 / 020–027 / 032 · LVL-RPT-030 / LVL-EXP-048 (read-only)
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`) | Audience: James (Kinectrics) + project team — English
Stage: 0
Yêu cầu: Andy phiên 20 — "viết báo cáo meeting với James, giai đoạn tích hợp LineVue và AutoLabel … Claude viết lại … ngắn gọn, khoa học, hình ảnh biểu đồ dễ hiểu … bổ sung phần LineVue trước kia (mold, Andy tự làm chuẩn chấm)" · "cho phép lấy dataset hay các ổ đĩa" (QĐ 128) · "viết tôi xem"

<!-- Figures: make_figs.py (numbers copied from the runs named in the code) · f10 from experiments/ALN-EXP-032…/ve_q4.py --en · l1–l4 copied read-only from LVL-RPT-030 (English, old standard).
     Word: python scripts/md2docx.py ALN-RPT-019_MEETING_JAMES_v0.1_EN.docx README.md (run inside this folder). -->

## Summary — five points
1. **The first LineVue phase taught us to fix the answer key before the model.** Labels followed an ad-hoc standard (mold, shadow, small dark dots counted as defects) and the answer key was partly built from machine proposals, so scores moved with the key. We restarted on the **Hydro-Québec expert standard** (7 classes).
2. **Hydro and LineVue are hard in different places.** Hydro: short, blocky defects; *spaced strand* is hard because it is defined as a "wide gap". LineVue: thin, long, tilted *long scratch* and *crushed*, which look alike; no broken / bent / spaced seen so far; strands are about 2× wider in pixels.
3. **Count defects, not boxes.** 3,864 Hydro boxes are only 193 physical defects. Every split and every score is done by defect cluster.
4. **GPT zero-shot is a partial draft; a small detector plus GPT is the working draft.** GPT finds the large, clear defects and cannot name LineVue *crushed*. RF-DETR started from Hydro learns from ~20 LineVue images; merged with GPT it finds 38 % of defects under the strict box rule (IoU 0.5; 52 % at IoU 0.3) on a blind gold set — while drawing ~7 boxes per image. **Precision is the bottleneck**: simple filtering removes ~30 % of the boxes a person must delete.
5. **The score depends on how long defects are boxed.** One batch drawn with longer boxes halves the IoU 0.5 recall while the centre-hit recall stays 0.82. A drawing rule must be fixed before comparing batches.
![Before vs today](figs/f00_before_today.png)

*Share of defects found by each model, scored by box overlap only: **IoU ≥ 0.3** (left) and **IoU ≥ 0.5** (right, our main metric). Shaded bar = range over the prompts / models of that time. 28 Oct: own labels incl. mold, a dense key (10.6 defects / image). Today: Hydro standard, no mold (3 defects / image). Both models improve under every rule — GPT 0.10 → 0.37 (IoU 0.3) and 0.07 → 0.28 (IoU 0.5); RF-DETR 0.17–0.29 → 0.42 and 0.08–0.20 → 0.28. Different answer keys → a trend, not an exact comparison. Merging GPT + RF-DETR finds more (strict 0.38) but draws ~7 boxes per image, 3 of 4 of them wrong.*

![Lenient vs strict rule](figs/f00b_rules.png)

*The two scoring rules. A draft that covers only a piece of a long defect (A) or is much bigger than the defect (B) counts as found under the lenient rule but not under the strict one; only a box with the right place, size and shape (C) passes both.*

**Proposal:** start Stage 1 with a human reviewer, CVAT logs for Kinectrics to measure time per image, and automation that grows class by class (§8).

## 1. Previous phase (9–28 Oct): own standard, own answer key
*Numbers in this section use the old Andy standard (incl. mold) — **not comparable** with §2–§7 (QĐ 128).*

*Answer key = the human reference labels a draft is scored against (also called gold). If the answer key changes, the score changes even when the model does not.*

![LVL class examples](figs/l5_lvl_class_examples.png)

*Old LineVue classes: mold, discoloration and shadow were labelled next to real conductor defects.*

![LVL class mix](figs/l1_lvl_class_mix.png)

- **Mold was the largest class in the blind answer key GT3** (82 of 262 boxes) — an outdoor surface mark, not a conductor defect under the Hydro standard.

![Mold detection](figs/m1_mold_detect.png)

- **Detection on mold:** the old detector (RF-DETR on strip tiles, trained on the old labels incl. mold) placed only **11 of its 240 top-10 drafts** on the 82 mold boxes; 155 landed on the other defects. Mold boxes are mostly thin marks the detector does not learn.

![Mold score](figs/m2_mold_score.png)

- **Whether mold counts changes the score by about 0.1:** removing mold (and discoloration) from the answer key raises recall 0.45 → 0.56 and lowers precision 0.47 → 0.42 for the same detector.

![LVL ruler](figs/f1_lvl_ruler.png)

- **Same drafts, different answer key → different F1.** The first answer key was partly built from machine proposals; when 59 defects were added by hand, Qwen went from 0.19 to 0.42 F1 while GPT stayed at 0.42–0.44.

![LVL blind check](figs/l2_lvl_gt3.png)

- On a blind key, **every draft source found only about 1 in 4 defects** (recall 0.09–0.25).

![LVL customer folders](figs/l4_lvl_customer_folders.png)

- The customer's **"good" folder was not clean**: most images reviewed there contain real defects → folder names cannot be used as negative labels.

**Results on 28 Oct — GPT vs RF-DETR, same answer key, same scoring**

![GPT vs RF-DETR on 28 Oct](figs/f0_lvl_end.png)

*All sources scored on the same blind answer key (24 images, 254 defects; a draft counts when its centre falls in a defect box). **GPT** (zero-shot) is almost always right when it draws a box, but draws about 2 boxes per image and finds only 15–18 % of defects. **RF-DETR trained on LineVue labels** finds about half of the defects, with more wrong boxes. Caution: RF-DETR's training images came from 11 of the 13 recordings in this answer key, so its numbers may be optimistic.*

| Item | State on 28 Oct |
|---|---|
| Best model | RF-DETR (F1 0.46–0.53) — about 1.5× the best zero-shot combination (GPT + maps, F1 0.36) |
| Pipeline | all 9 steps ran on GPU: RF-DETR → class suggestion → SAM 3 mask → drafts in CVAT; ≈ 4.5 s / image |
| Class suggestion | right place **and** right class name: 8 % of defects; top-3 from example images worse than listing the 3 most common classes (83 % vs 97 %) |
| Verdict | **"not good enough"**; time saved not measured |
| Why we restarted | label standard not technical (mold, shadow) · answer key partly built from machine proposals · one non-expert labeller |

- **Kept from that phase:** cut the cable strip and tile it at full resolution (GPT on the strip finds 2× more; RF-DETR recall 0.08 → 0.49 with strip tiles); boxes, not points, for SAM 3.
- **Decision (28 Oct):** Hydro-Québec expert standard is the only label standard; Kinectrics' licence allows Hydro as the training base.

## 2. Two datasets, hard in different places

![Hydro expert labels](figs/i0_hydro_figure1.png)

*Hydro-Québec CableInspect-AD (paper Figure 1): expert boxes and outlines on a lab cable, green background, cable horizontal; letters = severity.*

![LineVue defect examples](figs/i1_linevue_classes.png)

*LineVue (outdoor, robot camera, cable vertical): defects boxed by our labeller under the Hydro rules (green). Long scratch and crushed are thin, tilted and look alike.*

![Strand scale](figs/i4_strand_scale.png)

*Same pixel scale (560 × 560 px windows, no resizing). LineVue has **three conductor sizes** (D1 ≈ 133 px · D2 ≈ 299 px · D3 ≈ 460 px wide). D2 strands are ≈ 73 px — **about 2× wider in pixels than Hydro strands (36 px)**, so a Hydro model sees LineVue at the wrong scale. Strand width of D1 / D3 is not measured yet.*

![Class mix](figs/f2_class_mix.png)

*Which defects each dataset contains: Hydro has all 7 classes (spaced strand most); LineVue so far is almost only long scratch and crushed — the two classes Hydro has fewest of. Compare shares, not totals (Hydro counts physical defects, LineVue counts boxes).*

![Strand measure and normalise](figs/i5_strand_normalise.png)

*How size is measured: in each image we measure the cable width and one strand width in pixels (Hydro: 1 strand ≈ 12 % of the cable width ≈ 36 px). Defect length is then expressed in strand widths, so it can be compared across cameras. To give a model the same view, LineVue images are resized so one strand has the same number of pixels as in Hydro (D2: × 0.49).*

![Defect size](figs/f3_defect_size.png)

*How long each defect is, in strand widths. LineVue's main classes sit at both ends: crushed is short, long scratch is the longest and thinnest. LineVue defects are not smaller in pixels — they are **thinner than one strand** (box short side ≈ 31–58 px vs a 73 px strand), which makes box matching hard.*

| | Hydro-Québec CableInspect-AD | LineVue (Kinectrics) |
|---|---|---|
| Scene | lab, green background, cable horizontal | outdoor, soil / grass / robot frame, cable vertical |
| Conductor width | ≈ 290 px (3 cables) | D1 ≈ 133 · D2 ≈ 299 · D3 ≈ 460 px (73 · 2,002 · 127 images) |
| Strand width | ≈ 36 px (12 % of cable width, ≈ 8 strands across) | D2 ≈ 73 px (≈ 4 strands across); D1 / D3 not measured |
| Typical defect | short, blocky (broken 1.7 · crushed 3.0 strand widths) | thin, long, tilted (23–32 % of boxes rotated) |
| Hard class | **spaced strand** — "wide gap" vs normal gap; GPT finds 7 / 122 when the prompt excludes "gaps between strands" | **long scratch** (thin, tilted, IoU-sensitive) and **crushed** (looks like long scratch) |
- Spaced strand often appears together with welded (15 defects) and broken (13).

## 3. Class = what the defect is; group = which boxes are the same defect
**Decision:** the model predicts the **7 Hydro classes** (LineVue: the classes it actually contains). The **group** (one physical defect) is not a target — it is the unit we **split** and **count** by.

![One defect, many boxes](figs/g1_one_defect_many_boxes.png)

*Hydro films 3 cables. The camera moves along the cable, so a defect stays in view for several consecutive frames (median 5 per pass); each side of the cable (A, B) is filmed in 3 passes and the cable is turned between passes, so the same defect is recorded again in every pass. One representative defect per cable: **17, 13 and 15 boxes — but each is only 1 defect**.*

![Split leak](figs/g2_split_leak.png)

*If train / test is split by box (or by class), frames of the same defect end up on both sides — the model is tested on a defect it has already seen, and the score is too high. Splitting by group / frame cluster keeps each defect on one side.*

![Boxes vs defects](figs/g3_boxes_vs_defects.png)

*Box counts look large, but independent samples are physical defects: long scratch has 515 boxes but only 24 defects. With fewer than 30 defects a per-class result is reported as "not enough to conclude".*

![CI vs defects](figs/k1_ci_vs_defects.png)

*Why 30: with few defects one hit or miss moves recall a lot (1 of 15 = 7 points), so the range where the true value may lie is too wide to call a class pass or fail. Below ~30 defects the range is wider than ±0.15. LineVue gold E3 has only 3 welded and 7 deposit defects → today we can judge the total, not single classes.*

| Rule | Hydro | LineVue |
|---|---|---|
| Independent unit | physical defect (193), frame cluster (114) | frame cluster (frames ≤ 30 apart in one recording) |
| Split | 5-fold by cluster, ±15-frame buffer, no Hydro holdout (a 20 % holdout leaves 6 / 7 classes with < 10 defects) | by cluster; recordings `_09` / `_14` sealed for acceptance and hand-over |
| Leak check | 9 / 9 checks pass | gold locked by whole cluster (2 leaks caught and removed) |
- Small classes: crushed 29 · long scratch 24 · welded 17 · bent 15 defects (< 30 → per-class results are "not enough to conclude").

## 4. Normalise the image before the model

![Pipeline steps](figs/i2_pipeline_steps.png)

*One LineVue frame through the pipeline: (1) camera frame · (2) the cable is found and masked · (3) the strip is cut into 512 px tiles at full resolution · (4) draft boxes from GPT (blue) and RF-DETR (orange) against the labeller's boxes (green).*

- **Cable strip:** Qwen3-VL finds the cable → SAM 3 mask → crop + 16 px margin; 30 / 30 new images pass (SAM 3 IoU 0.96–0.99).
- **Tiles:** 512 px squares at native resolution along the strip.
- **Hydro model applied directly to LineVue: no signal** (P 0.05 · R 0.01), even after rotating and rescaling strands → the detector must learn on LineVue images.
- **Not done yet:** lighting normalisation; background recolouring is designed but postponed.

![GPT on the strip](figs/l3_lvl_gpt_strip.png)

## 5. GPT zero-shot: where it helps and where it fails

![GPT prompts](figs/f5_gpt_prompts.png)

- **Finding regions:** three prompts give three points on one precision–recall line → **the prompt is not the main lever** (full prompts and differences: Appendix A). Defects shorter than 20 px: 0 / 18 found.

![GPT naming](figs/f6_gpt_naming.png)

- **Naming classes:** on Hydro expert boxes GPT reaches macro 0.58; on LineVue *crushed* it is **0 / 33** (25 called long scratch).
- **Same question, three runs:** we asked GPT to name every defect **3 times** with the same prompt and the same crop.

![GPT naming repeated](figs/f6b_gpt_repeat.png)

![GPT naming examples](figs/f6c_gpt_repeat_examples.png)

*Each defect named 3 times by GPT zero-shot (Hydro: 236 expert defects, EXP-017 · LineVue: 82 pilot boxes, T11). Green = same name every run and right · red = same name every run but wrong · orange = the name changes between runs. Below: crops with the reference box (yellow) and the 3 answers.*

| | Hydro (236) | LineVue pilot (82) | LineVue crushed (33) |
|---|---|---|---|
| same name 3 / 3, right | 143 (61 %) | 42 (51 %) | 0 |
| same name 3 / 3, **wrong** | 63 (27 %) | 29 (35 %) | **25 (76 %)** |
| name changes between runs | 30 (13 %) | 11 (13 %) | 8 (24 %) |

- **Why we do not use GPT zero-shot to name the class (yet):** (1) about **1 defect in 8 gets a different name on each run**, so one call is not reproducible; (2) more serious, **about 1 in 3 gets the same wrong name every time** — repeating the call and voting does not fix it (LineVue *crushed*: 25 / 33 always wrong, mostly "long scratch"); (3) GPT gives **no confidence score**, so a reviewer cannot tell a stable-right answer from a stable-wrong one. Free-text names also do not always map onto the 7 classes, and asking "is this class X?" invites false agreement. → In Stage 1 the class comes from the trained detector (or the reviewer); GPT naming stays a suggestion until a class-by-class test (EXP-029) shows a class can be trusted.
- **Class cards** (definition, positive / negative signs, confusable pairs, source of each line — Appendix B) are useful **for the human labeller**; 3 pair rules passed a blind test. They do not rescue *crushed* for GPT; a rule-based variant (12 attributes → class) scored 0.25 and was dropped.

## 6. Detector + GPT: the working draft

![Detector and gate](figs/f7_detector_gate.png)

![GPT alone vs RF-DETR alone vs merged, batch Q4](figs/i4_combine_q4.png)

*Latest run, as images: the new batch Q4 (30 unseen images, labelled blind; the 3 images with the most defects, not chosen by result). Each row = one image; columns = GPT v2.3 alone · RF-DETR alone (trained on the 23 pilot images only) · merged draft (U2). Green = labeller's box; draft colour by box overlap: red IoU ≥ 0.5 · orange 0.3–0.5 · grey < 0.3 (reviewer deletes).*

| Batch Q4, all 30 images (55 defects) | found at IoU 0.5 | found at IoU 0.3 | boxes | boxes to delete (IoU < 0.3) |
|---|---|---|---|---|
| GPT alone | 5 | 9 | 104 | 95 |
| RF-DETR alone | **14** | **22** | 170 | 147 |
| GPT + RF-DETR merged (U2) | 9 | 20 | 193 | 172 |

- **What the images show:** GPT draws few boxes and misses most thin defects; RF-DETR finds more of them; merging adds GPT's large-defect boxes. **But on Q4 the merged draft fits fewer defects at IoU 0.5 than RF-DETR alone (9 vs 14):** the merge rule keeps the GPT box when a GPT and an RF-DETR box overlap, and here the RF-DETR box was often the tighter one (e.g. Q10: 3 / 7 → 1 / 7). On gold E3 the same rule gave the best result (chart above: 0.38 vs 0.28). → Which box to keep in an overlap is a setting to test on new data (hypothesis found after looking at Q4; not changed in this report). The labeller's long boxes in Q4 (§7) also lower every IoU 0.5 number here.

- **RF-DETR** on strip tiles, started from Hydro weights, learns from ~20 LineVue images per fold; Hydro start beats COCO in every seed; 1-class ≈ 7-class.
![Detection results](figs/i3_detection_results.png)

*Merged draft on three pilot images the detector did not train on (cross-validation): red = matches the labeller's box, orange = on the defect but a different shape (reviewer adjusts), grey = no defect (reviewer deletes).*

- **GPT and RF-DETR find different defects** → merged draft (U2). On the blind gold E3 (20 images, 60 defects, never trained): recall IoU 0.3 **0.52**, IoU 0.5 **0.38**, precision 0.24 → Stage-0 gate **"yes, with limits"**.

![Precision](figs/f8_precision.png)

- **Precision work:** 38 % of wrong boxes sit on a real defect (several pieces for one defect); the rest is strand texture, cable edge, reflections, and GPT boxes on clean images. On a **new 30-image batch** (locked settings, one run): **−29 % boxes to delete**, recall unchanged. A second-opinion classifier (DINOv2 / Qwen) is not good enough yet (AUROC ≤ 0.71).

## 7. Measurement finding: how long defects are boxed changes the score

![Box size](figs/f9_box_size.png)

![Q4 example](figs/f10_q4_example.png)

- In batch Q4 the labeller drew **one long box over a whole strand section**; the draft found the same spot in pieces (orange). IoU 0.5 recall 0.17 vs centre-hit 0.82.
- **Need:** one written rule for long defects (one long box vs one box per visible piece), and a coverage-based score next to IoU 0.5.

## 8. Notes for Kinectrics on data collection — and why they matter even for zero-shot
**What we found**
1. **Defects sit all around the conductor, and filming is continuous.** Hydro filmed each cable on 2 sides × 3 passes, turning the cable between passes → one defect = 11–22 boxes on average (§3). Hydro publishes a **defect id** and **frame index**, so duplicates can be grouped and kept on one side of a split.
2. **LineVue images also come from continuous robot video:** consecutive images of one recording are almost the same view of the same defects.

![LineVue near-duplicates](figs/k2_linevue_near_duplicates.png)

3. **LineVue gives no defect id, side, pass or position** — we can only rebuild frame clusters from file names (70.7 % of adjacent frame pairs are near-duplicates; a cluster is ~10 images). If LineVue cables are also passed or turned several times like Hydro, **the same defect can appear in different recordings**, and even a split by recording may leak — we cannot check this without position data.
4. **The customer folder "good / normal" is mixed.** In our blind batch Q4, **9 of 18 "good" images contain defects** (and 1 of 12 "anomaly" images has none). Folder names cannot be used as labels or as clean negatives.

![Good folder with defects](figs/k3_good_folder_with_defects.png)

**Requests for future LineVue data**
| Per image | Per labelled defect | Per delivery |
|---|---|---|
| recording id · frame index or time stamp · line / span / position along the conductor · conductor type and size · side or pass if repeated | a **defect id that stays the same across frames and passes** | images actually checked as clean (not only folder names) · at least 2 whole recordings kept unseen for acceptance |

**If James says: "Zero-shot works on any image — why care about splits?"** — prepared answer
| Point | Answer | Evidence |
|---|---|---|
| Running vs **measuring** | Zero-shot can *run* on any image, but to *measure* it we need an answer key. If the key holds 15 near-identical frames of one defect, that defect counts 15 times — the score is driven by a few defects and looks more certain than it is. | k2 · §3 (1 defect = 11–22 boxes) · k1 |
| Zero-shot still has **choices** | We choose prompts, thresholds, top-K and filters by looking at images. Choosing on frames that are also in the answer key is a leak. A filter chosen on the pilot (keep GPT boxes that repeat in 2 / 3 runs) removed 13 wrong boxes there but only 2 on new images. | EXP-032 §4.2 / §4.5 |
| The product **is not only zero-shot** | Stage 1–2 trains a detector on reviewed labels — any leak then inflates the score directly. In the old phase, the score moved with how the answer key was built (Qwen F1 0.19 → 0.42). | §1 (f1) · g2 |
| **"Good" is not clean** | Boxes on "good" images are often real defects; using the folder as truth would call them false alarms and understate precision. | k3 |

## 9. Next steps — proposal for discussion
| # | Step | Who | Output |
|---|---|---|---|
| 1 | Fix the drawing rule for long defects | Andy + James | rule in the class standard; re-score E3 / Q4 |
| 2 | Stage 1 tool: drafts into CVAT with source per box, action log, hidden gold images | AutoLine | Kinectrics can measure minutes / image and actions / image |
| 3 | Class naming by class (GPT · DINOv2-kNN · RF-DETR) and SAM 3 masks | AutoLine | which classes the machine may pre-fill (L2) |
| 4 | Automation levels L1 → L2 → L3 opened **class by class** | team | human checks drafts; spot checks only when a class is proven |
| 5 | Time measurement on real batches | Kinectrics | the final yes / no for the product |
**Open questions for James:** drawing rule preference · which classes matter most for repair decisions · time budget per image that would make the tool worthwhile.

## Appendix A — Prompts (verbatim, locked by sha256)
### A1. GPT region finding (no class names) — three versions on the same 25 LineVue pilot images
| Version | What changed | Precision | Recall | Read |
|---|---|---|---|---|
| **v2.2** (`prompt.txt`) | report only **"clear, significant"** damage; **do not report** small or thin scratches, thin dark lines | 0.42 | **0.10** | precise but misses thin long scratches |
| **v2.3** (`prompt_v23.txt`, in use) | explicitly **asks** for scratches along a strand *"even when they are narrow"*, dented / crushed, broken / bent / fused strands, built-up material; still excludes tiny dots, stains, mold, shadows | 0.20 | **0.26** | finds 2.6× more, at half the precision |
| **open** (`prompt_mo.txt`) | short, generic: *"find every defect that may need repair"* | 0.32 | 0.15 | in between |
*Scoring: IoU 0.5, one box per defect (EXP-019). The three prompts are three points on one precision–recall trade-off; wording moves the point, it does not lift both.*

![Prompts at a glance](figs/fA_prompts.png)

*(a) The three region prompts on the LineVue pilot: the short open prompt and the long v2.2 / v2.3 land on the same trade-off — what changes the result is the **include / exclude list**, not the length. (b) For naming, the direct question (M1, pick one of 7) beats a long chain of 12 attribute questions + rules (M2): every "unclear" answer in the chain drops the defect. (c) The prompt in use, v2.3, is built from fixed blocks.*

**What we conclude about prompts**
1. **Length is not the lever.** 78, 259 and 287 words gave three points on one precision–recall line; none lifted both. The wide intervals (25 images, already seen) make this a trend.
2. **Structured, with fixed blocks** — what the image is · scope (only the conductor, what to ignore) · what to report · what not to report · box rule · output format — so one block can be changed at a time and the effect measured.
3. **The include / exclude list sets the operating point.** Choose it from what the reviewer needs: for Stage 1 drafts we keep v2.3 (recall first), and remove wrong boxes with filters (§6) rather than with stricter wording.
4. **Ask one direct question; avoid long reasoning chains.** A multi-step prompt (M2) lost 0.33 macro against the direct choice (pre-registered, CI below 0).
5. **Lock and test every prompt.** Each version is locked by sha256 and scored on images not used to write it; we change one block per test. Further gains are expected from the image input (crop, resolution), the detector and filtering, not from rewording.

**v2.3 — full text** (sent with the cable strip image; sha `cd98bbdb…`):
```
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear physical damage to the conductor, including:
- scratches or abrasion marks running along a strand, even when they are narrow;
- strands that are dented, flattened or crushed;
- strands that are broken, separated, bent or fused;
- larger foreign material built up on the surface.
Do not report: tiny isolated pits or dots, rows of small dots, very short tiny scratch marks,
dark lines or black marks that are only discoloration with no visible damage to the metal,
mold spots, stains, dirt, discoloration, shadows, reflections, or the normal texture and gaps
between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```

### A2. GPT class naming — "M1": pick one of the 7 classes (`configs/prompts/vlm_chon_lop.yaml`, sha `69009931…`)
GPT receives **two images** of one region — the full view with a frame drawn around it, and a close-up crop — and returns JSON `label` + short `evidence`:
```
You see two images of the same region of an overhead power cable: (1) the full view with a frame
drawn around the region, (2) a close-up crop of the framed region. Judge only what is inside the
frame. Choose exactly one label for the framed region from the list below, or 'uncertain' if the
evidence is not enough. Severity grades are listed only to describe each label.
- broken strand: partial / complete / extracted …   - welded strand: superficial / partial / deep …
- bent strand · long scratch · crushed · spaced strand · deposit (each with its two Hydro severity grades)
- uncertain
```
Result: Hydro expert boxes macro 0.58 · LineVue pilot 54 % (crushed 0 / 33). The variant "M2" (GPT answers 12 yes / no attributes, rules decide the class) scored 0.25 and was dropped.

## Appendix B — Class card (`configs/class_cards/hydro7_tu_dien.yaml`)
**What it is:** one card per class, used by the **human labeller** and by the checking rules. Hydro-Québec publishes only the **severity grades** of each class, not a full class definition — so every other line of the card carries its **source**: `HYDRO_SOURCE` (Hydro text) · `HYDRO_DATA` (measured on Hydro expert boxes) · `AUTOLINE_OPERATIONAL` (our rule, passed a blind test) · `HYPOTHESIS` (not yet tested) · `UNRESOLVED`.

| Class | Hydro severity grades (verbatim) | Our working definition | Not this class | Definition source |
|---|---|---|---|---|
| broken strand | partial: modified but still connected · complete: cut but in place · extracted: part seen outside the cable | strand continuity is broken, incl. a piece lifted out of the cable | strands intact, only a gap → spaced | rule H-04 (blind test 17 / 20) |
| welded strand | superficial: each strand identifiable · partial: strands fused · deep: strand disconnected by fusion | metal melted by heat: fused / beaded strands | only a gap, no melting → spaced | rule H-03 (24 / 27) |
| bent strand | light / important: distortion smaller / bigger than one strand width | one strand bends or leaves its path, at the gap | gap stays parallel → spaced | rule H-01 (16 / 18) |
| spaced strand | light: next layer not visible · important: next layer visible | abnormal gap between two neighbouring strands, strands parallel and intact | bent at the gap → bent; cut → broken; melted → welded | rules H-01 / H-03 / H-04 |
| long scratch | light / important: width smaller / bigger than 1/3 strand | thin long groove along the strand | — | **unresolved** (not yet tested) |
| crushed | light / important: smaller / bigger than one strand width | strands pressed flat or deformed | — | **unresolved** |
| deposit | light / important: smaller / bigger than one strand width | material on top, strands intact underneath | deposit ↔ welded | **unresolved** |

**Pair rules for confusable classes** (one attribute decides the pair):
| Pair | Deciding question | Status |
|---|---|---|
| bent ↔ spaced | does one strand leave its helical path? yes → bent | tested blind (16 / 18) |
| broken ↔ spaced | is there a cut strand end? yes → broken | tested blind (17 / 20) |
| spaced ↔ welded | are strands fused? yes → welded | tested blind (24 / 27) |
| **crushed ↔ long scratch** | damage length: short (≤ 5 strands) → crushed · long (≥ 10) → long scratch | **hypothesis — not yet tested** (this is the pair GPT fails on LineVue) |
| deposit ↔ welded | — | **unresolved** |
**How it is used / can be used:** today the card guides the human labeller and the CVAT label list; the verified pair rules are the first candidates for **automatic checks** of a suggested class. The two LineVue classes that matter most (crushed, long scratch) are the ones the card cannot yet separate — a blind test of the length rule is the next step (planned with class naming, EXP-029).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 shares its 14 recordings with the pilot images, in different frame clusters — **not video-independent**; the same applies to batch Q4 (`deployment-shift unverified`).

## Limits
Small sets (23 pilot images · 20 gold · 30 new); one non-expert labeller; new batches share recordings with the pilot (different frame clusters, not different videos); GPT prices are third-party estimates; hours saved are **not yet measured**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.19 | 2026-11-04 | Andy phiên 21 "bổ sung hình ảnh kết quả box và detect mới nhất thể hiện kết quả combine thế nào nếu 1 mình gpt thế nào ngay dưới biểu đồ kết quả recall f1 precision iou": §6 dưới f7 thêm hình **i4_combine_q4** (`make_combine.py`, nạp như `tp.py q4_cham`: GPT v2.3 lượt 0 · RF-DETR p23_hydro1 s0 · U2; 3 ảnh nhiều vết nhất Q10 / Q09 / Q08, chọn trung tính) + bảng 30 ảnh (IoU 0,5 / 0,3: GPT 5 / 9 · RF-DETR 14 / 22 · gộp 9 / 20; gộp khớp `q4_ket_qua.json` TP 9 · 193 box) · **phát hiện:** ở Q4 luật gộp ưu tiên GPT làm mất box RF-DETR khít hơn → gộp < RF-DETR riêng tại IoU 0,5 (giả thuyết hậu nghiệm, cần thử trên dữ liệu mới) |
| v0.18 | 2026-11-04 | Andy phiên 21 "Appendix A — Prompts cũng trình bày dạng hình ảnh … prompt dài, phức tạp, đơn giản hay theo cấu trúc tốt nhất là gì? kết luận về prompt nên thế nào": Appendix A thêm hình **fA_prompts** (`make_prompts.py`: (a) 3 prompt tìm vùng P / R + KTC theo video, số từ đo trên tệp 78 / 259 / 287 · (b) M1 0,58 vs M2 0,25 · (c) 8 khối của v2.3) + mục **5 kết luận về prompt** |
| v0.17 | 2026-11-04 | Andy phiên 21 "bổ sung kết quả detect chữ của gpt ra nhiều lần nhưng mỗi lần không cùng 1 tên? chỉ số bao nhiêu? hình ảnh minh hoạ. và đó là lý do zero shot chưa thực hiện name trên gpt": §5 thêm hình **f6b** (3 lượt / vết: đúng ổn định · sai ổn định · đổi tên) + **f6c** (4 ảnh mẫu) + bảng — tính lại từ `runs/ALN-EXP-017/chinh/goi_ten.jsonl` (M1) và `runs/ALN-044/m1/goi_ten.jsonl` bằng `make_naming.py` (→ `naming_repeat_stats.json`): Hydro 143 / 63 / 30 · LineVue 42 / 29 / 11 · crushed 0 / 25 / 8; lý do ghi đủ 3 ý (đổi tên 13 % · **sai ổn định 27–35 %** · không có điểm tin cậy) |
| v0.16 | 2026-11-04 | Andy phiên 21 "trong biểu đồ đều quy về iou 0.3 và 0.5. đổi lại biểu đồ … line": hình Before vs today thành **biểu đồ đường 2 ô** (IoU 0,3 · IoU 0,5), bỏ ô tâm; f7 ô phải thay "recall centre-hit" bằng **recall IoU 0,3** (EXP-027 `ket_qua.json` r03: RF-DETR 0,422 · GPT 0,367 · gộp 0,517); Summary điểm 4 và §6 bỏ 0,72 → IoU 0,3 0,52 |
| v0.15 | 2026-11-04 | Andy "tính 0,3 IoU thì bao nhiêu, thêm bên cạnh": hình Before vs today thành **3 ô** (tâm · IoU 0,3 · IoU 0,5); bổ sung số RF-DETR cũ trên GT3 từ `LVL-EXP-056 analysis.json` (R0-full_last / R1-tile_last: IoU 0,3 0,165–0,287 · IoU 0,5 0,079–0,197 — trước ghi nhầm "not measured") · GPT cũ IoU 0,3 0,098–0,110 (EXP-053 score.json) · hôm nay GPT 0,367 / RF-DETR 0,422 (EXP-027) |
| v0.14 | 2026-11-04 | Andy "hình minh hoạ bên phải strict rule là gì": thêm hình sơ đồ **luật dễ vs luật chặt** (f00b): 3 ca — A box một đoạn của vết dài (tâm HIT, IoU 0,21 miss) · B box quá to (tâm HIT, IoU 0,18 miss) · C box khớp (cả hai HIT, IoU 0,87); định nghĩa IoU = phần chồng ÷ phần hai box phủ |
| v0.13 | 2026-11-04 | Andy "bổ sung prompt và class card": **Appendix A** — 3 phiên bản prompt GPT tìm vùng (v2.2 · v2.3 · mở: khác ở câu nào + P / R, EXP-019) + nguyên văn v2.3 (sha `cd98bbdb…`) + prompt gọi tên M1 (2 ảnh, 7 lớp + uncertain, sha `69009931…`; M2 thuộc tính 0,25 bỏ) · **Appendix B** — class card: nhãn nguồn từng dòng · bảng 7 lớp (mức S1 nguyên văn Hydro · định nghĩa làm việc · không phải lớp · nguồn) · luật cặp (3 đã kiểm mù H-01 / H-03 / H-04 · crushed ↔ long scratch giả thuyết · deposit ↔ welded chưa giải) · cách dùng; §5 trỏ tới phụ lục |
| v0.12 | 2026-11-04 | Andy "cẩn thận số 0,72 ở đâu mà cao vậy" → "gpt và rf": kiểm lại 0,72 (đúng `ket_qua.json` EXP-027, 43 / 60) nhưng **cao do luật ghép tâm nới (max 5 px / 25 % cạnh ngắn) + gộp vẽ 7,1 box / ảnh cho 3 vết / ảnh** → hình Before vs today chỉ còn **GPT và RF-DETR**, 2 ô luật dễ (tâm) / chặt (IoU 0,5): GPT 0,15–0,18 → 0,55 · 0,07 → 0,28; RF-DETR 0,45–0,52 → 0,57 · trước không đo → 0,28; chú thích nêu gộp 0,38 (IoU 0,5) với 7 box / ảnh |
| v0.11 | 2026-11-04 | Andy "khi thử nghiệm trên LineVue vẽ mold thì GPT 0,23 … RF-DETR bao nhiêu … hôm nay … không có mold kết quả bao nhiêu, dễ so sánh" → "ok" → "vẽ hình": Summary thêm hình **Before vs today** (recall ghép tâm, cùng luật): GPT 0,15–0,18 → 0,55 · RF-DETR 0,45–0,52 → 0,57 · gộp 0,23 (GPT + bản đồ) → 0,72 (GPT + RF-DETR); ghi rõ khác bộ đáp án = xu hướng; IoU 0,5 hôm nay 0,38 |
| v0.10 | 2026-11-04 | Andy "Defect size … cho hình thước đo sợi cáp, đo hình khi dùng pixel kiểm tra kích thước hình và chuẩn hoá về cùng pixel": hình i5 (`make_strand.py`) 3 ô — Hydro đo bề ngang cáp + 1 sợi bằng pixel · LineVue D2 cùng tỉ lệ · LineVue D2 chuẩn hoá × 0,49 cho 1 sợi = 36 px như Hydro; chú thích ghi EXP-020 (chỉ chuẩn tỉ lệ thì model Hydro vẫn không có tín hiệu) · thêm ghi chú RF-DETR GT3 có thể lạc quan (chung 11 / 13 video) |
| v0.9 | 2026-11-04 | Andy "thay biểu đồ này là chỉ số của model cuối cùng chạy với GPT hay RF-DETR F1 recall precision, bỏ old phase … nhìn không hiểu": hình f0 vẽ lại — **P / R / F1 của 6 nguồn trên cùng đáp án GT3 v1.3 (254 vết), cùng thước ghép tâm 1–1**: GPT câu mở 1,00 / 0,15 / 0,26 · GPT + class card 1,00 / 0,18 / 0,31 · bản đồ + Qwen 0,70 / 0,14 / 0,23 · GPT ∪ bản đồ 0,80 / 0,23 / 0,36 (LVL-EXP-053 §9) · RF-DETR 7 lớp ô dải 0,48 / 0,45 / 0,46 · 1 lớp cả ảnh 0,55 / 0,52 / 0,53 (LVL-EXP-056 §4g); tiêu đề nhỏ + bảng viết lại, bỏ chữ "old phase" |
| v0.8 | 2026-11-04 | Andy "Previous phase (9–28 Oct): cho kết quả cuối cùng giai đoạn này": §1 thêm **"Where the old phase ended"** — hình f0 (nháp tốt nhất RF-DETR ô dải: VALID P 0,59 · R@10 0,52 · 4,1 FP / ảnh; GT3 0,48 / 0,45 · 5,3; 3 vs 10 nháp / ảnh) + bảng 6 dòng (pipeline 9 / 9 bước ~4,5 s / ảnh · gọi tên ảnh mẫu 83 % < 3 lớp đông nhất 97 % · vòng Stage 0 23 % vết / 8 % đúng chỗ + tên · giờ chưa đo · nguyên nhân gốc) — nguồn LVL-RPT-034 §0 / §2.1, sổ cái B2 25–28/10 |
| v0.7 | 2026-11-04 | Andy "thêm phần này để Kinectrics lưu ý … cable lỗi các mặt xung quanh … hình trùng cho 1 defect … LineVue chỉ biết good / normal, nhiều hình không good trong normal … nếu dây cáp chụp giống Hydro thì leak còn trầm trọng hơn … James sẽ nói zero-shot thì bất cứ hình nào, chuẩn bị phương án trả lời và hình ảnh chứng minh": **mục 8 mới** (4 phát hiện · bảng yêu cầu dữ liệu · bảng trả lời James 4 điểm kèm bằng chứng) + 3 hình (`make_kinectrics.py`): khoảng tin cậy theo số vết (mục 3) · 5 khung LineVue liên tiếp gần trùng · ảnh thư mục "good" có vết (Q4: 9 / 18); Next steps → mục 9 |
| v0.6 | 2026-11-04 | Andy "họ có 3 cable, nên vẽ đại diện … 1 defect trên cable nhưng có 19 khung, lý do là cable quay trong lúc chụp mặt A, B": hình g1 vẽ lại **3 cáp × 1 vết đại diện** (cỡ trung vị từng cáp: 17 / 13 / 15 box), nhãn mặt + lượt từng khung; chú thích giải thích cơ chế (camera chạy dọc cáp → nhiều khung liên tiếp; 2 mặt × 3 lượt, xoay cáp giữa lượt) — `group_examples.json` |
| v0.5 | 2026-11-04 | Andy "count defects, not boxes … muốn nói lên điều gì? quyết định chọn 7 classes hay groups" · "diễn tả bằng hình ảnh thế nào": mục 3 viết lại — **class = nhãn dự đoán (7 lớp Hydro), group = đơn vị chia + đếm**; 3 hình mới (`make_group.py`): 1 vết Hydro = 19 box qua 3 lượt quay · sơ đồ chia theo box (rò) vs theo nhóm · số vết theo lớp kèm số box (long scratch 515 box = 24 vết; 4 / 7 lớp < 30) — thay hình phễu f4 |
| v0.4 | 2026-11-04 | Andy "class mix ý nghĩa gì" · "linevue cực nhỏ = 2× là gì" · "cho tôi hình thước đo tỉ lệ sợi cáp" · "so sánh các loại sợi": thêm **hình cùng tỉ lệ pixel** Hydro vs LineVue D1 / D2 / D3 (thước 100 px + thước 1 sợi, `make_strand.py`) · bảng thêm bề ngang dây 3 cỡ + số ảnh · câu ý nghĩa dưới 3 hình mục 2 · sửa tiêu đề hình cỡ vết ("Hydro short" sai một phần) · câu "2×" = sợi to gấp đôi về pixel, vết mảnh hơn 1 sợi |
| v0.3 | 2026-11-04 | Andy "thêm hình mold và kết quả detect trên mold" · "different answer key là gì": §1 thêm định nghĩa answer key · ảnh ví dụ lớp cũ (mold / discoloration / shadow) · **ảnh phát hiện trên mold** (GT3 v1.3 + RF-DETR R1-tile LVL-EXP-056: 11 / 240 nháp top 10 rơi vào 82 box mold) · biểu đồ có / không tính mold (R 0,45 → 0,56) — `make_mold.py` (đọc LVL, QĐ 128) |
| v0.2 | 2026-11-04 | Andy "sao không có hình ảnh gì về detect defect, image con người dễ hình dung hơn": thêm 4 hình ảnh thật — Hydro Figure 1 (box chuyên gia) · ví dụ 4 lớp LineVue (box người vẽ, chuẩn Hydro) · các bước pipeline trên 1 ảnh · kết quả phát hiện trên 3 ảnh pilot (đúng / lệch hình / sai) — `make_images.py` |
| v0.1 | 2026-11-04 | Bản đầu (Andy "viết tôi xem"): 8 mục, 14 hình tiếng Anh (10 sinh từ số thí nghiệm, 4 chép từ LVL-RPT-030 theo QĐ 128) — DRAFT chờ Andy duyệt |
