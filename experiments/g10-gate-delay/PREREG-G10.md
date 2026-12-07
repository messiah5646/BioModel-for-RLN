# PREREG-G10: does the G6/G8 un-park survive a realistic monitoring delay?

Queue item G10 (rule 9, generated round 226). Written and pushed in round 226, 2026-12-07, **before** any G10 run.
Analysis in a later scheduled run, at least 1 hour after this push (rule 12b). Label: Hypothetical (simulation); Count: sets.

## 1. Question
G6/G8 found gated delivery pays under threshold damage, but the gate read activity with no delay (an ideal sensor).
In practice activity is read at clinic visits or from a sensor with lag. How fast must the readout be?

## 2. Design
- The 64 G5 sets (seed 20261207); threshold damage A_c = 1x and 2x the untreated floor, calibrated with `run_g6.calibrate` (unchanged).
- cd19_depletion 0.2/day and plasma_targeting 0.2/day (the classes where G8's un-park is clearest at 40% of max).
- Gate delay 0 (control), 28 and 91 days: the gate fires on activity measured that many days before each step.
- R4 as G5/G6/G8 (thresholds f x floor, f in {0.2,0.5,0.8,1.0,1.5,3.0}; gating pays if a gate has exposure <= 0.90 and
  damage <= 1.25x continuous). A run that errors counts as R4 holding (gating not shown to pay).

## 3. Decision rule (fixed now), per class
Largest delay at which R4 holds in < 90% of calibrated sets under at least one threshold form:
- 91 d -> ledger: gating can work on quarterly-visit readouts.
- 28 d -> it needs about monthly or faster readouts.
- 0 d only -> it needs a real-time (sensor / closed-loop) readout.

## 4. Positive control
Delay 0 must reproduce G8: R4 holds cd19 22/64 (1x), 6/64 (2x); plasma 34/64 (1x), 7/64 (2x). Otherwise INVALID.

## 5. Trivial baseline
Continuous delivery (exposure 1.0) is the reference in every R4 comparison.

## 6. What this cannot tell
Which damage form is true for human LN (untestable on open data, round 219); real assay noise (the readout here is exact, only late).
