# PREREG-BQ30 (round 372, 2026-12-11 ~03:56 UTC): is the drug-vs-placebo effect smaller in trials run mostly at US sites?

New value: region has never been tested in this project (grep of queue, ledger and BIG-QUESTIONS for region/country/ethnicity:
no hits). Several SLE programmes reported smaller effects in US/North American subgroups than in Latin America or Asia; if
trial-level US site share modifies the log OR, LUMEN's pooled prior mis-forecasts trials by site mix.
Decision this can change: SMALLER-IN-US or LARGER-IN-US -> queue a time-forward test of a site-mix term in drug_effect
before any change. STABLE -> rule 8 entry "no site-mix term needed". INCONCLUSIVE -> no change, recorded.

Data (no download): sri4_table.csv (primary, 40 trials), bicla_table.csv (secondary, 26), same rows as BQ29 (visit closest to
week 52, drug arms summed vs shared control). Covariate: share of the trial's CT.gov listed sites (contactsLocationsModule)
in the United States, 0 to 1. Seen before this PREREG (no outcomes): SRI-4 US share 0.00-1.00, SD 0.24, 3 trials all-US,
3 with none. Asia-majority trials: only 2, so a region category test is not possible; US share is the pre-set proxy.

Method: experiments/bq30-site-region/run_bq30.py (BQ29 code with the covariate swapped), DL random-effects meta-regression
of log OR on US share. Slope reported as OR for an all-US vs no-US trial.
Rules, per table (primary decides): SMALLER-IN-US slope < 0, p < 0.05; LARGER-IN-US slope > 0, p < 0.05;
STABLE 95% CI of that OR inside [0.67, 1.5]; else INCONCLUSIVE.
Power (rule 9(iv)): slope SE about 0.21 (per-trial var ~0.1, US share SD 0.24), power about 0.67 for OR 0.6. Above 0.5.
Limits: site share is not patient share, and US share also tracks sponsor and era. Ecological, trial-level only.
Run: `python3 experiments/bq30-site-region/run_bq30.py` FOREGROUND from 05:05 UTC (05:23 slot).
