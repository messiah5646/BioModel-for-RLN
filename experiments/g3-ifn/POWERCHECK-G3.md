# G3 step 1: count + power pre-check (written before any stratum size is collected)

Round 196, 2026-12-04. Item G3 (Generated 2026-12-03). No stratified OUTCOMES are read in this step.

**Decision this can change:** patient_state status in lumen/registry.py. If power >= 0.8 -> PREREG (12b) the
interaction test (later run); a PASS there would ship drug_effect.ifn_stratified as patient_state's consumer.
If power < 0.8 -> patient_state becomes `failed` ("no open stratified data to give the set point a consumer",
Count: strata found); reopen_if unchanged.

**Analyst knowledge disclosed up front:** the analyst (a language model) already knows the published headline
that anifrolumab's benefit looked smaller in IFNGS-low patients (MUSE/TULIP). Any later test would therefore be
"12b-timed; analyst knew headline results", like G2.

## Inclusion (records counted)
Randomised, placebo-controlled SLE or LN trial; open publication (PubMed/PMC abstract or full text) or registry
record; reports, for a binary response endpoint, the number of patients per arm WITHIN an interferon-signature
stratum (high and low, any validated IFN gene signature). Only stratum SIZES are extracted here.
Trials whose low stratum has < 10 patients in total contribute (noted) but barely change power.

## Power model (fixed now)
- Per trial, all active arms pooled vs placebo (this INFLATES n, so the result is an UPPER bound on power;
  a real PREREG would have to pick one dose).
- Truth: placebo response 0.35 in both strata (typical SRI-4/BICLA control rate); log OR drug vs placebo
  = log(1.8) in IFN-high, log(0.9) in IFN-low -> interaction ratio 2.0 (log 0.693).
- Between-trial sd of the interaction: tau = 0.2 (primary); tau = 0 (sensitivity).
- Test: per-trial interaction estimate = logOR_high - logOR_low (0.5 continuity correction when a cell is 0),
  pooled by DerSimonian-Laird random effects, two-sided alpha 0.05. 5000 simulations, seed 20261204.
- Pass rule: primary power >= 0.80 -> write PREREG-G3 (12b). Otherwise patient_state -> failed.
- Also reported: power for ratio 3 (descriptive, does not decide).
