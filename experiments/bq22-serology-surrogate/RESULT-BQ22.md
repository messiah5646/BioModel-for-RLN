# RESULT-BQ22 (round 349, 2026-12-10 13:53 UTC): INCONCLUSIVE, k = 8 lupus RCTs

New value: the first test of LUMEN's antibody-lowering premise against patient trials.
Run: foreground 13:53:30 (addendum 2 at 12:24:41, so 1 h 29 min later); extract_bq22.py was committed before the run, and no trial was dropped.

| trial | drug (arm) | serology format | dS (favourable +) | dR (drug - control) |
|---|---|---|---|---|
| NCT00282347 LUNAR | rituximab | change SMD | 0.39 | -0.04 |
| NCT00774852 ACCESS | abatacept | share turning negative (3/18 vs 3/18) | 0.00 | +0.03 |
| NCT01196091 ILLUMINATE-1 | tabalumab q2w | change SMD | 0.00 | +0.03 |
| NCT01205438 ILLUMINATE-2 | tabalumab q2w | change SMD | 0.34 | +0.11 |
| NCT02437890 | ALX-0061 225 mg q2w | week-24 level SMD | 0.34 | -0.10 |
| NCT02550652 NOBILITY | obinutuzumab | change SMD | 0.68 | +0.12 |
| NCT03252587 | deucravacitinib 12 mg | % change SMD | 0.51 | +0.11 |
| NCT04221477 REGENCY | obinutuzumab | log-titre change SMD | 0.32 | +0.13 |

- **Primary:** Spearman r = 0.21 (one-sided p 0.31; 95% CI -0.58 to 0.80).
  - The CI includes 0.77, so NOT-SUPPORTED is not reached. r is below 0.6, so SUPPORTED is not reached either.
  - **Verdict: INCONCLUSIVE.**
- **Baseline comparison:** leave-one-out error of a linear fit is 0.076 vs 0.080 for the no-slope null. Serology change adds almost nothing to predicting the response gap in these 8 trials.
- **Secondary:** Pearson r = 0.33.

Caveats (descriptive, post hoc, decide nothing):
- NCT02437890: the pre-registered level-at-week-24 format is distorted by baseline imbalance (placebo 133 vs drug 73 IU/mL at baseline). Change-based, its dS is about 0, and Spearman becomes 0.50. Dropping the trial gives 0.25. All of these remain inconclusive.
- NCT01196091 reports a positive "change" of about 107 IU in every arm, which looks like a level, not a change. It is used as given.
- Endpoints are mixed: SLE (SRI, BILAG) and LN renal (CRR, PRR) trials are pooled. The timepoints differ (24-104 weeks).

**Decision:** none changes. The pre-registered rule is not met in either direction, so the antibody-lowering ranking keeps its Hypothetical label. Antibody-class simulation is NOT stopped by this result.
Rule 8 entry:
- Trial-level anti-dsDNA lowering vs response in lupus RCTs is weak and not significant (r 0.21, k 8, CI -0.58 to 0.80).
- LUMEN's "sustained antibody lowering" leader has no empirical support from trial-level serology, and none against.
- Do not re-test until at least 12 trials qualify (e.g. after new CT.gov postings).

Supported claims: none. Evidence label for the premise: Hypothetical (unchanged). Data: committed CT.gov snapshot 2026-12-07 (n per trial in bq22_result.json).

**Audit r350 note:** verdict FRAGILE. LUNAR category (CRR vs ORR) and the NCT02437890 level-vs-change choice move Spearman 0.21 -> 0.67 (post hoc, p 0.035). INCONCLUSIVE stands; re-test with ORR and change-based serology fixed in advance.
