# ALN-RPT-040 — Meeting update: draft quality since 4 Nov — what improved, why, and next steps
ID: ALN-RPT-040 | Version: v1.0 | Status: DRAFT — for Andy | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 107 / 119 / 131 / 161 / 164 / 250 · previous meeting [ALN-RPT-019](../ALN-RPT-019_20261104_MEETING_JAMES/README.md) §6 · [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md) · [EXP-082](../../../../experiments/ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · [EXP-046](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md)
Owner: Andy Phan | Author: Claude AutoLine | Audience: James (Kinectrics) + project team — English | Figures: [make_figs.py](make_figs.py) → [figs/](figs/) · numbers: [q4_compare.json](q4_compare.json)

## Summary — four points
1. **Same batch, same answer key, better draft.** On batch Q4 (30 images, 55 defects — the batch shown on 4 Nov), the best draft today sends the reviewer **2.6 boxes per image instead of 6.4**, with **precision 0.27 instead of 0.10** and **F1 0.32 instead of 0.16** (IoU 0.3). Recall is unchanged (0.38 vs 0.36).
2. **The gain came from post-processing, not from a new model.** The detector (RF-DETR, Hydro start, trained on the 23 pilot images) is the same as on 4 Nov. Three rule changes did the work: (a) score gate + top-7 + cable-strip filter, (b) merge pieces of one long defect, (c) **"a small box inside a big box is not a duplicate"** (IoU instead of IoMin), and (d) **GPT switched off in Stage 1**.
3. **Proposed draft for Stage 1 / 2 = "RANK 1": RF-DETR only + the new rules.** GPT stays where James's flow puts it — the cold start, before any labels exist.
4. **Open point: does the draft save time?** Counted as actions, the reviewer still deletes and draws about as often as drawing from scratch; the draft wins once drawing a box costs more than ~1.1–1.7 deletions. **Timing by Kinectrics decides this.**

![Q4 before vs after](figs/f1_q4_before_after.png)
*Batch Q4, IoU 0.3. Grey = 4 Nov (ALN-RPT-019 §6). Red = today's current draft B0. Orange / green = new rules with / without GPT. Green with black edge = proposed (RANK 1).*

## 1. Last meeting vs today — same 30 images, same 55 defects
| Draft | Boxes / image | Found @IoU 0.3 | **Precision** | **Recall** | **F1** | Accuracy* | Recall @IoU 0.5 | F1 @IoU 0.5 |
|---|---|---|---|---|---|---|---|---|
| 4 Nov — GPT + RF-DETR merged (U2) | 6.4 | 20 | 0.10 | 0.36 | 0.16 | 0.09 | 0.16 | 0.07 |
| 4 Nov — RF-DETR alone | 5.7 | 22 | 0.13 | 0.40 | 0.20 | 0.11 | 0.25 | 0.12 |
| Today — B0 (GPT + RF, current rules) | 4.5 | 21.3 | 0.16 | 0.39 | 0.23 | 0.13 | 0.15 | 0.09 |
| Today — B3 GPT + RF | 3.7 | 24.7 | 0.23 | **0.45** | 0.30 | 0.18 | **0.21** | 0.14 |
| **Today — RANK 1: B3 RF-only** | **2.6** | 20.7 | **0.27** | 0.38 | **0.32** | **0.19** | 0.20 | **0.17** |
\* Accuracy for detection = TP / (TP + FP + FN) — there is no "true negative" when finding boxes.
*4 Nov rows are the counts printed in ALN-RPT-019 §6 (one RF run); today's rows are the mean of 3 RF seeds (EXP-092). Same images and same answer key, so the comparison is direct; small differences (±1 defect) are within seed noise.*

## 2. Why it improved — one change at a time
![Steps](figs/f2_steps.png)
*Batch Q4, cumulative. Each step keeps the previous ones.*

| Step | Change | Date | F1 @0.3 | Boxes / image | What it fixes |
|---|---|---|---|---|---|
| 0 | 4 Nov draft (GPT ∪ RF, U2) | 4 Nov | 0.16 | 6.4 | — |
| 1 | Score gate 0.3 · top-7 boxes · keep only boxes on the cable strip · merge pieces of one long defect (gap ≤ 0.5 strand) | 4–7 Nov | 0.23 | 4.5 | Boxes off the cable; one defect drawn as 3–4 pieces |
| 2 | **"Inside ≠ duplicate"**: remove overlapping boxes by IoU ≥ 0.5 instead of IoMin ≥ 0.5 | 12 Nov | 0.30 | 3.7 | The old rule kept the big loose box and **deleted the tight box on the defect** (e.g. Q10: all 7 RF boxes dropped in favour of GPT boxes) |
| 3 | **GPT off in Stage 1** | 12 Nov | **0.32** | **2.6** | GPT-only boxes were 2 of 3 boxes in the draft and mostly wrong (precision 0.11–0.31) |

- **Where the loss was:** tracing every defect through the pipeline (EXP-046), RF-DETR's raw output already touches **96–98 % of the defects**; the old rules lost 43–60 % of them before the reviewer saw the draft. The biggest single loss was the IoMin duplicate rule.
- **GPT trade-off:** keeping GPT in Stage 1 (row "B3 GPT + RF") finds 4 more defects on Q4 but adds 27 false boxes and a per-batch API cost.

## 3. Scores on both batches
![Metrics](figs/f3_metrics.png)
*Pilot (23 images, 76 defects; RF scored on images it did not train on) and Q4 (30 images, 55 defects). Mean over RF seeds, IoU 0.3.*

| Batch | Draft | TP | FP | FN | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| Pilot | B0 (current) | 41.5 | 85.5 | 34.5 | 0.26 | 0.33 | **0.55** | 0.41 |
| Pilot | **RANK 1** | 32.0 | **41.0** | 44.0 | 0.27 | **0.44** | 0.42 | 0.43 |
| Q4 | B0 (current) | 21.3 | 112.7 | 33.7 | 0.13 | 0.16 | 0.39 | 0.23 |
| Q4 | **RANK 1** | 20.7 | **55.7** | 34.3 | **0.19** | **0.27** | 0.38 | **0.32** |
RANK 1 has the highest precision on both batches and both IoU thresholds; recall on the pilot batch drops (0.55 → 0.42) — the defects only GPT found.

## 4. What the reviewer sees
![Reviewer view](figs/f5_reviewer_view.png)
*Same four images. Top: current draft (red). Bottom: RANK 1 (green). White = answer key, shown here only for scoring — the reviewer does not see it. Box counts: 8 / 8 / 10 / 14 → 3 / 3 / 1 / 7.*
- Fewer boxes to check; on P12 and Q10 RANK 1 also hits **more** defects (tight boxes kept).
- On P03 and Q23 a defect only GPT found is missing → the reviewer must draw it.

## 5. Reviewer effort
![Effort](figs/f4_effort.png)
*Actions per image, counted (each = 1). Right bar: drawing every defect by hand with no draft.*

| Batch | Draft | Adjust | Delete | Draw | **Total / image** |
|---|---|---|---|---|---|
| Pilot | B0 (current) | 0.59 | 3.13 | 0.91 | 4.63 |
| Pilot | **RANK 1** | 0.30 | 1.48 | 1.61 | **3.39** |
| Pilot | By hand | — | — | 3.30 | 3.30 |
| Q4 | B0 (current) | 0.69 | 3.07 | 0.43 | 4.19 |
| Q4 | **RANK 1** | 0.41 | 1.44 | 0.73 | **2.58** |
| Q4 | By hand | — | — | 1.83 | 1.83 |
- RANK 1 halves deletions and adjusts less, but the reviewer **draws more** (missed defects).
- **Honest reading:** with every action counted as 1, no draft beats drawing by hand yet on Q4. A draft pays off when drawing a box costs more than deleting one: RANK 1 beats hand drawing once a drawn box costs **> 1.05× (pilot) / > 1.7× (Q4)** a deletion. **This ratio has not been measured — CVAT timing in Stage 1 will decide it.**

## 6. Where it sits in James's flow
![Flow](figs/f6_flow.png)
- **Cold start (slide 1):** GPT zero-shot drafts the first batch (no labels yet) → reviewer → labels → train RF-DETR.
- **Good enough? gate:** score on gold.
- **Stage 1 / 2 (slides 2–3):** RF-DETR + B3 rules only; reviewer edits; new labels retrain RF-DETR.

## 7. What did not work (tested since 4 Nov)
| Idea | Result |
|---|---|
| Pixel rules from the defect-characteristics table to filter boxes | Small gain on one batch, lost real defects on another — stopped |
| AI visual review of each box (Claude, same rule set) | Good on 2 small batches (−45 % false boxes), harmful on 2 others (deleted defects on dark strands) — not stable |
| Claude finding defects itself from pixels / by looking | F1 0–0.26 — far below RF-DETR |
| Removing all limits (gate, top-7) | Recall up to 0.96–0.98 but ~100 boxes / image — needs a junk filter first |

## 8. Next steps — proposal
| # | Step | Who | Output |
|---|---|---|---|
| 1 | Decide: Stage 1 draft = RANK 1 (RF-only + B3 rules); GPT for cold start only | Andy + James | Decision |
| 2 | Code change: IoU option in the duplicate rules; Stage 1 runs RF-only | AutoLine | Same numbers as EXP-092 in a test |
| 3 | **One-time acceptance on the blind gold set E3** (20 images, 60 defects; last score 4 Nov: recall 0.52 @0.3, precision 0.24) | AutoLine | Accuracy / P / R / F1 + actions per image |
| 4 | **Time per action in CVAT** (delete vs adjust vs draw) on the next Stage 1 batch | Kinectrics | The ratio that decides whether the draft saves time |
| 5 | Junk filter, then relax gate / top-7 to recover recall (raw output already finds 96–98 %) | AutoLine | Recall toward 0.5–0.6 at the same box count |
| 6 | Drawing rule for long defects (still open from 4 Nov) | Andy + James | Rule in the class standard |
**Questions for James:** is a lower-recall, much cleaner draft acceptable for Stage 1? · can Kinectrics log time per action type in CVAT?

## Limits
Pilot and Q4 have been used in many experiments (numbers may be optimistic) → step 3 is the independent check. Q4 and E3 share recordings with the pilot images (different frames). Pilot answer key misses ~22 % of real defects (EXP-045) → true precision is likely higher. Counts are actions, not seconds.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-12 | Andy: "viết tôi báo cáo cập nhật cho meeting hôm nay so sánh kết quả cuối cùng lần trước, và lần này. Phân tích hiệu quả cải thiện do gì và kế hoạch cải thiện tiếp theo" — English, cùng khung ALN-RPT-019 |
