# ALN-RPT-042 — Meeting key points: from the 4 Nov meeting to today
ID: ALN-RPT-042 | Version: v0.3 | Status: DRAFT — for Andy | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 107 / 119 / 131 / 161 / 164 / 250 · previous meeting [ALN-RPT-019](../ALN-RPT-019_20261104_MEETING_JAMES/README.md) · this meeting [ALN-RPT-040](../ALN-RPT-040_20261112_MEETING_UPDATE/README.md) · [ALN-RPT-041](../ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/README.md) · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md)
Owner: Andy Phan | Author: Claude AutoLine | Audience: James (Kinectrics) + project team — English | Figures: [make_figs.py](make_figs.py) → [figs/](figs/) · numbers copied unchanged from [RPT-041 so_sanh.json](../ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/so_sanh.json)
Yêu cầu: Andy phiên 38 — "viết tôi bài báo cáo những ý chính meeting hôm nay … lần trước khó khăn gì, kết quả cao nhất, đã triển khai kế hoạch thế nào, kết quả lần này, so sánh qua 2 biểu đồ và chỉ số, kết luận đánh giá và đề xuất, giới thiệu từ ngữ đơn giản"

## Introduction — what this is about, in plain words
A person has to look at every cable photo and draw a box around each defect (scratch, crushed strand, deposit …). That is slow and costly. **AutoLine draws the boxes first** (the "draft"); the person only checks it: keeps the good boxes, fixes the ones that are a bit off, deletes the wrong ones, and draws the few the machine missed.

A draft helps only if checking it is quicker than drawing from scratch. So we watch three numbers:
- **Precision** — of the boxes the machine draws, how many are real defects. Low precision = the person deletes a lot of junk.
- **Recall** — of the real defects, how many the machine found. Low recall = the person still draws many boxes.
- **F1** — one number that balances the two.

A box "counts" when it overlaps the person's box enough: **IoU 0.3** (main score for LineVue) and **IoU 0.5** (stricter). We also count **reviewer actions per image** (adjust + delete + draw).

All comparisons below use the **same 30 LineVue images (batch Q4, 55 defects)** shown at the 4 Nov meeting, scored the same way, so the numbers can be compared directly.

## Key points for the meeting
### Key point 1 — What improved since 4 Nov: far fewer bad boxes, so less work for the labeller
**The number AutoLine cares about most is how many bad boxes the labeller must delete.** Each machine box is one of three kinds:
| Kind | What the labeller does | Shown by |
|---|---|---|
| Good box (on a real defect, right size) | glance and keep — almost free | **Precision** = good boxes ÷ all boxes sent |
| **Bad box** (no defect there, or a duplicate piece) | **delete it — pure wasted work** | false positives (FP) |
| Missed defect | draw it by hand | **Recall** = defects found ÷ all defects |

An auto-labelling tool is only worth using if checking the draft is quicker than drawing from scratch. A draft full of bad boxes costs *more* than no draft, so **precision (and the number of deletions per image) is the first number we push**, while keeping recall from falling too far.

**Result on the same 30 images (Q4), IoU 0.3:**
| | 4 Nov best | Today best | Change |
|---|---|---|---|
| Bad boxes (FP), whole batch | 133 | **56** | **−58 %** |
| Deletions per image | 3.86 | **1.44** | **−63 %** |
| All labeller actions per image | 4.87 | **2.59** | **−47 %** |
| Precision | 0.16 | **0.27** | +70 % |

**What we did to cut bad boxes** — same detector (RF-DETR) as on 4 Nov; only the rules after it changed (RPT-040 §2):
1. **Score gate + keep at most 7 boxes per image + keep only boxes on the cable strip** → removes boxes on soil, brackets and bolts.
2. **Join the pieces of one long defect** (gap ≤ half a strand width) → one box instead of 3–4 pieces that each had to be deleted.
3. **"A small box inside a big box is not a duplicate"** (remove overlaps by IoU instead of IoMin) → the old rule kept the loose box and threw away the tight box on the defect.
4. **GPT switched off in Stage 1** → GPT-only boxes were 2 of 3 boxes in the old draft and were mostly wrong (precision 0.11–0.31).

### Key point 2 — Why precision is still only 0.27, and how we will raise it
About **3 of 4 boxes in today's draft are still deleted.** Where they come from (error table on the current GPT + RF draft B0 — EXP-078; labeller's review of deleted boxes — EXP-045):
| Source of bad boxes | Share / evidence |
|---|---|
| **Unknown marks and patches** the class standard does not define — dark dots, dirt, stains, "is it deposit or dust?" | largest group: ~1.0 deletion per image on both batches; dirt / dust / mold = 43 % of the true junk (EXP-045) |
| **Dense scratch areas** — many scratches close together; machine draws many small boxes, labeller draws one large box | Q4: broken-up long scratches = 31 % of all actions |
| Cable edge, gaps between strands, small dots | 0.2–0.7 deletion per image |
| **Answer key is incomplete** — some "bad" boxes are real defects the labeller did not draw | ~22 % of deleted boxes (EXP-045) → true precision is higher than 0.27 |

**Example — dense scratch area.** No written rule says how to box it, and neither GPT nor RF-DETR has a definition to follow:
![Dense area](figs/f3_dense_example.png)
*Batch Q4, current draft B0 (GPT + RF). The labeller (green) drew one long box over each damaged section; the machine drew many short boxes inside it (red). Each red box counts as "bad" and must be deleted, although most sit on real scratches. On Q19: 2 defects in the answer key, 10 machine boxes.*

We measured whether a "dense area" can be told apart from "single scratches" by numbers (scratch density, spacing, direction): **not yet** — all scores ≈ 0.5, because the training names were not reliable (EXP-072). A 40-crop sheet is ready for Andy to mark dense vs single.

**Plan — focus on this problem first:**
1. **Write the rule for dense areas:** when scratches are closer than X strand widths, draw **one area box** (allowed by QĐ 174); otherwise one box per scratch. Andy + James agree X from the 40 marked crops.
2. **Make the machine follow the same rule:** merge its small boxes inside a dense area into one area box (extends the long-defect join rule that already worked: EXP-044).
3. **Define the unknown dark marks** (deposit vs dirt / mold) with a size rule **per dataset** (see key point 3), then filter them.
4. Complete the answer key where it missed real defects, then loosen the gate / top-7 to win back recall.

### Key point 3 — Hydro and LineVue are different cables and surfaces; one rule does not fit both
| | Hydro-Québec (lab) | LineVue (outdoor robot) | Source |
|---|---|---|---|
| Scene | green background, cable horizontal, even lighting | soil / grass / robot frame, cable vertical, sun and shadow | RPT-019 §2 |
| Strand width | ≈ 36 px | ≈ 73 px (D2 cable) — about 2× wider | RPT-019 §2 |
| Clean surface | very even (spread 2–5× narrower) | much more variable | EXP-077 |
| Dark dots on clean surface | 0.33 per strand² — **brownish** (redder) | 0.17 per strand² — **blacker** (darker) | EXP-077 |
| Dark marks outside labelled boxes | median **67 per frame**, mostly dots | median **20 per frame**, **78 % are lines** (strand gaps, cable edge) | EXP-073 |
| Defect classes | all 7 classes; *spaced strand* most common | almost only *long scratch* and *crushed* | RPT-019 §2 |
| How long scratches are boxed | experts box a whole section (35–50 strand widths long); 0.14 marks per strand² | many short marks; 1.6–2.0 marks per strand² | EXP-072 |
| Boxes vs defects | 3,864 boxes = 193 physical defects (same defect filmed many times) | ~2–3 defects per image (Q4 1.8 · E3 3.0) | RPT-019 §3 |

**What this means:** a dark dot is 8 px on both datasets, but the size rule written in strand units calls **30 % of normal Hydro dots "deposit"** and only 9 % on LineVue (EXP-077). So **thresholds must be set per dataset (or in pixels)**, and a model or rule tuned on one dataset cannot simply be reused on the other — this is also why today's LineVue detector does not help on Hydro.

## 1. Last meeting (4 Nov) — where we stood
**Main difficulties**
| # | Difficulty | Evidence (RPT-019) |
|---|---|---|
| 1 | **Too many wrong boxes** — the draft sent ~7 boxes per image, about 3 of 4 wrong. Precision was the bottleneck. | §6, Summary 4 |
| 2 | GPT zero-shot found the large, clear defects but missed thin ones, and **could not name LineVue *crushed*** (0 / 33); about 1 defect in 8 got a different name on each run. | §5 |
| 3 | A Hydro model used directly on LineVue gave **no signal** (P 0.05 · R 0.01) — the detector had to learn from LineVue images. | §4 |
| 4 | **Long defects:** the labeller drew one long box, the machine drew several short pieces → the strict score halved. No written drawing rule yet. | §7 |
| 5 | Data: LineVue gives no defect id; the "good" folder is not clean (9 of 18 "good" images in Q4 had defects); several classes have < 30 defects. | §3, §8 |

**Best results at that time**
| Data | Best draft | Result |
|---|---|---|
| LineVue blind gold E3 (20 images, 60 defects) | GPT + RF-DETR merged | Recall 0.52 @IoU 0.3 · 0.38 @IoU 0.5 · Precision 0.24 → Stage-0 gate **"yes, with limits"** |
| LineVue batch Q4 (30 images, 55 defects) | RF-DETR alone | P 0.16 · R 0.45 · F1 0.23 @IoU 0.3 · 5.3 boxes / image · 4.87 actions / image * |
| Hydro (226 frames with defects) | GPT zero-shot | P 0.42 · R 0.30 · F1 0.35 @IoU 0.5 |
\* Q4 row re-run with the 4 Nov settings and today's scorer (RPT-041), so it matches the "today" numbers below exactly.

## 2. What we did with the 4 Nov plan
| 4 Nov step (RPT-019 §9) | What was done | Status |
|---|---|---|
| 1. Drawing rule for long defects | Machine side: a rule now **joins the pieces of one long defect** (gap ≤ half a strand width; EXP-044 — Q4 actions 5.91 → 4.90 / image). EXP-064: 62 % of Q4 "right place, wrong shape" misses are such broken-up pieces. The written rule for the labeller is not agreed yet. | **Partly done** |
| 2. Stage 1 tool in CVAT (draft + action log) | Built and tested on a 10-image trial batch (CVAT task 54, 69 draft boxes): 6 / 7 checks passed; the log counts adjust / delete / draw and time (1.97 min / image; log vs CVAT time −5.7 %). | **Done (trial)** |
| 3. Machine fills the class and the mask | Class: no method was reliably better than a simple baseline on the blind set (EXP-029 inconclusive; main error *crushed* ↔ *long scratch*). Mask: SAM 3 tends to cover the whole strand band, not the thin scratch (EXP-030). → Draft stays **box only**; the reviewer picks the class. | **Tested, not ready** |
| 4. Automation levels L1 → L3 by class | Still at **L1** (machine boxes, person checks everything). | Not started |
| 5. Time measurement on real batches (Kinectrics) | Not done yet — this is the open question that decides the value of the draft. | **Waiting** |

**Extra work on difficulty 1 (wrong boxes)** — most of the effort since 4 Nov:
| Tried | Result |
|---|---|
| **Rules after the detector** (score gate + top-7 boxes · keep only boxes on the cable · join pieces of long defects · "a small box inside a big box is not a duplicate" · GPT off in Stage 1) | **Worked** — this is today's best draft (§3) |
| Training the detector again (4 tries, more labels / cleaner labels) | Did not beat the 4 Nov model — model kept |
| Pixel rules from the defect-characteristics table | Helped one batch, lost real defects on another — stopped |
| AI (Claude) looking at each box or at the image | Unstable: good on 2 small batches, harmful on others; F1 0–0.26 when finding defects alone — stopped |

## 3. Today's best result
**Draft "Rank 1" = RF-DETR (same model as 4 Nov) + the new rules, without GPT.** Batch Q4, mean of 3 detector seeds:
- **2.6 boxes per image** (was 5.3) — real defects are 1.8 per image.
- Precision **0.27** · Recall 0.38 · F1 **0.32** @IoU 0.3.
- Reviewer actions **2.59 per image** (was 4.87); deletions 3.86 → 1.44.
- On the pilot batch (23 images, 76 defects) Rank 1 also has the highest precision (0.44) and the fewest actions (3.39 vs 4.63 for the current draft) — RPT-039.

## 4. Comparison — 4 Nov best vs today best
![P R F1](figs/f1_chi_so.png)
*Same 30 images, same answer key, same scorer. Orange = best draft at the 4 Nov meeting · blue = best draft today. Higher = better.*

![Reviewer work](figs/f2_cong.png)
*Left: reviewer actions per image, each action counted as 1 (orange = adjust · red = delete · blue = draw). Bottom bar = drawing every defect by hand. Right: boxes the reviewer receives per image; dashed line = real defects per image.*

**What "draw by hand = 1.83" means.** With no machine draft, the labeller must draw every defect: batch Q4 has **55 defects in 30 images → 55 ÷ 30 = 1.83 boxes to draw per image** (1 box = 1 action).
- Counted as actions, today's draft (2.59) is still above drawing by hand (1.83).
- But actions do not take the same time: **deleting** a box is a click; **drawing** a box means placing four edges tightly around the defect.
- If delete and adjust cost 1 unit and drawing costs *d* units: draft = 0.41 + 1.44 + 0.73·*d*, by hand = 1.83·*d* → equal at ***d* ≈ 1.7**.
- **So the draft saves time when drawing one box takes more than about 1.7× the time of deleting one.** This ratio has not been measured yet — Kinectrics timing in CVAT will decide (proposal 3).

| Batch Q4 | 4 Nov best | **Today best** | Change |
|---|---|---|---|
| Boxes / image | 5.3 | **2.6** | −52 % |
| Precision @IoU 0.3 | 0.16 | **0.27** | +0.11 (+70 %) |
| Recall @IoU 0.3 | **0.45** | 0.38 | −0.07 |
| F1 @IoU 0.3 | 0.23 | **0.32** | +0.09 (+38 %) |
| Precision @IoU 0.5 | 0.09 | **0.14** | +0.05 |
| Recall @IoU 0.5 | **0.27** | 0.20 | −0.07 |
| F1 @IoU 0.5 | 0.14 | **0.17** | +0.03 |
| Actions / image (adjust · delete · draw) | 4.87 (0.59 · 3.86 · 0.42) | **2.59** (0.41 · 1.44 · 0.73) | −47 % |
| Draw by hand, no draft | 1.83 | 1.83 | — |

**Hydro:** no improvement yet. The best Hydro result is still GPT zero-shot (F1 0.35 @IoU 0.5). Today's detector was trained on LineVue and gives almost no boxes on Hydro; the 5-frame test today (F1 0.13) is too small to judge (RPT-041).

## 5. Conclusion and assessment
1. **The draft is much cleaner.** Same model, new rules: half the boxes, precision +70 %, F1 +38 %, reviewer actions almost halved. Difficulty 1 from 4 Nov (too many wrong boxes) is clearly reduced.
2. **The gain came from the rules after the model, not from a new model.** Re-training did not help; the raw detector output already touches 96–98 % of the defects — most were lost in the old post-processing (RPT-040 §2).
3. **The price is recall.** The new draft finds fewer defects (0.45 → 0.38); the reviewer draws a few more boxes (0.42 → 0.73 per image).
4. **Time saving is not proven yet.** Counted as actions, the draft (2.59) is still above drawing by hand (1.83). The draft wins only if drawing one box takes more than about **1.7×** the time of deleting one. This ratio must be measured in CVAT.
5. **Class names and masks are still done by the person** (automation level L1). Hydro has not improved since 4 Nov.
6. **Confidence:** pilot and Q4 have been used in many experiments, so these numbers may be optimistic. The blind gold set E3 has not been scored with the new draft yet.

## 6. Proposals
| # | Proposal | Who | Result expected |
|---|---|---|---|
| 1 | Use **Rank 1** (RF-DETR + new rules) as the Stage 1 draft; keep GPT for the cold start only (first batch, before any labels exist) | Andy + James decide | Decision |
| 2 | **One-time check on the blind gold set E3** with Rank 1 | AutoLine | P / R / F1 + actions per image on data never used for tuning |
| 3 | **Measure time per action in CVAT** (delete vs adjust vs draw) on the next Stage 1 batch | Kinectrics | The ratio that says whether the draft saves time |
| 4 | Add a junk filter, then loosen the limits (score gate, top-7) to win back recall | AutoLine | Recall toward 0.5–0.6 at about the same box count |
| 5 | Agree the drawing rule for long defects (one long box vs one per piece) | Andy + James | Rule in the class standard; fair scoring |
| 6 | Hydro: run the Hydro-trained detector on Hydro frames it has not seen | AutoLine | A fair Hydro comparison with GPT zero-shot |

**Questions for James:** Is a cleaner draft with somewhat lower recall acceptable for Stage 1? Can Kinectrics log time per action type in CVAT?

## Limits
Counts are actions, not seconds. Q4 and E3 share recordings with the pilot images (different frames). The pilot answer key misses about 22 % of real defects (EXP-045), so true precision is likely higher. The 4 Nov rows in RPT-040 §1 come from the 4 Nov report counts (one run); this report uses the RPT-041 re-run (same settings, today's scorer, 3 seeds), so a few values differ slightly (e.g. RF-DETR alone F1 0.20 vs 0.23).

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-12 | Andy "drawn box định nghĩa 1.83 là gì" → "tiếng anh": thêm đoạn định nghĩa draw by hand 1,83 = 55 vết / 30 ảnh + ngưỡng hoà vốn d ≈ 1,7 dưới hình f2 · Word `ALN-RPT-042_MEETING_Y_CHINH_EN_v0.3.docx` (bản cũ đang mở trong Word) |
| v0.2 | 2026-11-12 | Andy phiên 38: thêm "Key points" — (1) cải thiện = giảm box xấu, chỉ số precision / xoá / ảnh, đã làm gì · (2) vì sao P 0,27 + kế hoạch, ví dụ vùng xước dày đặc (hình f3 cắt từ EXP-078) · (3) Hydro ↔ LineVue khác bề mặt, chấm đen, thống kê lỗi (EXP-072 / 073 / 077, RPT-019) |
| v0.1 | 2026-11-12 | Andy phiên 38: báo cáo ý chính meeting — khó khăn + kết quả cao nhất 4/11 (RPT-019) · triển khai kế hoạch §9 · kết quả hôm nay (RPT-039 / 040 / 041) · 2 biểu đồ + bảng · kết luận · đề xuất · giới thiệu lời đơn giản. English (khán giả meeting James, như RPT-019 / 040 / 041) |
