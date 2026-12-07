# PREREG-G5: do the round-208 controllability statements survive the core's parameter uncertainty?

1. **Item / round / date.** G5 (rule 9, generated round 213), 2026-12-07 ~09:40 UTC. Analysis in a later run, >= 1 h after
   this push (rule 12b).
2. **Decision this can change (rule 7):** the `intervention` slot's evidence text in lumen/registry.py (today "one
   operating point") and the parking of gated delivery (r208, r212). If a statement holds in >= 90% of sampled
   parameter sets -> registry text says "holds across 64 sampled parameter sets (Hypothetical)"; 50-90% -> "holds in
   X% of sets"; < 50% -> the statement is marked "operating-point only". If R4 holds in < 50% of sets -> gated delivery is
   un-parked and a C item re-opens the gate/harm study; otherwise it stays parked.
3. **Already seen.** Rounds 208, 210 and 212 at the reference parameters only (make_params): R1 strength ratio 5.73,
   R3 loss of benefit 0.446-0.483, R4 best gate 0.80 exposure for 2.06x damage. No other parameter set has been run.
4. **Data.** None (simulation). Script experiments/g5-robust/run_g5.py, committed with this file; seed 20261207;
   64 parameter sets: set 0 = reference (positive control), sets 1-63 drawn as below.
5. **Parameter sampling (declared, not fitted).** Log-uniform x0.5-x2 on d_B, d_Ps, d_Pl, d_Ab, k_clear, k_dam, k_tox,
   tau_s; uniform long-lived share of antibody production g_l/(g_s+g_l) in [0.3, 0.9] (ref 0.6); s_inf uniform
   [0.15, 0.5] (ref 0.30). The steady-state ties of make_params are kept (s_B = d_B, f_s = d_Ps, f_l = d_Pl,
   g_s + g_l = d_Ab, k_a = k_clear), so B* = Ps* = Pl* = Ab* = A* = 1 in every set.
   Trivial baseline: the untreated arm of the same set (every target and the gate thresholds are relative to it).
6. **Statements and metrics (per set).**
   - R1: at the 10% target (relative to the set's untreated activity in days 364-728), plasma_targeting needs a lower
     minimum strength than cd19_depletion (ratio cd19/plasma > 1; CD19 unreachable while plasma reachable counts as > 1).
     Secondary: ratio >= 2 ("several-fold").
   - R3: for all four classes at max strength, a start at day 364 instead of day 0 loses >= 1/3 of the achievable
     benefit (benefit = 1 - damage_104w / untreated damage_104w).
   - R4: cd19_depletion at 0.2/day; gate thresholds = f x the set's untreated activity_end, f in {0.2, 0.5, 0.8, 1.0,
     1.5, 3.0}, delay 0. R4 holds if NO threshold reaches damage_104w <= 1.25 x continuous while spending <= 0.90 of
     continuous exposure.
7. **Minimum n.** 64 sets; a set whose ODE fails counts as "does not hold". Positive control: set 0 must reproduce
   round 208 (R1 ratio 5.7 +- 0.1, R3 holds, R4 holds); if it does not, the run is INVALID and nothing is changed.
8. **Pass rule.** Per statement: share of sets where it holds -> >= 0.90 "robust"; 0.50-0.90 "holds in X%";
   < 0.50 "operating-point only".
9. **FAIL rule (2b).** Not a forecasting test; no predictive baseline exists. A statement below 0.50 is the FAIL branch
   for that statement (registry text narrowed; R4 below 0.50 un-parks gating).
10. **Secondaries.** R1 ratio >= 2 share; median and 10th-90th percentile of R1 ratio, R3 loss, R4 best excess damage;
    which sampled parameter best separates holding from non-holding sets (Spearman, descriptive only).
11. **Label rule.** All results Hypothetical (simulation on the six-state core, no patient data); counts as 'Count:'.
12. Result written write-once via lumen.provenance to experiments/g5-robust/g5_result.json.
