# Audit r350 (rounds 346-349): process PASS with one order miss; BQ22 verdict FRAGILE to two extraction choices

**New value:** an independent re-check of the first real-data result (BQ22) before it enters the ledger.

| check | result |
|---|---|
| r346 PREREG-BQ22 | fcb5629 at 11:54:06. The count pre-check used titles and arm names only. Addendum 1 (c132f0c, 11:54:25) restarted the clock. PASS |
| r347 addendum 2 | 8905c43 at 12:24:41. Inclusion was tightened (k 11 -> 8) on titles only, and extract_bq22.py was committed before any value was read. PASS |
| r348 PREREG-BQ23 | e5d988c at 12:54:41. The LUMEN ranking was fixed from committed bq2_result.json, and the known outcomes are disclosed. PASS |
| r349 timing | foreground 13:53:30, 1 h 29 min after addendum 2. PASS |
| r349 recompute | Spearman 0.214 reproduced from bq22_result.json. PASS |
| **order** | **MISS.** The reviewer commit 4045448 (12:19:47) added R-20261210-1..3, and r347-r349 did not take them first (rule 13 / the r305 lesson). They are taken in round 351. |

**BQ22 extraction check (new):**
1. LUNAR (NCT00282347): the primary outcome has three categories (CRR, PRR, NRR). The script silently took the first, CRR (26.4% vs 30.6%, dR -0.04). The PREREG said "responder outcome" without naming a category. LUMEN's response (UPCR halved) is closer to overall response, CRR + PRR (57.0% vs 45.9%, dR +0.11).
2. NCT02437890: the pre-registered level-at-week-24 format is distorted by baseline imbalance (r349 already noted this). Change-based, its dS is about 0.
3. With either fix alone, Spearman is 0.43 or 0.50. With both, it is 0.67 (one-sided p 0.035; CI -0.07 to 0.93). Under the PREREG rule that last value would read SUPPORTED, but neither fix was pre-registered.

**Decision:** the pre-registered verdict stays **INCONCLUSIVE**, and it does not move to SUPPORTED post hoc. Its record is amended to "INCONCLUSIVE and FRAGILE".
- Every variant is positive (0.21-0.67), and the verdict depends on two extraction choices.
- A confirmatory test needs trials not yet used. The r349 re-test trigger stands (>= 12 trials, with ORR as the response category and change-based serology fixed in advance).
- Lessons: a PREREG must name the response category for multi-category outcomes, and must prefer change over level when baselines differ.

**Verdict:** process PASS except the order miss. Rule 8 wording for BQ22: "inconclusive and fragile (r 0.21 pre-registered; 0.67 after two post hoc extraction fixes); direction positive in all variants." Hypothetical. Next: R-20261210-1..3, then BQ23 (allowed now).
