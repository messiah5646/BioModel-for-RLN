# RESULT-SINF (round 304): ROBUST. BQ2 regimen rankings are unchanged with weaker standard care; trial sizes shrink about 2.5x

**Run:** started 14:56:31 UTC, 1 h 2 min after the PREREG commit 9fe9119. Controls valid (core match 4e-9). The patch took effect: untreated damage and UPCR values change for every row checked.

**Pre-registered comparison (64 sets x 3 types x 2 forms; Hypothetical, counts are parameter sets):**
- Rank-1 regimen unchanged in **6/6** base cells. Kendall tau = **1.00** in all 6 cells, i.e. identical rank order. Only the damage ratios shift slightly (e.g. S1 linear top regimen 0.035 -> 0.032).
- **Verdict: ROBUST.**

**Trial size (descriptive):**
- The trial block's candidate regimen differs between runs, because the "robust" intersection now includes antibody_clearance>plasma_targeting, while the old run fell back to the rank-1 regimens. The mixed-population arm response is 0.667 in both runs (S1 and S5 all respond, S4 none), so the comparison runs through the SOC arm.
- SOC (mixed thirds) responder share: 0.36-0.38 (old) vs 0.21-0.23 (s_inf 0.5).
- n per arm: **38-43 -> 15-17**, about 2.5x smaller.

**Decision:**
- BQ2's regimen recommendations stand whichever way T decides on recalibration.
- Only trial sizes, and absolute effect sizes, depend on it. If recalibrated, LUMEN's mixed-population trial sizes fall about 2.5-fold.
- The r297 "provisional" flag now applies to sizes only, not to rankings.
**Audit r305 caveat:** the 38-43 -> 15-17 trial sizes are for BQ2's 'mixed_thirds' population (1/3 S4), not the working u = 0.15 mix. The 2.5x ratio is mix-specific; the direction is general.
