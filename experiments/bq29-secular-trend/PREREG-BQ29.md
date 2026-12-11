# PREREG-BQ29 (round 369, 2026-12-11 ~01:30 UTC): has the drug-vs-placebo effect in SLE trials changed over calendar time?

New value: a rule-8 check shows calendar year has been tested only on control-arm RATES (RT-2, round 129), never on the RELATIVE
effect (log OR) that LUMEN's drug_effect prior forecasts. If effects shrink over time (a common worry as placebo response and
background care change), the pooled prior is systematically optimistic for new trials.
Decision this can change: SHRINKING or GROWING -> queue a time-forward test of a year term in drug_effect (the M1 prior)
before any change. STABLE -> rule 8 entry "pooled prior needs no calendar term". INCONCLUSIVE -> no change, recorded.

Data (no download): experiments/lumen-bench/sle/sri4_table.csv (primary, 40 trials) and bicla_table.csv (secondary, 26 trials).
Covariate: CT.gov startDateStruct (data/real/ctgov/lupus_with_results.json.gz), as a fractional year, per decade, centred 2015.
Range 2006-2023 (SRI-4), 2011-2023 (BICLA); checked before this PREREG, outcomes not looked at against year.

Method (experiments/bq29-secular-trend/run_bq29.py, committed with this file):
- One row per trial: all drug arms combined (summed) vs the shared control; log OR with +0.5 correction.
- DerSimonian-Laird random-effects meta-regression of log OR on year/10.

Rules, per table (primary decides):
- SHRINKING: slope < 0 and two-sided p < 0.05.  GROWING: slope > 0 and p < 0.05.
- STABLE: 95% CI of OR per decade inside [0.80, 1.25].  Otherwise INCONCLUSIVE.

Power (rule 9(iv)): rough, from typical per-trial variance ~0.1 and year SD ~0.45 decades: slope SE ~0.11, so power ~0.74 for
OR 0.75 per decade. Above 0.5.
Disclosures: per-trial arm rates have been seen in BQ28 and earlier rounds, but not against start year. General literature prior:
placebo response in SLE trials is thought to have risen; BQ28 found no ceiling, so a rising placebo rate need not shrink the OR.
Combining arms mixes doses; BQ26 found dose arms exchangeable (FLAT), which supports this.
Run: `python3 experiments/bq29-secular-trend/run_bq29.py` FOREGROUND from 02:35 UTC (02:53 slot).

## Addendum 1 (audit r370, 2026-12-11 ~01:57 UTC, before any run): visit selection bug fixed; clock restarts
The tables hold several visits per arm (SRI-4: 119 rows, up to 6 per arm). The original script summed responders across
ALL visits and kept the first row's control. Fix: per trial keep only the visit closest to week 52 (ties: earlier file row,
the same rule as BQ26/BQ28), then sum the drug arms at that visit vs the control at that visit. Checked without outcomes:
40 and 26 trials, one control per trial at the chosen visit. Method and rules otherwise unchanged.
Run: FOREGROUND from 03:05 UTC (03:23 slot).
