# PREREG-BQ28 (round 367, 2026-12-10 ~23:28 UTC): does a drug's effect shrink when the placebo arm responds more (a ceiling)?

New value: drug_effect ships one pooled log OR for every new lupus trial, whatever its expected control response. Whether the effect depends on the control rate (baseline-risk effect modification) has never been tested (grep of experiments, docs and the queue for control response / baseline risk: no prior test). Real data (rule 9g); curious (rule 9h).
Decision:
- CEILING (slope < 1) -> queue a time-forward test of a control-rate-adjusted prior.
- CONSTANT-OR (slope consistent with 1) -> the constant log OR is Supported.
- INCONCLUSIVE -> no change.
Disclosure: arm outcomes are in tables known to the project. This relation has not been computed.

**Method (avoids the classic coupling bias):**
- Regress the drug-arm logit on the control-arm logit across trials. Under a constant log OR the slope is 1. A ceiling makes the slope < 1.
- Measurement error in the control logit attenuates the OLS slope. So the slope is corrected by the reliability lambda = (var_obs - mean within-trial var) / var_obs, where the within-trial var of a logit = 1/(np(1-p)) with 0.5 added to the cells. This is a pre-specified method-of-moments correction.
- Data: experiments/lumen-bench/sle/sri4_table.csv (k 40 trials). One arm per trial: the largest n_drug (first listed on a tie); row nearest week 52.
- **Part A (power, from n and the P3 spread, no slope computed):** with k 40 and a corrected-slope SE of about 0.1, power is about 0.85 for a true slope of 0.75. Rule 9(iv) is met.

**Rules (run_bq28.py, written now):**
- Bootstrap over trials (2,000 resamples, seed 1) for the 95% CI of the corrected slope.
- **CEILING** if the upper CI bound is < 1.
- **CONSTANT-OR** if the CI contains 1 and lies within [0.75, 1.25].
- **INCONCLUSIVE** otherwise.
- Secondary (descriptive): uncorrected slope; BICLA table; risk-difference vs control-rate slope; lambda reported.
- Run from 00:35 UTC 2026-12-11.
