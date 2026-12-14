# PREREG-BQ27 (round 363, 2026-12-10 ~19:58 UTC): do SRI-4 and BICLA give the same drug effect in the same lupus trial?

New value: LUMEN's drug_effect keeps separate SRI-4 and BICLA priors (lumen-bench tables). Whether the two endpoints agree within a trial has never been tested (grep of the queue, ledger and P3 for concordance: 0 hits). If they agree, the two endpoint tables could be pooled, giving more trials per prior. The anifrolumab story (TULIP-1 missed on SRI-4, TULIP-2 hit on BICLA) suggests they may not. Real data (rule 9g); curious (rule 9h).
Decision:
- CONCORDANT -> queue a time-forward test of a pooled SRI-4+BICLA prior.
- DISCORDANT -> separate priors confirmed (Supported), and the forecaster notes endpoint choice as a source of error.
- INCONCLUSIVE -> no change.
Disclosure: arm outcomes are in tables known to the project. Their pairing has not been computed.

**Part A (count, arm names and n only):** 21 trials report both endpoints for the same arm and week (67 arm pairs).
- Power (Fisher z, one-sided): 0.90 at r 0.6, 0.75 at r 0.5. Rule 9(iv) is met.

**Part B/C (run_bq27.py, written now):**
- One arm per trial: the drug arm with the largest n_drug in the merged pairs (first listed on a tie).
- Per endpoint, log OR drug vs control (0.5 added to every cell if any cell is 0).
- Primary: Spearman r between the SRI-4 and BICLA log ORs across the 21 trials.
- Rules:
  - CONCORDANT if r >= 0.6, one-sided p < 0.05, AND the mean paired difference (BICLA minus SRI-4) has a 95% CI inside +-0.3.
  - DISCORDANT if the upper bound of the 95% CI for r is < 0.6.
  - INCONCLUSIVE otherwise.
- Secondary (descriptive): Pearson; Bland-Altman limits; the share of trials where the two endpoints fall on opposite sides of 0; TULIP-1 excluded.
- Run from 21:05 UTC.
