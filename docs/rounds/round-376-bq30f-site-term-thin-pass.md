# Round 376 (2026-12-11, 07:53 trigger): BQ30F, the US-site term helps forecasts, but only just
New value: the held-out test that decides whether the US-site lead changes LUMEN.
- Latest 20 SRI-4 trials, predicted from earlier ones only: adding the US-site term cut weighted error 11% (threshold 10%). Pre-set verdict: SITE-TERM-HELPS.
- But BICLA got 7% worse, and a bootstrap puts the gain anywhere from 19% better to 2% worse. The effect is the same size within the same drug target, so it is not about which drugs ran where.
- Decision: add the site term as an optional, off-by-default, Emerging adjustment (next round, tests first). The headline forecast is unchanged. Next audit r380.

**Reviewer correction (round 378, R-20261211-1):** downgraded to EXPLORATORY. BQ30 was 1 nominal hit among 5 modifier tests on the same 40 trials (Bonferroni p 0.095); BQ30F's held-out trials were also used to select the covariate; the bootstrap (seeded script boot_bq30f.py, 0.81-1.02) includes no gain. The only route back is the prospective test RT-20261211-1.
