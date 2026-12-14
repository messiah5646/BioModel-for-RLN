# PREREG-G8: does the G6 un-park hold beyond CD19 depletion?

Queue item G8 (rule 9, generated round 221). Written and pushed in round 221, 2026-12-07, **before** any G8 run.
Analysis in a later scheduled run, at least 1 hour after this push (rule 12b). Label: Hypothetical (simulation); Count: sets.

## 1. Question
G6 (round 218) un-parked gated delivery under threshold damage, but R4 was computed only for cd19_depletion at 0.2/day.
The registry and ledger say "gated delivery". Does the result hold for the other three effector classes?

## 2. Sets, code, forms
- The 64 G5 sets (`run_g5.draw`, seed 20261207). Damage forms: linear (control), threshold A_c = 1x and 2x the set's untreated
  activity_end, calibrated with `run_g6.calibrate` unchanged (untreated 104-week damage matches linear within 1%).
  The 0.5x and convex forms are left out: G6 showed 0.5x behaves like linear (63/64) and the decision rule concerns threshold forms.
- Classes and strengths (40% of each class's max, as cd19 0.2 of 0.5): cd19_depletion 0.2, plasma_targeting 0.2,
  activation_block 0.4, antibody_clearance 0.2.
- R4 per class exactly as G5/G6: continuous vs gated at thresholds f x floor, f in {0.2,0.5,0.8,1.0,1.5,3.0}, delay 0;
  R4 holds if no gate has damage <= 1.25x continuous with exposure <= 0.90.

## 3. Positive control
cd19_depletion must reproduce G6: R4 64/64 linear, 22/64 threshold_1x, 6/64 threshold_2x. Otherwise INVALID, no decision.

## 4. Decision rule (fixed now)
For each of plasma_targeting, activation_block, antibody_clearance: the un-park holds for that class if R4 holds in < 90% of
calibrated sets under at least one threshold form.
- No other class -> **NARROW**: registry/ledger say "CD19-directed gated delivery only".
- Every other class -> **GENERAL**: wording "gated delivery" stays.
- Some -> **NAMED**: registry/ledger name the classes.
A set that errors counts as R4 holding = False for that class (as G5/G6). Linear-form shares are reported only.

## 5. Trivial baseline
Linear form = the r208/G5 result (R4 holds) for each class; a class whose linear R4 share is < 90% is reported as a deviation
from r208's gate study, not used in the decision.

## 6. What this cannot tell
Which damage form is true for human LN (untestable on open data, round 219). Strength is one declared level per class.
