# AUDIT r380 (2026-12-11 13:23 UTC): rounds 376-379. PASS with notes.
- R- items: R-20261211-1..3 done in r378 and checked here. `grep EXPLORATORY lumen/layers/site_mix.py` hits; forecast() has no site
  block by default and raises without exploratory=True (tests/test_site_mix.py); boot_bq30f_result.json = 0.895 (0.806-1.020).
- r376 BQ30F: verdict correctly stated by rule; overstated as an Emerging forecaster term. Corrected by the reviewer in r378 (now
  EXPLORATORY). Lesson: a covariate chosen on the same trials cannot be "validated" by a held-out split of those trials.
- r377 H-SITE: code reproduces BQ30 (OR 0.523, test). Rule 9b deviation (tests with code) now recorded in round 377.
- r379 PREREG-RT-SITE: count re-checked (W1-SLE 5 + W3 11 = 16 SRI-4, no overlap). Note for the freeze: M0 (shipped pooled
  prior, arm-level, last visit <= 104 wk) and M1 (BQ30 trial-level meta-regression, visit nearest 52 wk) are built differently.
  At a typical US share (0.3) they agree (OR 1.37 vs 1.38), so the comparison mostly tests the slope, but the construction
  difference is disclosed here and must be repeated in the freeze file. No change to rules or models.
- Tonight's tally (rule 9h, real results): BQ28 INCONCLUSIVE, BQ29 INCONCLUSIVE, BQ30 nominal hit -> EXPLORATORY. No shipped
  forecast changed in rounds 366-379.
