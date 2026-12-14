# PREREG-BQ14: does LUMEN's regimen ranking survive mis-scaled drug strengths? (round 309)

**New value:**
- After r308, rankings are LUMEN's only reported output.
- r308 and the CAC arms also show the model's B-cell-depletion effect is much larger than observed. Model 'none'-type gap at s_inf 0.5 is about +0.37 (sens_sinf); LUNAR and BELONG placebo-vs-anti-CD20 gaps are +0.11 and +0.12 (abstracts seen in r298, descriptive).
- Drug strengths per class are uncalibrated and could each be off by up to about 3x, so a ranking ACROSS classes may be an artefact of arbitrary strength scales.
- This is the first test of whether the ranking survives that. Not a repeat: SINF (r304) varied SOC strength, not per-class drug strength.

**Decision line:**
- If ROBUST, the cross-class regimen ranking stays LUMEN's reported output (Hypothetical).
- If FRAGILE, LUMEN stops reporting cross-class rankings too. Only within-class dose-response statements remain (rule 8 entry).
- If PARTIAL, only cells that pass are reported.

**Method (simulation; Hypothetical):**
- 20 draws, seed 20261209. Per draw, each of the 4 classes' maximum strength (run_bq2.MAXS) is multiplied by an independent factor, log-uniform in [1/3, 1].
- Regimens are rebuilt, BQ2 is re-run (64 G5 sets, 3 types, 2 forms, s_inf as in code), and analyse_bq2 rules are applied unchanged.

**Metric:** per base cell (S1/S4/S5 x linear/threshold1x), the share of draws whose rank-1 regimen equals the unperturbed rank-1 (bq2_analysis.json).

**Verdict:**
- ROBUST: >= 0.8 in >= 5/6 cells.
- FRAGILE: < 0.5 in >= 3/6 cells.
- PARTIAL: otherwise.
- Also reported: the share of draws in which the rank-1 regimen's *class combination* is unchanged.

**Timing:** run no earlier than 1 h + 2 min after this commit.
