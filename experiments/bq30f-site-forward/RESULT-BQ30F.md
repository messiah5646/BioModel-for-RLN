# RESULT-BQ30F (round 376, 2026-12-11 07:53 UTC): SITE-TERM-HELPS on the primary, by a thin margin; BICLA NO-GAIN

New value: the held-out test of the r373 US-site lead, the only route by which it can change LUMEN.
Run: foreground at 07:53:23. Addendum 1 was committed at 06:24:18, 1 h 29 min earlier.

**Primary (SRI-4, k 40; latest 20 held out, each predicted only from trials that started earlier):**

| model | IV-weighted MSE |
|---|---|
| null (log OR 0) | 0.272 |
| M0 pooled prior (shipped form) | 0.165 |
| M1 pooled + US-site-share term | 0.147 |

- M1/M0 = **0.889**, under the 0.90 threshold, and M1 beats null. **Verdict: SITE-TERM-HELPS.**

**Secondary (BICLA, k 26, 13 held out):** M1/M0 1.073, so the site term is slightly worse. NO-GAIN.

**Descriptive (pre-registered):** the US-share slope holds within drug targets (fixed effects, 23 trials, 8 targets): OR 0.52 (CI 0.31-0.89). That is the same size as the raw BQ30 estimate, so the lead is not explained by which drugs were tested where.

**Post hoc (not pre-registered):** a bootstrap over the 20 held-out trials gives a ratio median of 0.895, 95% interval 0.81-1.02. P(ratio <= 0.90) is 0.54. So the pass is a coin-flip margin.

**Decision (per the pre-registered rule):** queue H-SITE, a separate round with tests first. It adds an OPTIONAL site-mix adjustment to drug_effect, off by default, labelled Emerging, and applied to SRI-4 forecasts only. The pooled prior stays the headline.
Label: US-site effect modification Emerging (k 40 in-sample; 20 held-out trials; a margin of 0.011 below threshold; BICLA not replicated; within-target estimate unchanged). This is not a discovery. Re-test it in the W3 prospective set as trials report.

**Reviewer correction (round 378, R-20261211-1):** downgraded to EXPLORATORY. BQ30 was 1 nominal hit among 5 modifier tests on the same 40 trials (Bonferroni p 0.095); BQ30F's held-out trials were also used to select the covariate; the bootstrap (seeded script boot_bq30f.py, 0.81-1.02) includes no gain. The only route back is the prospective test RT-20261211-1.
