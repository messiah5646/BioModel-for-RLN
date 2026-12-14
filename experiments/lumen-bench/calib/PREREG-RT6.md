# PREREG RT6: does shrinking the pooled forecast by its own past track record beat the plain pooled forecast? (2026-12-14)

*Written before any RT6 forecast was computed. To be committed and pushed to GitHub on branch `review-fixes-2026-12-12` before any analysis; the analysis runs at least one hour after the push (rule 12b). Analyst not blind: designed after the post hoc split in `experiments/review-2026-12-14/pubdir_check.py`, which showed that the pooled prior beats null on trials with a result paper (0.54) and not on registry trials with no paper found (1.32), many of them recent. The analyst therefore expects later trials to fall short of the pooled forecast; that expectation is why the rule below is fixed now, before computing anything.*

**New value:** the headline forecaster (M1, the pooled log OR of earlier trials' last arms) may be too optimistic because past trials that reached results were selected towards success. A forecaster that learns, from earlier trials only, how much of the pooled effect actually showed up, would correct that without hand tuning. If it beats M1 time-forward, LUMEN gains a better default forecast; if not, M1 stays.

## Decision this can change
- PASS: M4 (below) becomes LUMEN's recommended default forecast in the paper, as "Emerging (one time-forward test)".
- FAIL: M1 stays the default; the paper reports that track-record shrinkage did not help.
- INCONCLUSIVE: M1 stays; M4 is reported as a row.

## Model M4 (fixed now)
For each target trial, using only trials with an earlier date (exactly RT-1's time-forward training set):
1. Take every arm of those earlier trials that RT-1 itself scored time-forward (all-arm subset, both strata), with its observed log OR `obs`, its own earlier forecast `M1`, and weight `w = 1/se_obs^2`.
2. Track-record factor `b = sum(w*obs*M1) / sum(w*M1^2)` (weighted least squares through the origin), clipped to [0, 1].
3. If fewer than 10 such earlier scored arms exist, `b = 1`.
4. `M4 = b * M1` for every arm of the target trial.
Strata are pooled for step 2 (LN has too few arms alone). Nothing else is fitted.

## Data and order (fixed now)
- **Primary set:** RT-1 S3 registry-only trials (`run_rt1.py` tables, ordered by ClinicalTrials.gov results-first-posted date): 50 scored trials, 93 arms. This is the fairer sample (it keeps trials that never reached a journal).
- **Secondary set:** the RT5 journal-augmented set (`pubaug_table.csv`, RT5's ordering).
- Code: `experiments/lumen-bench/calib/run_rt6.py`, committed with this file; it imports `run_rt1.py` and `run_rt5.py` unchanged.

## Analysis (fixed now)
- **Primary:** IV-weighted MSE ratio M4/M1 on the primary set, combined strata, with a whole-trial bootstrap 95% CI (10,000 resamples, seed 20261214).
- **Secondary (descriptive):** M4/M0 on the primary set; M4/M1 in LN and SLE separately; M4/M1 on the secondary set; the path of `b` over time.

## Pass rule
- PASS: ratio M4/M1 < 1 and the upper CI bound < 1.
- FAIL: ratio M4/M1 >= 1.
- INCONCLUSIVE: otherwise.

## What this cannot show
It is one more test on the same trials the project has already studied; a PASS is "Emerging", not "Supported". It says nothing about patient-level prediction. Research only; not clinical guidance.
