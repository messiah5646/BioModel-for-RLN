# RESULT-BQ23 (round 352, 2026-12-10 14:25 UTC): NOT-DISCRIMINATING (k 4 vs 5 LN RCTs)

New value: the first real-trial check of LUMEN's class ranking.
Run: foreground 14:25:26 (PREREG e5d988c at 12:54:41, so 1 h 31 min later). The script was unchanged from the PREREG commit.

| class (LUMEN) | trials (risk difference, drug minus control, nearest wk 52) | pooled RD (random effects) |
|---|---|---|
| B-cell depletion (CD20) | LUNAR -0.04, BELONG -0.03, NOBILITY +0.12, REGENCY +0.14 | +0.052 (tau^2 0.004) |
| activation block (CD80/86, CD40) | ACCESS +0.02, ALLURE +0.02, BMS-LN +0.03, BI655064 -0.09, CFZ533 +0.13 | +0.025 |

- **Primary:** diff +0.027 (SE 0.056, one-sided p 0.32). **Verdict: NOT-DISCRIMINATING.**
- **Sensitivity:**
  - Fixed effect: +0.033 (p 0.23).
  - BAFF counted as B-cell class: +0.048 (p 0.13). BAFF counted as activation block: +0.002.
  - Leave-one-out: positive in 8 of 9 drops, -0.011 without REGENCY.
- The direction matches LUMEN (B-cell depletion > activation block), but the class gap (about 3 points) is well below what 9 trials can resolve. The PREREG gave power 0.50-0.66 for a 10-point gap.
- Descriptive (k 1): PALIZADE (zetomipzomib, the nearest trial to LUMEN's top-ranked plasma-cell class) RD -0.14. A single trial decides nothing, but it does not support the top rank.
- Caveat (same as audit r350): the LUNAR row is complete renal response (CRR) only. The overall-response RD would be about +0.11, which would raise the CD20 pool.

**Decision:** none changes. The ranking keeps its Hypothetical label, and no "consistent" or "contradicted" label is added.
Rule 8 entry: "LN RCTs (k 9) neither confirm nor contradict LUMEN's B-depletion > activation-block order (diff +0.027, p 0.32); direction agrees. Re-test when either class reaches k >= 7 or a pre-registered ORR extraction is available."
Labels: Hypothetical (ranking); trial RDs are Established as reported. Source: experiments/lumen-bench/resp_table_plus_pub.csv (CT.gov and publications).
