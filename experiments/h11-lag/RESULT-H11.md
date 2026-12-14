# RESULT-H11 pre-check: does a proteinuria repair lag change BQ2's trial size? (round 250)

Run 2026-12-08 12:01:57 UTC (PREREG-H11 fc6a98c 11:01:20; script 893c279 11:01:47; >= 1 h). Hypothetical. Output h11_result.json.
Control: tau 0 reproduces BQ2 responder counts exactly (6/6 type x form cells).

| tau (days) | mixed-thirds SOC responders | best regimen | n per arm (linear / threshold) |
|---|---|---|---|
| 0 (BQ2) | 0.36 / 0.38 | 0.67 | 38 / 43 |
| 30 | 0.30 | 0.67 | 25 / 26 |
| 90 | 0.21 | 0.67 | **15 / 15** |
| 180 | 0.06-0.08 | 0.67 | 7 / 7 |
**Verdict (pre-registered): LAG MATTERS** - at tau 90 the mixed-population n changes by -61% (> 25%) under both damage forms.
Direction: the lag removes mostly *standard-care* responders (their partial falls no longer reach 0.5x by week 52), while the best
regimen's deep falls still pass, so the modelled trial gets smaller, not larger. S4 stays 0 responders without a local hit.
Regimen rankings are unaffected by construction (damage does not depend on the lag).

Consequence: BQ2's trial n is reported as a range over tau (38-43 at tau 0 to ~15 at tau 90); the trial-design layer needs a
repair-lag parameter (own PREREG before any build); fixing tau needs LN data (serial proteinuria after serological remission -
the same data BQ1 and BQ4 lack). Caveat: the arm's 100% response in S1/S5 is structural in the core, so the shrinkage is an upper bound.
