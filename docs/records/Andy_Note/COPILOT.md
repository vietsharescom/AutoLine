Evaluation and Recommendations: AutoLine Scratch Analysis

Report #2508 | Hydro and LineVue

1. Overall Assessment

Andy, Report #2508 provides a solid foundation for understanding Scratch characteristics.

However, it reveals an important distinction:

AutoLine has promising capabilities for identifying Scratch morphology, but it has not yet demonstrated sufficient capability to determine whether a Scratch is actually a rejectable defect.

Area	Assessment	Comments
Hydro	Good	Strong morphological features identified
LineVue	Good	22 features already evaluated
Structure Tensor	Promising	Useful for morphological identification, not yet for defect decisions
Depth estimation	Low priority	Previous experiments were unsuccessful
Statistical analysis	Good	Median, percentiles, SD, confidence intervals available
Probability analysis	Needs improvement	Combined probability model not yet established
Scratch vs. defect classification	Insufficient	Best AUC approximately 0.71
Cross-system validation	Not established	Hydro findings must be independently validated on LineVue

My main recommendation: Do not add many more features without first determining which features provide genuinely new information.

2. Hydro Analysis
2.1 Scratch Orientation Relative to Fiber Direction

AUC = 0.97

This is the most promising finding in Hydro.

The underlying hypothesis is:

Scratches tend to cross fiber directions.
Fiber gaps and fiber edges tend to follow the fiber direction.

This feature has excellent potential for distinguishing Scratch from normal fiber structures.

Recommendation

Prioritize testing this feature on LineVue.

However:

Evaluate each cable independently.
Use angular measurements modulo 180°.
Avoid data leakage between training and testing.
Validate using independently confirmed Scratch samples.

Do not assume that Hydro's AUC of 0.97 will transfer directly to LineVue.

2.2 Roughness and Edge Energy

Both achieved AUC = 0.89 in Hydro.

These are strong candidates.

However, they may measure overlapping surface characteristics.

I recommend calculating:

Pearson correlation.
Spearman correlation.
Mutual Information.

The objective is to identify features that provide additional discriminatory information rather than simply increasing the number of measurements.

2.3 Structure Tensor

Existing results:

Feature	AUC
Tensor orientation difference	0.80
Tensor coherence	0.60

Coherence varies considerably between cable types.

I agree that a universal coherence threshold should not be used for Hydro.

Additional feature to investigate

Tensor Orientation Difference

Measure the angular difference between:

The dominant structure direction inside the Scratch.
The dominant fiber direction in the surrounding background.

This may provide more useful information than measuring coherence alone.

3. LineVue Analysis

This is the most important area for further development because distinguishing GOOD from ANOMALY remains difficult.

3.1 Three Most Promising Features
Feature	Different from background	Scratch vs. ABR/DEP	Defect vs. Acceptable
Edge Energy	94%	0.69 / 0.63	0.71
Roughness	94%	0.70 / 0.65	0.70
Tensor Coherence	Not evaluated	0.72 / 0.78	0.44

My interpretation:

Edge Energy and Roughness are useful for identifying regions with different surface structures.
Tensor Coherence has potential for distinguishing Scratch from other abnormal structures.
None of these features is sufficiently strong for reliably determining whether a Scratch is rejectable.

Important: An AUC of 0.71 does not mean 71% classification accuracy. AUC measures ranking and discrimination capability, not the percentage of correct predictions.

3.2 An Important Statistical Issue

Several LineVue features have median values equal to zero:

Bright pixel ratio.
Current brightness measurement.
Mean ΔL*.

This may indicate highly skewed distributions or a large concentration of zero values.

I recommend adding:

Statistical Feature	Purpose
Zero-value ratio	Identify features dominated by zeros
Skewness	Measure distribution asymmetry
Kurtosis	Identify heavy tails
Histogram	Visualize distribution
ECDF	Compare cumulative distributions
P95 / P99	Capture extreme feature values

Two groups can have identical medians but significantly different upper percentiles.

Therefore, Median alone is insufficient.

4. Recommended Additional Features

I would prioritize the following features:

Priority	Feature	Expected Value	Recommendation
1	Scratch angle relative to fiber	Very high	Must test
2	Temporal Stability	Very high	Must test
3	Gabor Directional Response	High	Recommended
4	Continuity	Medium-high	Recommended
5	Tensor Orientation Difference	High	Recommended
6	Width Profile	Medium	Later
7	Depth Proxy	Low	Deprioritize
8	Additional Roughness metrics	Uncertain	Check correlation first
4.1 Temporal Stability: A Major Opportunity for LineVue

This is particularly valuable because LineVue uses video frames.

The hypothesis:

A real Scratch remains relatively stable on the material surface.
Reflections may change with lighting and viewing angles.
Dust may move.
Noise may appear intermittently.

Recommended measurements:

Position Stability.
Orientation Stability.
Intensity Stability.
Persistence Ratio.
Frame-to-frame Correlation.

Important: Images must first be registered to compensate for cable movement. Otherwise, genuine scratches may incorrectly appear unstable.

4.2 Gabor Directional Response

Gabor filtering is worth investigating because scratches often have thin, elongated structures.

Measure:

Directional response.
Dominant response orientation.
Directional energy concentration.
Difference between Scratch orientation and fiber orientation.

I particularly recommend combining Gabor measurements with fiber orientation rather than using Gabor independently.

4.3 Continuity

Scratch structures may be thin and fragmented.

Recommended measurements:

Longest Path.
Continuity Ratio.
Gap Length P50/P90.
Fragmentation Ratio.

This is especially relevant to cases such as C2_066_01.

5. The Most Important Missing Concept: Scratch Fingerprint

I recommend moving from individual feature analysis toward combined morphological identification.

For example:

Feature	Scratch A	Scratch B
Fiber orientation difference	High	Low
Tensor coherence	High	High
Edge Energy	High	Medium
Roughness	High	Low
Continuity	High	Low
Temporal Stability	High	High

Both samples may be identified as Scratch, but their morphological characteristics differ.

I propose developing:

Scratch Fingerprint = Orientation + Tensor + Edge + Texture + Continuity + Temporal

Then evaluate simple machine-learning models:

Logistic Regression.
Random Forest.
Gradient Boosting.

The objective is not immediate AI deployment.

It is to determine which combination of features genuinely improves Scratch recognition.

6. Probability and Statistical Analysis

The current report already includes AUC, Cohen's d, confidence intervals and distribution statistics.

I recommend extending it in three areas.

6.1 Probability of Scratch

Develop:

P(Scratch | Features)

Possible classes:

Scratch.
Abrasion.
Deposit.
Other.
6.2 Probability of Defect

Develop a separate model:

P(Anomaly | Scratch Features)

This is a different classification problem.

Ground Truth must come from independently confirmed labels, not labels generated by the same algorithm being evaluated.

6.3 Decision Threshold Analysis

Add a threshold evaluation table:

Threshold	Recall	Precision	False Positive
T1	Measured	Measured	Measured
T2	Measured	Measured	Measured
T3	Measured	Measured	Measured

Do not introduce production thresholds until the data and business costs of false positives and false negatives are understood.

7. Recommended Execution Plan

I do not recommend immediately rerunning all 3,992 detected scratches.

Use the following sequence:

Stage	Activity	Objective
0	Audit existing code and data	Verify Report #2508
1	Scratch angle relative to fiber	Validate Hydro's AUC 0.97 hypothesis on LineVue
2	Temporal Stability	Distinguish real scratches from reflections
3	Gabor + Continuity	Improve morphological identification
4	Correlation + Feature Selection	Remove redundant features
5	Multivariate Analysis	Identify the best feature combination
6	Independent Validation	Evaluate generalization
7	Final Report	Decide whether REF-018 should be upgraded
8. Instructions for Claude
Plain Text
# AUTOLINE SCRATCH RESEARCH EXTENSION
# BASELINE: REPORT #2508
 
OBJECTIVE:
Extend Scratch recognition research across
Hydro and LineVue using existing data
and experimental results.
 
Do not rerun completed experiments without
a clear technical justification.
 
STAGE 0 - AUDIT
 
Verify Report #2508.
Audit source code, features, datasets
and existing experimental results.
 
Do not modify original results.
 
STAGE 1 - LINE ORIENTATION
 
Investigate:
 
- Scratch orientation.
- Fiber orientation.
- Orientation difference.
- Angular distribution.
- Per-cable AUC.
 
Validate the Hydro AUC 0.97 hypothesis
on LineVue.
 
STAGE 2 - TEMPORAL ANALYSIS
 
Evaluate:
 
- Position stability.
- Orientation stability.
- Intensity stability.
- Persistence ratio.
- Frame correlation.
 
Register images before comparison.
Compensate for cable movement.
 
STAGE 3 - GABOR AND CONTINUITY
 
Measure:
 
- Directional response.
- Orientation response.
- Longest path.
- Continuity ratio.
- Gap distribution.
- Fragmentation.
 
STAGE 4 - STATISTICAL ANALYSIS
 
Add:
 
- Zero-value ratio.
- Skewness.
- Kurtosis.
- Histogram.
- ECDF.
- P95/P99.
- Correlation matrix.
- Mutual information.
 
STAGE 5 - MULTIVARIATE ANALYSIS
 
Evaluate:
 
- Logistic Regression.
- Random Forest.
- Gradient Boosting.
 
Keep two objectives separate:
 
A. Scratch identification.
B. Scratch defect classification.
 
Prevent data leakage.
 
Split training and testing by scratch
and cable according to the validation objective.
 
STAGE 6 - VALIDATION
 
Report:
 
- ROC AUC.
- PR AUC.
- Precision.
- Recall.
- F1.
- Confusion Matrix.
- Confidence Interval.
- Probability Calibration.
 
FINAL REPORT:
 
1. Existing vs New Features.
2. Hydro vs LineVue.
3. Per-cable Results.
4. Feature Correlation.
5. Feature Importance.
6. Scratch Fingerprint.
7. GOOD vs ANOMALY.
8. Recommended REF-018 Changes.
 
CONSTRAINTS:
 
- Do not modify Ground Truth.
- Do not modify production code.
- Do not change thresholds.
- Do not commit.
- Do not generate synthetic data.
- Do not draw conclusions from AUC alone.
 
After each stage, report findings,
evaluate results and recommend
the next step.
9. Final Recommendations

Andy, if I were deciding the next research priorities for AutoLine, my decisions would be:

Research Area	Decision
2D Depth Estimation	Stop prioritizing
Tensor Coherence	Retain
Scratch vs. Fiber Orientation	Priority 1
Temporal Stability	Priority 2
Gabor Filtering	Priority 3
Continuity	Priority 4
Combined Probability Model	After new features are evaluated
One Strategic Principle

AutoLine must develop two independent capabilities:

1. Scratch Recognition

Identify whether an observed structure is genuinely a Scratch.

2. Scratch Defect Classification

Determine whether that Scratch is rejectable or acceptable.

Report #2508 demonstrates promising foundations for the first capability.

The second capability remains an open research problem.

My final decision: Do not upgrade production or REF-018 yet. Complete the Orientation and Temporal Stability experiments first, evaluate their contribution independently, and then decide whether a production upgrade is justified.