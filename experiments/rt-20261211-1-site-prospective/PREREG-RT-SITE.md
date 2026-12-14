# PREREG RT-20261211-1 (round 379, 2026-12-11 ~12:58 UTC): prospective test of the EXPLORATORY US-site term (H-SITE)

New value: the only test of H-SITE on trials that played no part in choosing or fitting it (reviewer route; BQ30/BQ30F were
selection-contaminated: 1 of 5 modifiers, Bonferroni p 0.095).
Decision: PASS -> H-SITE becomes an Emerging, prospectively validated optional term. FAIL, or fewer than 10 scored trials by
2029-12-31 -> drop H-SITE (rule 8 entry; site_mix.py stays only as a record).

Count (done this round, rule: park if < 10): SRI-4-type frozen unreported trials = 16, no overlap.
- W1-SLE frozen_2026-11-26.json, 5: NCT05039840, NCT05624749, NCT05639114, NCT05648500, NCT05672576.
- W3 batch 1, 11: NCT06535412, NCT06791772, NCT06859931, NCT07299422, NCT07311200, NCT07405970, NCT07409181, NCT07438496,
  NCT07447986, NCT07509892, NCT07760155.
None has posted results (the W1/W3 checks; re-confirmed at freeze).

Freeze (run 2, >= 1 h after this commit, i.e. from 14:00 UTC; write-once JSON in this folder, md5 in
experiments/lumen-bench/prospective/FROZEN-MD5.tsv):
- For each trial, record the US share of listed sites via the Clinical Trials connector (get_trial_details, locations) at
  freeze time, with the site count. Trials with no listed sites are frozen as "no share" and excluded from scoring.
- Forecasts frozen side by side: M0 = shipped pooled forecast `drug_effect.forecast(molecule, target, "sri4")` OR;
  M1 = `site_mix.adjusted(share)` OR (the BQ30 meta-regression at that share, code md5 v4.26).
- Disclosure: site lists can change while trials run. The freeze uses the share at freeze time, and that is what is scored.

Scoring (at each W1 scoring look; nothing scored before 10 trials report):
- Observed log OR at the trial's primary SRI-4 visit, extracted with `lumen extract` (frozen rules).
- PASS if IV-weighted MSE(M1) <= 0.90 x IV-MSE(M0) AND the paired bootstrap (2,000 resamples over trials, seed 1) 95% CI of
  [weighted SE(M1) - weighted SE(M0)] lies entirely below 0. Otherwise FAIL. Rule 2b: null (log OR 0) is reported too.
Power (rule 9(iv)): not computable without outcomes. At n 10-16, only a large gain can pass the CI rule; a FAIL is weak
evidence of no effect and is labelled so.

## Addendum 1 (round 381, 2026-12-11 ~14:30 UTC, before the freeze): site source; clock restarts
The connector returns whole trial records (about 90 sites each); counting 16 of them by hand is error-prone. Source change:
site shares are computed by script from the committed CT.gov records already in the repo (W1-SLE raw/ctgov_sle_p1.json,
captured 2026-11-26; W3 sources/ and raw/, captured 2026-11-28), with `United States` sites over all listed sites (Puerto Rico
counted as listed, i.e. not US, as in BQ30).
Spot check against the connector today (14:23 UTC): NCT05039840 22/73 and NCT05624749 15/90. Both match the snapshot exactly.
Disclosure: 6 W3 trials list only 1-2 sites (early registrations), so their shares (0) may change as sites open. The frozen share
is the one scored, as pre-registered. No other change. Freeze run FOREGROUND from 15:35 UTC (15:53 slot).
