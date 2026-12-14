# RESULT-BQ28 (round 368, 2026-12-11 00:53 UTC): INCONCLUSIVE, no ceiling; the slope points the other way (k 40 SRI-4 trials)

New value: the first test of baseline-risk effect modification for LUMEN's drug_effect prior.
Run: foreground 00:53:40. PREREG and script were committed at 23:24:04, 1 h 30 min earlier.

- **Primary (SRI-4, k 40):** attenuation-corrected slope of drug-arm logit on control-arm logit = **1.37** (bootstrap 95% CI 1.04-1.85). Raw OLS slope 1.02; reliability lambda 0.74.
  - CEILING needs the CI upper bound < 1. It is not met.
  - CONSTANT-OR needs a CI that includes 1 and lies within [0.75, 1.25]. It is not met either.
  - **Verdict: INCONCLUSIVE.**
- **Secondary (BICLA, k 26):** corrected slope 1.33 (CI 0.98-14, unstable). The risk-difference vs control-rate slope is near 0 for SRI-4 (-0.03).
- Control-arm response ranges from 3% to 65% across trials.

**What it means (descriptive, not pre-registered):**
- There is no sign of a ceiling. If anything, the corrected slope says the drug's odds ratio is larger in trials with higher placebo response. The pre-registered rule had no category for that direction.
- The raw slope is about 1 (constant OR), and the risk-difference slope is flat. So the "above 1" reading rests entirely on the attenuation correction, which assumes the binomial within-trial variance is the only measurement error. Between-trial differences in endpoint handling would break that assumption.
- Treat it as a curiosity (rule 9h), not a finding.

**Decision:** none changes. No control-rate-adjusted prior is queued, because there is no ceiling, and the constant OR is not confirmed either.
Rule 8 entry: "No ceiling effect in 40 SRI-4 trials (corrected slope 1.37, CI 1.04-1.85; raw 1.02). Re-test only with a pre-registered bivariate random-effects model."
Labels: no ceiling, Supported (k 40). The slope above 1 is descriptive and fragile (correction-dependent).
