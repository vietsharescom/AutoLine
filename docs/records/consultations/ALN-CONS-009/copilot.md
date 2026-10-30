Executive Summary

Position: I recommend a modified Option B:

Plain Text
Main development protocol:
Repeated Grouped 5-Fold CV
(on all 193 groups)
 
+
 
One frozen Hydro reference split
(for regression only, not a primary scientific result)
 
+
 
Customer field dataset
(remains the final acceptance gate)

I would not use Option A as the primary scientific evaluation split.

The rare-class counts are simply too small:

Plain Text
bent 15 groups
welded strand 17 groups
long scratch 24 groups
crushed 29 groups

A 20% holdout leaves only:

Plain Text
3–7 evaluation groups/class

which is statistically weak and already triggers your own Rule R3. The data you provided strongly supports "development by grouped CV, customer acceptance by customer test set". The Hydro holdout should serve only as a regression safeguard, not as a major decision-making benchmark.

Q1. Holdout or not?
Position

B (modified)

Use:

Plain Text
193 groups
↓
Repeated grouped 5-fold CV

for development.

Keep a small frozen Hydro regression split only for:

Plain Text
sanity checks
regression tests

not for primary per-class reporting.

Reasons

Your simulations already show:

Plain Text
20% holdout
↓
6/7 classes <10 groups

triggering Rule R3.

Therefore the holdout cannot support meaningful class-level conclusions.

Meanwhile:

Plain Text
Acceptance
=
Customer dataset

already exists separately.

So Hydro does not need to serve two purposes simultaneously.

What may be wrong

If AutoLine eventually runs:

Plain Text
hundreds of experiments

over many months,

a tiny untouched Hydro split is still useful for detecting meta-overfitting.

Therefore:

Plain Text
No Hydro holdout at all

may be too aggressive.

Recommended fraction

If ownership insists on holdout:

Plain Text
5–10%

not:

Plain Text
20%
Confidence

High.

Q2. Are shared-frame clusters sufficient?
Position

Mostly yes.

Shared-frame cluster is currently the best independence unit available.

But I would add:

Plain Text
Stratify by cable.
Reasons

You already proved:

Plain Text
anomaly group

is not enough because:

Plain Text
groups can share frames.

Therefore:

Plain Text
cluster

is the correct split unit.

However:

Plain Text
Cable 2

is visually very different from:

Plain Text
Cable 1
Cable 3
 

(sharpness).

This introduces a second dependency layer.

Recommendation

Split unit:

Plain Text
cluster

Stratification targets:

Plain Text
class
+
cable

not:

Plain Text
pass

because pass diversity should remain inside the same split.

Confidence

High.

Q3. Buffer
Position

Keep it only if Step 2 proves it matters.

Reasons

Your own cluster construction already removes:

Plain Text
shared frames

which is the strongest leak source.

The remaining question is:

Plain Text
near-duplicate neighbors

Your proposed Step 2 is exactly the correct way to answer this.

Buffer unit

Do not use:

Plain Text
original frame index

because:

Plain Text
step-1 videos
step-3 videos

behave differently.

Instead use:

Plain Text
extracted images

or:

Plain Text
physical image count
Recommendation

Test:

Plain Text
Buffer 0
Buffer 5 images
Buffer 15 images

not:

Plain Text
15 original frames
Confidence

High.

Q4. Clean frames
Position

Nearest-group assignment is acceptable but not optimal.

Better approach

Treat clean frames as:

Plain Text
contiguous clean segments

inside a video.

Assign the segment to the same split as surrounding clusters.

Why

Nearest-group assignment can create arbitrary boundaries.

Segments preserve:

Plain Text
background
lighting
cable texture

more naturally.

Confidence

Medium-high.

Q5. Calibration set
Position

Do not use:

Plain Text
Train 3
Calibrate 1
Evaluate 1

as the permanent strategy.

Recommendation

Use:

Plain Text
Train 4
Evaluate 1

and build calibration on:

Plain Text
out-of-fold predictions

from the training folds.

This is a standard way of obtaining thresholds without sacrificing another fold.

Reason

Rare classes are already very small.

Giving away:

Plain Text
20%

of development data for calibration is expensive.

Confidence

High.

Q6. Stratification target
Position

Primary:

Plain Text
(group,class) pairs

Secondary:

Plain Text
cable

Do not stratify by pass.

Reasons

The dataset is multi-label.

Example:

Plain Text
welded strand

almost always co-occurs.

Hence balancing only:

Plain Text
groups/class

creates distortions.

Your search-based method:

Plain Text
best-of-N random draws

is reasonable.

But an iterative multi-label stratification scheme is conceptually closer to the problem.

Confidence

Medium-high.

Q7. One split or repeated seeds?
Position

Repeated grouped k-fold.

Recommendation

Lock:

Plain Text
5 seeds

and report:

Plain Text
mean
95% CI

across seeds.

Reasons

With:

Plain Text
15–39 groups/class

the seed effect will be substantial.

One split is too fragile.

What may be wrong

If reproducibility is the absolute priority:

Plain Text
one frozen split

is simpler.

But statistically weaker.

Confidence

High.

Q8. Are the leak checks sufficient?
Position

Very good, but one leak remains.

Missing leak
Distribution leak

The split may have:

Plain Text
zero frame overlap
zero cluster overlap

and still accidentally place:

Plain Text
all hard examples

on one side.

Therefore add:

Plain Text
Class distribution check
Cable distribution check

to the leak report.

Confidence

Medium-high.

Q9. What could still make results optimistic?
Biggest risk
Multi-view correlation

You correctly keep:

Plain Text
A01
A02
A03

together.

Good.

But there may still be:

Plain Text
neighboring anomaly groups

on the same cable segment.

This has not been measured directly.

Second risk
Cable imbalance

Cable 2 behaves differently.

If folds accidentally under-represent Cable 2:

scores become optimistic.

Confidence

Medium.

Q10. What would I change in the plan?
Step 1

Keep exactly as proposed.

I strongly agree.

The simulation should happen before any split is locked.

Step 2

Also keep.

This is the only scientifically valid way to justify:

Plain Text
cluster
vs
cluster+buffer
Additional Step 1.5

Add:

Plain Text
Neighbor-group dependency study

Measure:

Plain Text
distance along cable
between groups

if possible.

This is the only remaining dependence structure I think has not been investigated.

Final Recommendation

If I were signing off AutoLine today:

Plain Text
Split Unit:
Shared-frame cluster
 
Stratification:
(group,class) pairs
+ cable
 
Development:
Repeated grouped 5-fold CV
 
Calibration:
Out-of-fold predictions
 
Buffer:
Keep only if Step 2 proves benefit
 
Holdout:
5–10% regression set only
not primary evaluation
 
Acceptance:
Customer field dataset only

The strongest evidence in your analysis is that the real statistical sample is neither image nor box, but cluster/group. The biggest remaining uncertainty is not leakage anymore; it is whether the cost of a Hydro holdout is justified when rare classes already have only 15–39 independent groups.