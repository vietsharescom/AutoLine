# ALN-CONS-009 — Phiếu yêu cầu tư vấn: chia dữ liệu Hydro (holdout + k-fold theo cụm + tập hiệu chỉnh + chống rò)
ID: ALN-CONS-009 | Version: v0.1 | Status: DRAFT | Date: 2026-10-30
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-FID-001 v0.1 DRAFT (§3.2–§3.5, §6 câu 1–3) · ALN-FID-000 v0.4 APPROVED (§3.1, §3.2, §3.12) · ALN-EXP-010 v1.2 · QĐ 15 / 22 · SRS-CS-002, SRS-CS-003, SRS-CS-009, SRS-CS-010 · CONS-002 / 004 / 005 (đã đọc mục kết luận — AIMS §12 C6)
Nguồn được hỏi: GPT · Grok · PILOT · dev (Andy gửi) — nguyên văn ở `ALN-CONS-009/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy tin #151: "split dataset is the most important for autoline, write me a consutation request carefully docs/features/ALN-FID-001_20261029_CHIA_GOLD_HYDRO.md"
     §1 viết tiếng Anh vì Andy viết yêu cầu bằng tiếng Anh và người nhận là AI / dev bên ngoài (tiêu đề mục giữ tiếng Việt cho check_docs).
     Chỉ dán §1. Dữ liệu trong §1 = CableInspect-AD (Hydro-Québec, công khai); dữ liệu khách chỉ nhắc ở mức mô tả, không số riêng, không ảnh (L3).
     Mọi số trong §1 là V0 từ ALN-EXP-010 v1.2 (results/) hoặc đếm lại trong phiên 2026-10-30 (bước lấy khung theo video). -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo yêu cầu của Andy (tin #151: "split dataset is the most important for autoline, write me a consultation request carefully")

### 1.1 Mục đích — Purpose
We are building **AutoLine**, a pipeline that pre-labels defects on images of **high-voltage power-line cables** (a robot camera travels along the cable). The output is **bounding boxes with a class**, using **7 defect classes defined by Hydro-Québec experts**: broken strand, welded strand, bent strand, long scratch, crushed, spaced strand, deposit. Humans then correct these boxes instead of drawing from scratch.

Before any model exists, we want to **create and lock one data split** of the public expert-labelled dataset (CableInspect-AD, Hydro-Québec). Every training run, every model comparison and every score will read only this split file. It cannot be changed later without invalidating all earlier numbers.

**This is the most important design decision in the project.** If the split leaks, every later number is optimistic, and we will choose the wrong models. If it is too conservative, the rare classes have almost nothing left to train or to measure.

**Role of this dataset (already decided):** it is the **source domain**, used for training, development, model comparison and regression checks. It is **not** the acceptance gate. Acceptance is measured on a **separate, human-labelled test set from the customer's own field videos** (different videos, never trained on). That set is out of scope here.

### 1.2 Hiện trạng — Current state
**Dataset (public, CableInspect-AD):**
| Item | Value |
|---|---|
| Videos | **18** = 3 cables × 2 sides (A / B) × 3 recording passes (01 / 02 / 03). Lab setting, uniform background |
| Frames | **4,798** extracted frames. The number in each file name is the **original video frame index**. 16 videos keep **every 3rd frame** (index step 3). Videos `C01_A03` and `C01_B03` keep **every frame** (step 1) |
| Frames with ≥ 1 box | **2,639** · frames with no box ("clean frames"): **2,159** |
| Boxes | **3,864**, drawn by experts, **continuously**: only 6 / 494 (group, video) pairs have a gap of unlabelled frames inside the tracked range |
| Annotation ID | each box has an expert `anomaly_id`, the same physical defect across frames, passes and sides |

**Definitions used below:**
- **Group** = (cable, `anomaly_id`): one physical defect. It merges sides A / B and all passes. **193 groups.** A group is **never split** across roles.
- **(Group, class) pair**: one group may carry several classes. **236 pairs.** Classes per group: 1 class 156 · 2 classes 31 · 3 classes 6.
- **Cluster** = connected component of groups that **share at least one frame** (two defects visible in the same image). **114 clusters**; the largest has 9 groups; 74 groups stand alone. The cluster is the **unit assigned** to holdout / folds.
- **Buffer** = training frames within ±N frame indices of an evaluation group, in the same video. They are excluded from training (not deleted).

**Groups per class (the "real" sample size):**
| Class | Groups | Seen in 1 pass / multiple passes | Cable 1 / 2 / 3 | Multi-class groups |
|---|---|---|---|---|
| spaced strand | 81 | 21 / 60 | 42 / 28 / 11 | 34 |
| deposit | 39 | 3 / 36 | 14 / 9 / 16 | 3 |
| broken strand | 31 | 12 / 19 | 12 / 11 / 8 | 14 |
| crushed | 29 | 6 / 23 | 12 / 6 / 11 | 7 |
| long scratch | 24 | 1 / 23 | 7 / 8 / 9 | 2 |
| welded strand | 17 | 0 / 17 | 6 / 7 / 4 | 15 (almost never alone) |
| bent strand | 15 | 5 / 10 | 3 / 8 / 4 | 5 |

**Other measured facts:**
- **Boxes per group are very skewed:** median 15 · P90 36 · max 116. Pass 03 has 1,811 boxes, against 976 / 1,077 for passes 01 / 02, because the two step-1 videos are in pass 03. Box counts therefore overweight a few groups and one pass.
- **Within a pass, consecutive frames are near-duplicates; across passes the same defect looks different** (the cable rotates). Median values, 3,186 consecutive-frame pairs vs 566 cross-pass pairs: SSIM after alignment 0.66 vs 0.33; ORB match ratio 0.20 vs 0.09; position of the box across the cable width (0–1) shifts 0.04 vs 0.31.
- **Passes add information:** 130 / 193 groups appear in all 3 passes. 34 / 236 pairs are clearly visible in one pass and barely or not visible in another. 13 pairs are visible in only one video.
- **Cable 2 differs strongly:** median sharpness inside the cable band 524, against 6,547 (cable 1) and 12,525 (cable 3). Between passes the image conditions are similar.
- **Grouping by buffer instead of shared frames merges almost everything:** clusters at buffer 0 / 3 / 6 / 9 / 15 / 30 frames = 114 / 105 / 90 / 68 / 41 / 8. At buffer 30 the largest cluster holds 31 % of the groups.

**Split simulations already run (no model, labels only; seed 20261029):**
| Option | Groups in evaluation side | bent · broken · crushed · deposit · long sc. · spaced · welded | Training boxes lost to ±15 buffer | Shared frames train ↔ eval |
|---|---|---|---|---|
| Holdout 20 % of clusters | 39 (878 boxes) | 3 · 7 · 6 · 7 · 6 · 16 · 3 | 227 (+ 548 clean frames) | 0 |
| 5-fold by cluster over **all 193 groups**, per fold | 38–39 | 3 · 6–7 · 5–6 · 7–8 · 4–5 · 16–17 · 3–4 | 204–254 | 0 |
| 5-fold pooled (each group scored once) | 193 | 15 · 31 · 29 · 39 · 24 · 81 · 17 → 95 % CI half-width at recall 0.7 ≈ ±0.21 · 0.15 · 0.16 · 0.14 · 0.17 · 0.10 · 0.20 | — | — |
| Leave one cable out (cable 1 / 2 / 3) | 76 / 66 / 51 | at least 3 / 5 / 4 classes have < 10 groups | 0 | 0 |

- An independent leak check passed for all 9 simulated splits: 0 shared groups, 0 shared frames, 0 / 114 clusters split, all 158 multi-video groups kept together.
- **Not yet computed:** per-fold numbers for 5-fold on the **remaining 80 % after a holdout**. Our estimate is about 31 groups per fold (an estimate, not measured).

**Pre-registered rules applied to the simulations:**
- **R1:** split unit = shared-frame cluster.
- **R2:** a class with < 10 groups on the evaluation side is "not conclusive per class".
- **R3:** if a holdout leaves ≥ 4 / 7 classes under R2, use k-fold for development, and the holdout reports **totals only**.
- **R4:** leave-one-cable-out only if every class has ≥ 10 groups on that cable.

Result: R2 hit 6 / 7 classes for the 20 % holdout, so R3 applies: 5-fold for development, holdout totals only. R4 failed.

**How scores will be computed (already decided, for context only):**
- Matching is per frame, per class, 1-to-1, at IoU ≥ 0.5.
- Recall is aggregated per (group, class) pair. Precision and false alarms are counted per box / clean frame.
- 95 % CIs come from a bootstrap over clusters, with a 3-state verdict (YES / NO / INCONCLUSIVE).
- Classes with < 30 groups are never used as a gate.
- Results are reported in total and per cable.

**Figures we can attach (public data only):**
- `s5_nhom_theo_lop_cap.png`: groups per class × cable. Shows that 4 / 7 classes have < 30 groups and that cable 3 has few spaced strands.
- `s7_vung_dem.png`: number of clusters vs buffer size. Shows why we group by shared frame and not by buffer.
- `s4_trong_vs_giua_luot.png`: similarity within a pass vs across passes. Shows that consecutive frames are near-duplicates and passes differ.
- `vi_du_C2_040_00_3_luot.png`: one defect in its 3 passes. Shows the appearance change caused by cable rotation.

### 1.3 Vấn đề — The problem
**What we must decide:** the exact split procedure (draft below, option A in 1.4), before writing the code that produces and locks it.

**What we are unsure about:**
1. **Is a locked Hydro holdout worth its cost?** With 20 % of clusters, 6 / 7 classes have only 3–7 groups in the holdout, so it can only report a total. It also removes 20 % of already scarce data from development; the rare classes keep about 12–14 groups. The final acceptance happens on a separate customer test set anyway. We decided earlier to keep a holdout to catch overfitting to the k-fold. We are not sure this is the right trade.
2. **Are shared-frame clusters enough for independence?** Other possible dependencies: defects on the same cable and physically close along it; the same cable session, lighting and sharpness (cable 2); the same defect seen across sides and passes (already handled, because a group is never split). Expert `anomaly_id`s are not proven to be physically independent.
3. **The buffer unit may be wrong.** The buffer "±15 frames" is measured in **original frame indices**. That is ±5 extracted images in 16 videos, but ±15 images in the two step-1 videos. Should the buffer be in images, in original frames, in physical distance along the cable, or removed? The cluster rule already prevents shared frames. The buffer exists only to remove near-duplicate neighbouring frames, and it costs 200–250 training boxes per fold.
4. **Clean frames (no box)** get the role of the nearest group in the same video (by frame index; ties go to the lower index). Is this sound, or should clean frames be split by contiguous segments or by video position? They are needed as negatives, for false alarms per clean frame.
5. **Calibration set inside each fold.** Draft: evaluation = fold k, calibration = fold k+1 (used for model selection, checkpoint and confidence threshold), training = the other 3 folds. Training then sees only 60 % of development data. The alternative, an inner split of 10–15 % from training, makes rare classes even thinner.
6. **Stratification target.** We balance groups per class, (group, class) pairs or cable? Welded strand almost always co-occurs with other classes, so per-class balancing is coupled. Should we also balance cable (cable 2 differs) or pass?
7. **One locked split vs repeated splits.** With about 30–40 groups per fold, the per-class scores of a single 5-fold may depend on the seed. Should we lock one split, or lock several seeds (repeated grouped k-fold) and report the spread?

**What we need:** concrete advice on 1–7, a check of our leak tests, and anything we have not thought of that would make the scores optimistic or unstable.

**Out of scope:**
- the metric definitions (already decided);
- the customer test set and its split;
- model choice;
- whether to merge datasets for training;
- frame thinning (not applied to this dataset).

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn — Options
| Option | Description | Pros | Cons |
|---|---|---|---|
| **A (current draft)** | Holdout ≈ 20 % of clusters, locked now. Chosen by best of 5,000 random draws: per-class balance penalty, ≥ 2 groups per class in holdout, ≥ 10 per class left for development. Holdout scored **once**, at the end, **totals only**. Remaining clusters → 5-fold, greedy class-balanced (best of 1,000 shuffles). Calibration = next fold. ±15 frame buffer. Clean frames follow the nearest group | catches overfitting to the k-fold; one untouched number at the end | rare classes lose 2–3 groups each; holdout is too small per class; training sees 60 % of the remaining 80 % |
| **B** | No Hydro holdout. 5-fold by cluster on all 193 groups, each group scored once (pooled). Calibration by an inner split, or by the next fold. The untouched final check is the customer test set | maximum data for rare classes; simpler | no untouched in-domain number; risk of overfitting to the k-fold over many experiments |
| **C** | Small holdout: the minimum that still has ≥ 2 groups per class (≈ 10 %), plus 5-fold on the rest | compromise between A and B | holdout is even noisier; still costs rare classes |
| **D** | Leave-one-cable-out, only as an extra **stress report** next to A or B, not as the main split | measures cross-cable generalisation (cable 2 is different) | each cable lacks several classes (R4 failed); cannot be the main split |

- **Leaning towards:** A, because the owner decided to keep a holdout. We are **not sure** that A is better than B, given that the acceptance gate is on another dataset. Please argue for the best one with reasons.
- **Please give more detail on:**
  - (1) how to pick the holdout fraction for a dataset of about 114 clusters with 15–81 groups per class;
  - (2) the right buffer unit and size, or whether to drop it;
  - (3) calibration-set design under such small numbers;
  - (4) whether one split or several seeds should be locked.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
**Goal:** choose A / B / C (± D) and the buffer rule from evidence, not opinion, before the split is locked.

**Step 1 — label-only simulation (now, CPU, no model):**
- **Run:** for each option and each buffer rule (none / ±5 images / ±15 original frames / ±15 images), over 20 seeds.
- **Measure:**
  - groups and pairs per class on each side;
  - CI half-width per class;
  - training boxes and clean frames lost;
  - spread of per-class counts across seeds;
  - the 5 leak checks.
- **Leak checks:** (1) no group in two roles; (2) no frame with boxes of two roles; (3) no split cluster; (4) no training frame inside the buffer; (5) every group scored exactly once (in the holdout, or in exactly one fold).
- **Pass criteria (fixed before running):** 0 leaks; every class has ≥ 10 development groups; seed-to-seed spread of per-class evaluation groups ≤ 2.

**Step 2 — leakage-size check (later, reusing the first small model run, GPU already planned):**
- **Run:** train the same model on the same data under 4 splits: random frames · random groups ignoring clusters · clusters · clusters + buffer.
- **Measure:** the score gap between them on the evaluation side.
- **Why:** if "random frames" scores much higher than "clusters", that confirms the leakage is real and justifies the cost of cluster + buffer. If "clusters + buffer" ≈ "clusters", the buffer can be dropped.
- **Pass criteria (fixed before running):** the buffer is kept only if removing it raises the score by more than the 95 % CI of the difference.

**Units:** groups and (group, class) pairs, never images or boxes. Bootstrap over clusters.

**Cost:**
- Step 1: CPU, minutes, no human time.
- Step 2: 4 training runs of a small model, in a GPU slot already planned.

### 1.6 Câu hỏi + khuôn trả lời — Questions
- **Q1.** Holdout or not (A / B / C)? Given 114 clusters, 15–81 groups per class, and a separate customer test set used for acceptance, which do you recommend, and with what holdout fraction? How should a "use once" holdout be protected in practice?
- **Q2.** Is the shared-frame cluster a sufficient unit of independence? What other dependencies (cable, position along the cable, session, side, pass) should constrain the split, and how? Is stratifying by cable (or pass) needed?
- **Q3.** The buffer: keep or drop? If kept, in which unit (extracted images, original frame index, physical distance) and what size? Note the inconsistency: ±15 original frames = ±5 images in 16 videos but ±15 images in 2 videos.
- **Q4.** Clean frames: is "nearest group in the same video" a sound way to assign them, or is there a better rule (contiguous segments, per-video blocks, a separate negative pool)?
- **Q5.** Calibration set: is "next fold" (train 3 / calibrate 1 / evaluate 1) a sound design? Is there a better option with such small classes (nested CV, inner grouped split, calibrating on pooled out-of-fold predictions)? How should the confidence threshold be chosen without leaking?
- **Q6.** Stratification: which target should balancing use (groups per class, (group, class) pairs, or also cable / pass), given that welded strand almost always co-occurs with other classes? Is our search (best of N random or greedy draws, penalty on class deviation) reasonable, or is there a standard method (e.g. iterative stratification for multi-label groups)?
- **Q7.** One locked split or repeated grouped k-fold with several seeds? If repeated, how do we keep "each group scored once" and paired comparisons between models valid?
- **Q8.** Are our 5 leak checks complete? What leak would they miss?
- **Q9.** Is anything in our setup likely to make scores **optimistic** or **unstable** that we have not mentioned?
- **Q10.** What is missing or wrong in the plan in 1.5? What would you do differently?

**Answer each Q in this format:** Position · Reasons · Sources (link, page) · Confidence (high / medium / low). **Mandatory:** point out where we may be wrong. If you are not sure, say so; do not invent sources.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Copilot · Grok · GPT (Andy gửi) | 2026-10-30 | [ALN-CONS-010](ALN-CONS-010_20261030_CONSULTATION_REPORT_CHIA_GOLD_HYDRO.md) — nguyên văn ở `ALN-CONS-009/` |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Soạn phiếu (Andy tin #151), §1 tiếng Anh. Hai điểm mới so với FID-001 v0.1: (1) V0 2026-10-30 — số khung trong tên tệp là số khung gốc; 16 / 18 video lấy cách 3, `C01_A03` / `C01_B03` lấy mọi khung → vùng đệm ±15 khung không đồng nhất (Q3); (2) số theo fold của 5-fold **sau** holdout chưa đo (EXP-010 đo 5-fold trên cả 193 nhóm) |
