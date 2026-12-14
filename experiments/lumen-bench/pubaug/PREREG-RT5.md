# PREREG RT5: does the time-forward pooled-vs-null result hold when journal-only trials are added? (2026-12-14)

*Written before any catalogue search, harvest or extraction for this question. Committed on the local branch `review-fixes-2026-12-12`, not yet pushed, so the commit time is self-asserted until the branch is pushed (Thomas's decision). Analyst not blind: the analyst knows the published headline of many lupus trials (as for RT-1).*

**New value:** the headline (RT-1 S3, 50 trials, error ratio 0.72, CI 0.52 to 1.01) is limited by the number of trials (`docs/LIMITS-OF-OPEN-DATA.md`), and in LN it rests on the two voclosporin trials. ClinicalTrials.gov is exhausted (every eligible trial with posted results is already in the tables; 0 new lupus results posted since 2026-11-01, checked 2026-12-14). Trials whose arm results are published in journals but not posted to the registry are the only open source of more trials. This test asks whether the result survives them.

## Decision this can change
- PASS: the paper's headline label moves from "borderline" to "Supported (n trials, journal-augmented)", and the LN sentence is updated from the LN rows.
- FAIL: the headline is reported as "not robust to journal-only trials" and key point 1 is rewritten.
- INCONCLUSIVE: the label stays; the augmented numbers are added as a row.

## Catalogue (fixed now)
PubMed, all dates up to 2026-12-14, two searches, every hit screened on title and abstract, then full text where open:
- LN: `"lupus nephritis"[tiab] AND randomized controlled trial[pt] AND (placebo[tiab] OR "standard of care"[tiab] OR "standard therapy"[tiab] OR "standard treatment"[tiab] OR "background therapy"[tiab])`
- SLE: `"systemic lupus erythematosus"[tiab] AND randomized controlled trial[pt] AND placebo[tiab] AND ("responder index"[tiab] OR SRI[tiab] OR "SRI-4"[tiab])`
Also screened: the reference lists of any systematic review or meta-analysis of biologics in SLE or LN found by those searches (records found this way are marked `via_review`).

## Inclusion (all must hold)
1. Randomised, with a placebo or standard-of-care control arm; the drug is added on top of the same background therapy the control arm gets (add-on design, as in RT-1). Active-comparator designs (drug A vs drug B), withdrawal or maintenance designs, open-label extensions and crossover designs are excluded.
2. LN stratum: complete renal response as defined by the trial, counts (or % with arm N) per arm at a visit up to week 104. SLE stratum (non-renal SLE): SRI-4 responders (counts, or % with arm N) per arm at a visit up to week 52. The trial's own definition is used; an SRI-4 with an added steroid condition is excluded (as in `build_sle_table.py`).
3. Not already in `experiments/lumen-bench/resp_table.csv` or `experiments/lumen-bench/sle/sri4_table.csv` (matched by NCT id, or by drug, sponsor and design when no NCT id is given).
4. At least 10 randomised participants per compared arm.
5. Results in a PubMed-indexed article whose abstract or full text is openly readable. Congress abstracts not indexed in PubMed are not searched (stated as a limitation).

## Extraction (fixed now)
- `pubaug_table.csv`: columns as `resp_table.csv` plus `pmid`, `pub_date` (earliest of electronic and print date in PubMed), `quote` (the verbatim sentence or table cell the numbers come from), `stratum`.
- One row per drug arm per visit; all reported visits up to the stratum limit are entered (RT-1 uses the last one).
- Counts are taken as printed. When only a percentage is printed, count = round half up of % × arm N. Arm N is the analysed (ITT or modified ITT) N the article reports for that endpoint.
- `check_quotes.py` checks that every number entered appears in its quote; a row that fails is fixed only by re-reading the source, and every fix is listed in the result.
- molecule, target and onset class (`cls`) follow the existing tables' labels for the same drug; a new drug gets labels before its outcome is entered.

## Analysis (fixed now)
Exactly RT-1's all-arm time-forward scoring (`run_rt1.py`, S3): shipped `load`, `iv` and the pooled mean of earlier trials' last arms (M1) against null (M0), IV-weighted MSE on the log OR, burn-in of 5 earlier trials, last visit up to week 104 (LN) or 52 (SLE). Trial order: ClinicalTrials.gov results-first-posted date for registry trials (as RT-1) and PubMed `pub_date` for journal-only trials.
- **Primary:** combined error ratio M1/M0 on the augmented set, with a trial-level bootstrap 95% CI (10,000 resamples of whole trials, seed 20261214, `tf_check.py` method).
- **Secondary (descriptive):** LN alone; SLE alone; LN without voclosporin; the journal-only trials alone (each scored against forecasts from all earlier trials).
- **Sensitivity S1 (descriptive):** order every trial by the earliest public date of its results (journal or registry).

## Pass rule
- PASS: combined ratio < 1 and the upper CI bound < 1.
- FAIL: combined ratio ≥ 1.
- INCONCLUSIVE: otherwise.
- UNDERPOWERED (reported, not a verdict): fewer than 5 journal-only trials meet inclusion; the result is then descriptive only and the headline label does not change.

## What is not allowed
No change to M0, M1, the metric or the visit windows after extraction starts. No trial dropped after its numbers are seen, except by a documented inclusion rule applied to every trial. No frozen forecast file is touched.
