# PREREG-BQ25 (round 354, 2026-12-10 ~15:30 UTC): does human genetic support for a drug's target predict its effect in lupus trials?

New value: this is a new data type (human genetics, Open Targets) for the shipped drug_effect slot. drug_effect currently uses only a pooled prior across trials, with no target-level information. Rule 9g, real data.
Decision: SUPPORTED -> add a genetic-support term to drug_effect (in a later round, with a time-forward test). NOT-SUPPORTED or INCONCLUSIVE -> record the result as a negative, and drug_effect is unchanged.

**Disclosure:** the trial outcomes in the lumen-bench tables are known to the project, since they feed the pooled prior. Their link to genetic scores has never been looked at.

**Part A (count pre-check):**
- Targets: 34 targets have trial rows across the SRI-4 (40 trials), BICLA (26) and LN CRR (20) tables. RNA and P140 peptide are excluded (no gene), leaving 32 targets mapped to genes (genemap.json, fixed now).
- Primary set: the 23 targets in the SRI-4 table.
- Power for Spearman, one-sided 0.05 (Fisher z): k 23 gives about 0.62 at r 0.4 and 0.35 at r 0.25; k 32 gives about 0.74 at r 0.4.
- The declared scenario is r 0.4, chosen because drug programmes with genetic support succeed about 2-2.6x more often (Minikel 2024, Nature, PMID 38632401). Rule 9(iv) is met at that scenario. Smaller links will be missed, and the result will say so.

**Part B (predictor, frozen before linking):**
- Open Targets Platform, disease SLE MONDO_0007915. For each target, the score is the maximum over its mapped genes of the "genetic_association" datatype score (0 if absent).
- Fetched in this round and committed as gen_scores.json before any linking.

**Part C (test, run_bq25.py, written before linking):**
- Effect per target = inverse-variance pooled log OR (drug vs control, 0.5 added to cells if any is zero) over all of that target's rows in the SRI-4 table. Each row is one drug arm. Rows from the same trial are not split further (a known minor dependence).
- Primary: Spearman between genetic score and pooled log OR across SRI-4 targets.
  - SUPPORTED if r >= 0.3 and one-sided p < 0.05.
  - NOT-SUPPORTED if the upper bound of the two-sided 95% CI is < 0.4 (the declared scenario is excluded).
  - INCONCLUSIVE otherwise.
- Secondary (descriptive): all three tables pooled per target (k 32); a binary split (score > 0 vs 0) with the difference in mean log OR; the null (mean log OR) vs a linear fit, by leave-one-target-out MAE.
- Harvest (Part C) from 16:35 UTC.
