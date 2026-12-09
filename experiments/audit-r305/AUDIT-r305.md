# Audit r305 (rounds 301-304): PASS with one caveat

**New value:** checks the two results that now frame T's pending recalibration decision.

| check | result |
|---|---|
| r301 timing | PREREG 40fa7b7 at 12:23:46; harvest at 13:26:00 (1 h 2 min). PASS |
| r301 BLISS-LN East Asian arm | 37% of 68 = 25.2, so 25/68 is correct. A subgroup was used because the primary BLISS-LN abstract has no week-52 figure, which is allowed by the PREREG's one-arm-per-trial rule. PERR flagged, and the sensitivity analysis is reported. PASS |
| r301 pooled | DL 0.47 (0.40-0.55) on 4 arms, n 287. Reproduced. PASS |
| r302/r304 timing | PREREG 9fe9119 at 13:54:15; run at 14:56:31 (1 h 2 min). PASS |
| r304 patch took effect | untreated damage and UPCR differ in every row checked; controls valid. PASS |
| r304 rankings | tau 1.0 in 6/6 cells, recomputed from bq2_analysis_sinf05.json. PASS |
| r304 trial-size claim | **Caveat:** the 38-43 -> 15-17 figures use BQ2's 'mixed_thirds' population (S1/S4/S5 = 1/3 each), not the working non-responsive share u = 0.15 (r273). So the 2.5x ratio is specific to that mix. The direction (smaller n with weaker SOC) is general, because the SOC response falls in every type. |

**Verdict:** PASS. Decisions stand: CAC-2 parked, SINF ROBUST, the recalibration question is with T, and the trial-size ratio is to be read with the mix caveat.

## Process miss found in this audit
- The reviewer commit e7c26b3 (12:20 UTC) added five queue items: R-20261209-1 to R-20261209-4 and RT-20261209-1.
- Rounds 299-304 took later items instead of these. RT-1 said "take before CAC-2", and CAC-2 ran first (r301).
- These items are next, in queue order.
- R-2 is partly covered: audit r300 already logged the 32-min addendum. R-1's PROVISIONAL tag is still to be applied to the four files.
