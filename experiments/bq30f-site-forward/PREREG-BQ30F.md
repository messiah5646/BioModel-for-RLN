# PREREG-BQ30F (round 374, 2026-12-11 ~05:58 UTC): does a US-site-share term improve forecasts of later SLE trials?

New value: BQ30 (r373) found SMALLER-IN-US in-sample (SRI-4 k 40, OR 0.52, p 0.019; BICLA not replicated). This is the
pre-registered follow-up: only a held-out, time-forward gain can put a site-mix term into LUMEN's drug_effect prior.
Decision: SITE-TERM-HELPS -> add an optional, labelled Emerging site-mix adjustment to drug_effect (separate round, tests first).
NO-GAIN or SITE-TERM-HURTS -> drop the lead; rule 8 entry "US site share: in-sample only, no forecast gain".

Data and rows: identical to BQ30 (experiments/bq30-site-region/run_bq30.py trials(): visit closest to week 52, drug arms
summed vs shared control; covariate = US share of CT.gov sites).
Time-forward design (experiments/bq30f-site-forward/run_bq30f.py, committed with this file):
- Trials sorted by CT.gov start date. The latest half is held out (SRI-4: 20 of 40; BICLA: 13 of 26). Each held-out trial is
  predicted from all trials that started strictly before it (expanding window).
- Models: null (log OR 0); M0 pooled DL random-effects mean (the shipped prior form); M1 DL meta-regression on US share.
- Score: inverse-variance-weighted MSE of observed vs predicted log OR (same form as experiments/lumen-bench/run86.py ivmse).
Rules (primary decides): SITE-TERM-HELPS if M1/M0 <= 0.90 AND M1 < null; SITE-TERM-HURTS if M1/M0 >= 1.10; else NO-GAIN.
Descriptive only: US-share slope with target fixed effects (targets with >= 2 trials), to show confounding by drug.
Disclosure: in-sample BQ30 results are known; held-out per-trial errors are not. 20 held-out trials is small; a NO-GAIN
does not prove the effect is absent, only that it does not help forecasts at this n.
Run: `python3 experiments/bq30f-site-forward/run_bq30f.py` FOREGROUND from 07:05 UTC (07:23 slot).

## Addendum 1 (audit r375, 2026-12-11 ~06:26 UTC, before any run): "strictly before" enforced; clock restarts
Start dates have month resolution, and 4 SRI-4 / 3 BICLA months hold two trials. The script trained on all trials earlier in
sort order, which let a same-month trial into training. Fixed: training set = trials with an earlier start month than the
held-out trial, as the PREREG text says. No other change. Run FOREGROUND from 07:35 UTC (07:53 slot).
