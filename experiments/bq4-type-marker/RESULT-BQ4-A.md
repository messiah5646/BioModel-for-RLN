# RESULT-BQ4 part A: does any urine marker separate LN activity from chronicity? (round 248)

**Timing label (audit r255, R-20261208-3):** 12b-timed (earlier look: a parallel evidence pack at PREREG + 5 min held 6/8 of the Part A records); not "verifiably pre-registered".

Run 2026-12-08 11:55-12:00 UTC; PREREG-BQ4 1f19f0b (10:54:12), rule evaluator eval_bq4a.py bdb7e3c (committed before records).
Fixed queries: hits-partA.txt (81 unique PMIDs, abstracts screened; reviews excluded). Records: partA_records.tsv. Emerging ceiling.

| Marker | Study (PMID, n) | Activity criterion | Chronicity independence | Both? |
|---|---|---|---|---|
| urine TWEAK | 22719208, n 46 | r_AI 0.825 | "not significantly correlated with CI" | **yes** |
| urine sCD163 | 40943921, n 42 | AUC 0.74-0.77 for AI (< 0.80) | not correlated with CI or any chronic lesion | no (AUC) |
| urine sCD163 | 32300067 | kappa 1.0 vs AI <= 1 on 19 repeat biopsies (n < 20) | NR | no |
| urine sCD163 | 32351512, n 228 | correlated with AI, r NR | NR | no |
| urine MCP-1 | 24284376 | - | correlated WITH CI | no |
| urine NGAL | 25595582, n 50 | r_AI 0.389 | r_CI 0.381 | no |
| urine VCAM-1 | 33108403 | - | correlated with CI | no |
(Combination panels 22328173, 29451067 not single markers; serum sCD163 34755559 not urine and correlates with CI.)

**Verdict (pre-registered rule): no marker SEPARATES (needs >= 2 studies).** uTWEAK meets both criteria in 1 study; usCD163 is
chronicity-independent with near-threshold accuracy (AUC 0.77) and the strongest repeat-biopsy evidence (kappa 1.0, n 19).
-> **MARKER CANDIDATE, NOT VALIDATED** (usCD163, uTWEAK). Note: eval_bq4a.py prints "CANDIDATE" for any marker seen in >= 1 study
(a labelling looseness, not a rule change); the table above applies the PREREG wording directly.
Cross-check: the parallel evidence pack (b82fc02/14b1891, 30 studies) also ranks sCD163 first; no conflict with this table.

## With part C (r247)
At usCD163's accuracy (~0.75 sensitivity), marker-negative enrolment cuts the trial from 38-43 to 18-22 per arm; it reaches the
"half" mark only if specificity >= 0.9. Part B (post-therapy use) still open; BQ4 D synthesis after it.
