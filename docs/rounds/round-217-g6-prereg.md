# Round 217: G6 pre-registered (does the gated-delivery verdict survive other damage forms?)

2026-12-07, scheduled run 14:24 UTC. Queue item RT-20261207-1 (reviewer route). **No outcome data seen this round.**

## Decision at stake
Gated delivery is PARKED, but only under the core's linear, no-threshold damage term. If R4 fails under a threshold
damage form, gated delivery is un-parked as "worth it only if LN damage accrues above an activity threshold", and the
next item becomes a power/count pre-check of open LN cohorts. If it holds under every form, the parking is robust to damage form.

## Done this round
- Tests first (c67d9fd): `tests/test_damage_form.py`, 8 tests. Off (no key or 'linear') is bit-identical to the old rhs;
  make_params gains no keys; threshold gives zero activity damage below A_c; convex scales with A^2; scale touches only the
  activity terms; unknown forms refused; D stays monotone.
- Switch (ac6dffa): `lumen/layers/core_rln.py` `dmg_form` in {linear, threshold, convex}, `dmg_Ac`, `dmg_scale`.
  188/188 tests pass. V4-CODE-MD5 row v4.17.
- PREREG (f62f06d, 14:29 UTC): `experiments/g6-damage-form/PREREG-G6.md` + `run_g6.py`. Same 64 G5 sets; forms linear
  (control), threshold A_c = 0.5x/1x/2x floor, convex; dmg_scale calibrated per set so untreated 104-week damage matches
  linear within 1%. Positive control: linear must reproduce G5 R4 64/64. Decision rule fixed (ROBUST / UN-PARK / MIXED).
- Calibration smoke check only (set 0; no treatment run): threshold_2x scale 9.78, convex 4.53.

## Evidence labels
- Switch is bit-identical when off: **Established** (test, n = 20 random states + full suite 188).
- Everything about G6 outcomes: **not yet run**.

## Next
Analysis in a later run, at or after 15:30 UTC (rule 12b): `python experiments/g6-damage-form/run_g6.py`.
