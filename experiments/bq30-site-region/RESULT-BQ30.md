# RESULT-BQ30 (round 373, 2026-12-11 05:23 UTC): SMALLER-IN-US on the primary (k 40 SRI-4); BICLA does not replicate

New value: the first test of region in this project.
Run: foreground at 05:23:27, 1 h 29 min after the PREREG (03:54:07).

- **Primary (SRI-4, k 40):** OR for an all-US vs no-US trial = **0.52** (95% CI 0.30-0.90), p 0.019. Predicted OR at no US sites is 1.68. tau2 0.034.
  - **Verdict: SMALLER-IN-US.**
- **Secondary (BICLA, k 26, US share 0.09-1.0):** OR 1.00 (CI 0.40-2.52), p 0.99. INCONCLUSIVE, so there is no replication.

**Fragility checks (post hoc, descriptive):**
- Leave-one-out: the OR ranges 0.48-0.63, and p ranges 0.012-0.085. In 1 of 40 drops, p exceeds 0.05.
- Excluding the 3 all-US trials: OR 0.46, p 0.028.

**Reading:**
- In SRI-4 trials with more US sites, drugs beat placebo by less, roughly halving the odds ratio from no US sites to all.
- But:
  - the BICLA secondary shows nothing;
  - the analysis is ecological, using site share rather than patient share;
  - US share also tracks sponsor, drug and era;
  - p is 0.019 with one LOO drop above 0.05.
- So this is a lead, not a finding.

**Decision (per the pre-registered rule):** queue BQ30-F, a time-forward test of whether a US-site-share term improves drug_effect forecasts over the pooled prior. No change to LUMEN until that test passes.
Label: Emerging (k 40, single endpoint, ecological). Not a discovery (Part 0.13). Recorded in DISCOVERY-REGISTRY as a lead.
