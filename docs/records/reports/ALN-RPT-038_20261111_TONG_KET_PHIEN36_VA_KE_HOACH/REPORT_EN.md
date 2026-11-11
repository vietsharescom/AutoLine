# ALN-RPT-038 — Session 36 summary (2026-11-11) and next-step plan
ID: ALN-RPT-038 | Version: v1.0 (EN) | Status: DRAFT — for Andy | Date: 2026-11-11
Vietnamese master: [README.md](README.md). Figures: [figs/](figs/) (chart labels in Vietnamese).

## 1. Summary
1. **No progress on the headline metrics.** B0 box-level P / R / F1 @IoU 0.3 is unchanged: pilot 0.33 / 0.55 / 0.41 · Q4 0.16 / 0.39 / 0.23 · E2 0.35 / 0.37 / 0.36. No variant tried today raised F1 on **every** set.
2. **The technical-characteristics table was applied verbatim to machine output for the first time** (EXP-081; thresholds read from the YAML by row ID). Useful: two flags, "no visible defect" (T2-S15) and "mould / dust" (T2-S16), catch junk boxes with P 0.97 on pilot. But they catch only 23 % of junk boxes and do not fire on L01 / E2.
3. **Largest cause of low precision identified:** the U2 merge takes the **union** of GPT and RF-DETR. GPT-only boxes have P 0.11–0.31 and are the majority; boxes where both agree have P 0.50–0.65 but number only 6–9 (EXP-078). → Next priority is **changing the merge rule**, not adding more characteristics.
4. Corrective action **CA-044:** Andy asked several times for the table to be applied, but no pipeline step read it. EXP-079 v1 also used Claude's own rules and deleted boxes, although the table says "flag only".

![overview](figs/tong_quan.png)

## 2. Work done
| Step | Work | Outcome |
|---|---|---|
| Start | Session start | 1258 tests pass, 2 fail (caused by `Andy1011/`); 3 commits not pushed |
| EXP-079 v3 | Row T2-L1 (p95 contrast < 0.33, read from YAML) on two sets not used for threshold selection | L01: **harmful** (all 5 flagged boxes were correct; F1 0.83 → 0.78) · E2 (RF only): no box flagged |
| QĐ 238 | Stop pixel-rule box filtering; draft B0 acceptance README | EXP-080 v0.1 DRAFT (B0 config locked by sha, gold E3 scored once) |
| Review | Where the table is applied; why merging hurts; pipeline constraints | Pipeline reads none of the table; U2 = union with GPT priority; constraints in §4 |
| CA-044 | Root cause of "why not applied" | Logged |
| QĐ 239 · EXP-081 | Apply table: class suggestion · flags · same-class dense-region merge; no deletion | §3 |

## 3. Results
### 3.1 Boxes — TP / FP / FN · P / R / F1 @IoU 0.3 (pilot = mean of 2 runs)
| Set | Variant | TP | FP | FN | P | R | F1 |
|---|---|---|---|---|---|---|---|
| pilot | B0 | 41.5 | 85.5 | 34.5 | 0.33 | 0.55 | 0.41 |
| pilot | hide boxes with the 2 flags | 41.5 | **73** | 34.5 | **0.36** | 0.55 | **0.44** |
| L01* | B0 | 51 | 12 | 9 | 0.81 | 0.85 | 0.83 |
| L01* | + T2-L1 (EXP-079 v3) | — | — | — | 0.79 | 0.77 | 0.78 |
| L01* | + same-class region merge | — | — | — | 0.75 | 0.68 | 0.71 |
| L01* | hide boxes with the 2 flags | 49 | 12 | 11 | 0.80 | 0.82 | 0.81 |
| E2 (RF only) | B0 | 10 | 19 | 17 | 0.35 | 0.37 | 0.36 |
| E2 (RF only) | hide boxes with the 2 flags | 10 | 18 | 17 | 0.36 | 0.37 | 0.36 |
\* L01 labels were made by a person correcting the machine draft (deleted 10 · reshaped 16 · added only 3), so its scores are biased toward the machine. Independent sets put the machine at F1 0.23–0.41.

### 3.2 Class suggestion from the table (boxes that hit a defect) — F1 per class
| Set | scratch: table · "everything = scratch" | crushed: table · scratch | deposit: table |
|---|---|---|---|
| pilot | **0.77** · 0.65 | **0.54** · 0 | 0.39 |
| L01 | 0.88 · **0.94** | 0.53 · 0 | 0 (3 wrong) |
| E2 | 0.73 · **1.00** | 0 (4 wrong) | 0 (4 wrong) |
Helps only on pilot (which has many crushed boxes). On L01 / E2 the table relabels scratches as crushed / deposit, because its thresholds were measured as **defect vs background**, not **class vs class on machine boxes**.

### 3.3 Flags as junk-box detectors — P · R · F1
| Flag | pilot | L01 | E2 |
|---|---|---|---|
| no visible defect (T2-S15) | **1.00** · 0.13 · 0.23 | did not fire | did not fire |
| mould / dust (T2-S16) | **0.93** · 0.10 · 0.18 | 0 (flagged 2 correct boxes) | 0 |
| both flags | **0.97** · 0.23 · 0.37 | 0 | 0 |

## 4. Key findings
1. **Low precision comes from the merge rule** (union; GPT box kept on overlap).
2. **Only 1 of 84 table rows runs in the pipeline** (T2-G2 long-defect merge at 0.5 strand). That row conflicts with how annotators draw: they split 51 % of pairs with a gap ≤ 0.5 strand.
3. **Table thresholds were measured inside expert boxes (defect vs background).** They separate defects from background (the 2 flags on pilot), but not classes from each other, and not correct boxes from wrong ones.
4. **Pixel-filter rules lose real defects** (EXP-079 v1 / v3, region merge). This direction is stopped by QĐ 238.
5. **Unverified risk:** `gop_u2` iterates only over images present in the GPT output, so RF boxes may be dropped on images where GPT returned nothing.
6. **B0 constraints:** GPT prompt v23, 1 pass · RF score gate 0.3, max 7 boxes / image, IoMin 0.5 · U2 merge · box centre must lie in the cable mask dilated by 8 px · long-defect merge at 0.5 strand · no class, no mask.

## 5. Next-step plan (proposal)
| Order | ID | Task | Error targeted on B0 | Data | Metrics | Effort | Needs Andy |
|---|---|---|---|---|---|---|---|
| **1** | ALN-252 | **EXP-082 new merge rule**, 4 variants: (a) current U2 · (b) RF only · (c) both-agree + RF-only, GPT-only dropped · (d) ranked both → RF → GPT, capped per image. Also check the `gop_u2` risk | FP from GPT-only boxes (60–67 % of deletions) | pilot OOF + Q4 (both have GPT); L01 for reference | TP / FP / FN · P / R / F1 · edits / image · lost defects | ½ day · $0 | README approval or "do it now" |
| 2 | ALN-253 | Long-defect merge matched to annotator practice: gap 0 / 0.25 / 0.5 strand | Box mismatch from merging against T2-13 | pilot + Q4 | P / R / F1 @0.3 and @0.5 | ½ day | README approval |
| 3 | ALN-254 | Wire flags T2-S15 + T2-S16 into `stage1_lo.py` as "sort last" (no deletion); verify on Q4 | Junk boxes on plain background / mould | Q4 + pilot | flag P ≥ 0.9 and 0 lost defects | ½ day | Andy "ok" for production |
| 4 | ALN-255 | Class suggestion measured on machine boxes: default scratch; separate crushed ↔ scratch ↔ deposit using features measured on **machine** boxes | Class-assignment effort (5.8 edits / image on L01) | pilot + Hydro | per-class F1 vs "everything = scratch" | 1 day | README approval |
| 5 | ALN-030 | EXP-080 acceptance on gold E3, **once**, after 1–4 settle the configuration | — | E3, 20 images / 60 defects | P / R / F1 · TP / FP / FN · edits (revised §5) | ½ day | Approve revised §5 + README |
| 6 | ALN-256 | Housekeeping: register 5 orphan tests (EXP-068…072) in AIMS §6; regenerate the standards Excel | — | — | no new check_docs errors | 15 min | — |
GPT variants are not run on E2, because E2 has no GPT output and calling GPT costs money (QĐ 201) — Andy's decision.

## 6. Waiting for Andy
1. Go-ahead for **ALN-252** (new merge rule).
2. Approve revised EXP-080 §5 (P / R / F1 + edits / image).
3. Delete `Andy1011/` (cause of the 2 failing tests) · commit / push (3 earlier commits + all of session 36 not pushed).
4. Carried over: RPT-037 §0.5 · ALN-250 · ALN-251.
