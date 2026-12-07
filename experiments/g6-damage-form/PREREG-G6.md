# PREREG-G6: damage-form sensitivity of the gated-delivery verdict

Queue item RT-20261207-1 (reviewer R-20261207-1). Written and pushed in round 217, 2026-12-07, **before** any G6 run.
Analysis runs in a later scheduled run at least 1 hour after this push (rule 12b). Label: Hypothetical (simulation); Count: sets.

## 1. Question
The gated-delivery verdict (R4: no activity gate gives damage <= 1.25x continuous with exposure <= 0.90 of continuous)
held in 64/64 G5 sets, but only under the core's linear, no-threshold damage term. If LN damage only accrues above an
activity threshold, gating could buy real benefit. Does R4 survive other declared damage forms?

## 2. Sets and code
- The same 64 parameter sets as G5 (`run_g5.draw`, seed 20261207, set 0 = reference). `run_g5.evaluate` unchanged.
- Core switch: `lumen/layers/core_rln.py` `dmg_form` (tests c67d9fd committed first; code ac6dffa; off = bit-identical).

## 3. Damage forms (declared, not fitted)
| form | driver g(A) |
|---|---|
| linear (control) | A (current core) |
| threshold_0.5x / 1x / 2x | max(A - A_c, 0), A_c = 0.5x / 1x / 2x the set's untreated activity_end (the "floor") |
| convex | A^2 |
dD/dt = (dmg_scale * (k_dam*g + k_tox*p0*g*N*leak) + k_prog) * N.
**Calibration:** for each set and non-linear form, dmg_scale is set by log-bisection on [1e-3, 1e6] so untreated
damage_104w matches the linear form within 1%. So forms differ in *when* damage accrues, not in how much accrues untreated.
A set that cannot be calibrated is "uncalibratable" for that form and left out of that form's denominator (reported).
Smoke check before writing this (calibration only, no treatment run): set 0 calibrates under threshold_2x (scale 9.78) and convex (4.53).

## 4. Primary statement
R4 per set per form, exactly as G5 (cd19 at 0.2/day; gate thresholds f x untreated activity_end, f in {0.2,0.5,0.8,1.0,1.5,3.0},
delay 0). Gate thresholds stay tied to the floor, not to A_c. Secondary: R1, R3 shares (report only; no decision).

## 5. Positive control
The linear form must reproduce G5: R4 holds in 64/64. If not, the run is INVALID and no decision is drawn.

## 6. Decision rule (fixed now)
- A form is **testable** if >= 90% of sets (>= 58/64) calibrate. A set that errors counts as R4 not holding.
- If R4 holds in >= 90% of calibrated sets under **every** form (all testable) -> **ROBUST**: gated-delivery parking is
  robust to damage form; ledger, registry and where-this-stands say so.
- If R4 holds in < 90% of calibrated sets under **any testable threshold form** -> **UN-PARK**: gated delivery is un-parked
  as "worth it only if LN damage accrues above an activity threshold"; next queue item = power/count pre-check of whether
  open published LN cohorts (proteinuria category vs long-term eGFR outcome) can tell threshold from linear damage.
- Otherwise (convex < 90% only, or a form untestable) -> **MIXED**: reported as is, no un-park, reviewer note added.

## 7. Trivial baselines
- Linear form = G5 result (64/64 R4).
- "Gate never fires" (exposure ratio 1.0) and "always on" are inside the f grid (f = 0.2 and 3.0 ends); R4 counts a gate
  only if exposure <= 0.90, so a gate that saves nothing cannot pass.

## 8. What this cannot tell
Which damage form is true for human LN. That needs data (the next item in the UN-PARK branch). Simulation only; no clinical meaning.
