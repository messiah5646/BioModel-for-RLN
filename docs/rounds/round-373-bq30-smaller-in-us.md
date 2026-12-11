# Round 373 (2026-12-11, 05:23 trigger): BQ30, lupus drugs look weaker in US-heavy trials (SRI-4 only)
New value: first test of region in this project.
- 40 SRI-4 trials: the drug-vs-placebo odds ratio is about halved from no US sites to all US sites (OR 0.52, CI 0.30-0.90, p 0.019). Pre-set verdict: SMALLER-IN-US.
- BICLA (26 trials) shows nothing (OR 1.00). One leave-one-out drop takes p to 0.085. Trial-level site share, not patients.
- Label Emerging, a lead. Next: BQ30-F checks whether a site-mix term actually improves forecasts on later trials. LUMEN is unchanged until then. Next audit r375.

**Reviewer correction (round 378, R-20261211-1):** downgraded to EXPLORATORY. BQ30 was 1 nominal hit among 5 modifier tests on the same 40 trials (Bonferroni p 0.095); BQ30F's held-out trials were also used to select the covariate; the bootstrap (seeded script boot_bq30f.py, 0.81-1.02) includes no gain. The only route back is the prospective test RT-20261211-1.
