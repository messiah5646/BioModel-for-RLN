# RESULT RT6: shrinking the pooled forecast by its own track record (2026-12-14)

**Verdict (by the locked rule): INCONCLUSIVE.** M4/M1 = 0.99 (95% CI 0.87 to 1.11), 50 trials, 93 arms. Shrinking did not reliably beat the plain pooled forecast, and did not do worse either. **M1 stays LUMEN's default forecast; M4 is reported as a row.** No evidence label changes.

PREREG: `PREREG-RT6.md` with `run_rt6.py` (commit 694c0ae, pushed 2026-12-14T05:17:06Z). Analysis run 06:17:42Z (60 min later; rule 12b). Code unchanged since the PREREG commit. Analyst not blind (see caveats).

## Results (IV-weighted MSE ratios; whole-trial bootstrap, 10,000 resamples, seed 20261214)

| Analysis | Ratio (95% CI) | Trials, arms | Share of resamples >= 1 |
|---|---|---|---|
| **Primary: M4 / M1, registry-only set** | **0.99 (0.87 to 1.11)** | 50, 93 | 0.42 |
| Check: M1 / M0 (reproduces RT-1 S3) | 0.72 (0.53 to 1.01) | 50, 93 | 0.03 |
| M4 / M0 | 0.71 (0.56 to 0.90) | 50, 93 | 0.004 |
| M4 / M1, LN | 1.05 (0.86 to 1.28) | 15, 22 | 0.67 |
| M4 / M1, SLE | 0.96 (0.82 to 1.11) | 35, 71 | 0.32 |
| M4 / M1, RT5 journal-augmented set | 1.01 (0.92 to 1.09) | 57, 102 | 0.61 |
| M4 / M0, RT5 journal-augmented set | 0.66 (0.53 to 0.81) | 57, 102 | 0.00 |

## The track-record factor b
- b = 1 (no shrinkage) until enough earlier arms existed; first below 1 on 2019-01-04 (0.77).
- After that it stayed between 0.57 and 0.77; at the last target trial (2026-11-12) it was 0.72.
- So, judged on earlier trials only, about 70% of the pooled effect actually showed up. That fits the publication split in `experiments/review-2026-12-14/pubdir_check.py`, but shrinking by that much did not improve the forecasts of the next trials.

## What this means in plain words
- The pooled forecast is too high on average, by roughly a third, and the size of that gap has been stable since 2019.
- Correcting for it does not measurably reduce forecast error, because most of the error is trial-to-trial scatter, not a shared overshoot.
- One secondary is worth noting but not leaning on: M4 vs null has a CI fully below 1 (0.71, 0.56 to 0.90), while M1 vs null touches 1 (0.72, 0.53 to 1.01). The point estimates are almost the same; the shrunk forecast is just less variable. This is a secondary, after an unblind design, so it does **not** change the headline label.

## Caveats and deviations
1. Analyst not blind: RT6 was designed after the post hoc publication split (declared in the PREREG).
2. Same trials as RT-1 and RT5; a sixth look at one dataset. Nothing here is a new sample.
3. LN alone has 15 trials; its ratio above 1 is within noise.
4. No deviations from the PREREG in data, model, order, bootstrap or pass rule.

Research only; not clinical guidance.
