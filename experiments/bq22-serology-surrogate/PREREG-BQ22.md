# PREREG-BQ22 (round 346, 2026-12-10 ~11:58 UTC): does drug-minus-control serology change predict drug-minus-control response across real lupus RCTs?

New value: LUMEN's only output is a regimen ranking whose leader is "sustained antibody lowering" (r334-r344). That premise has never been checked against patient data. This is the first trial-level test, and it uses real data (rule 9g).
Decision: if the pre-registered rule says NOT-SUPPORTED, the antibody-lowering ranking is flagged "premise not supported by trial data" and further antibody-class simulation stops. If SUPPORTED, the fitted slope becomes LUMEN's first empirical antibody-to-response link (Supported, with k stated).

**Part A (count pre-check, done before this PREREG, measure titles and arm names only, no values read):**
data/real/ctgov/lupus_outcomes_long.csv (committed snapshot 2026-12-07). A trial qualifies if it has (i) an outcome whose title mentions anti-dsDNA (dsdna / double-stranded) or C3 / complement, and (ii) a responder outcome (title mentions respon / SRI / BICLA / remission / renal response). Each must have >= 2 arms, one named placebo / control / standard / SOC.
Result: anti-dsDNA and response, k = 11 (NCT00282347, NCT00710021, NCT00774852, NCT01196091, NCT01205438, NCT02437890, NCT02504645, NCT02550652, NCT03252587, NCT03371251, NCT04221477). C3 and response, k = 10. Either, k = 13.
Power (Fisher z, two-sided 0.05) at k = 11: 0.82 for r = 0.77 (surrogate-grade, R^2 0.6), 0.50 for r = 0.6, 0.34 for r = 0.5. Rule 9(iv) is met for the surrogate-grade effect, which is the one the decision needs.
Disclosure: published headline results of several of these trials (e.g. belimumab, anifrolumab) are known to the project. The pairing of serology with response has not been looked at.

**Part B (extraction, fixed now; scripted in extract_bq22.py, written before any value is read):**
- Response difference dR = drug-arm proportion minus control proportion on the first PRIMARY responder outcome. If none is primary, use the first SECONDARY one. Use the timeframe nearest week 52. Values come as COUNT (divided by arm n where needed) or percentage.
- Serology difference: drug minus control in change from baseline at the timeframe nearest the response timeframe. Expressed as a standardized mean difference, using the reported spread (SD; SE x sqrt(n) when SE is given). If no spread is reported, use the difference in percent change. Sign convention: anti-dsDNA lowering is positive (dS = -(drug - control)); C3 rise is positive (dS = +(drug - control)).
- If a trial has several drug arms, use the highest-dose arm (or the arm named in the primary analysis). One point per trial.
- A trial is dropped (and counted) if either side cannot be extracted by these rules.

**Part C (test):**
- Primary: Spearman r between dS(anti-dsDNA) and dR across trials. Predicted direction is positive.
- SUPPORTED if r >= 0.6 and one-sided p < 0.05.
- NOT-SUPPORTED if the upper bound of the two-sided 95% CI (Fisher z) is < 0.77 (surrogate-grade excluded).
- INCONCLUSIVE otherwise.
- If fewer than 8 trials survive Part B, the verdict is UNDERPOWERED and nothing is decided.
- Secondary (descriptive, decides nothing): C3, the "either" set, and Pearson with inverse-variance weights.
- Baseline: a no-slope null, i.e. the mean dR predicts every trial. Report leave-one-out MAE of the linear fit vs that null.

**Part D:** RESULT-BQ22.md, rule 8 entry, round doc. Harvest (Part B onward) from 13:00 UTC, in the 13:23 slot or later.
