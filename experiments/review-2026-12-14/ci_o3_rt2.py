"""Trial-level bootstrap CIs for two confirmatory tests the paper calls underpowered (post hoc, descriptive).
Usage (repo root): python3 -I experiments/review-2026-12-14/ci_o3_rt2.py
- O3 (phase-3 term vs shipped pooled prior M1, time-forward): ratio IV-MSE(P1)/IV-MSE(M1). Input: o3_predictions_rerun.csv,
  regenerated on 2026-12-14 by run_o3.py from the committed code and data (the rerun matched the committed o3_result.json
  in every number; only run time and git head differ). The committed run did not save per-arm predictions (csv is git-ignored).
- RT-2 (control-rate meta-regression vs the best trivial baseline, leave-one-trial-out): ratio IV-MSE(M1)/min(IV-MSE(B1), IV-MSE(B2)),
  input the committed rt2_predictions.csv (spec primary).
10,000 resamples of whole trials, seed 20261214. A ratio below 1 favours the refinement."""
import numpy as np, pandas as pd
rng = np.random.default_rng(20261214)
def boot(d, stat, B=10000):
    trials = d.trial.unique(); g = {t: d[d.trial == t] for t in trials}
    vals = [stat(pd.concat([g[t] for t in rng.choice(trials, len(trials))])) for _ in range(B)]
    return stat(d), np.percentile(vals, [2.5, 97.5]), float(np.mean(np.array(vals) < 1))
def ivmse(d, col, y, w): return float((w(d) * (d[y] - d[col]) ** 2).sum() / w(d).sum())
o3 = pd.read_csv('experiments/review-2026-12-14/o3_predictions_rerun.csv'); o3 = o3[o3['mode'] == 'tf']
w3 = lambda d: 1 / d.se_obs ** 2
r3 = lambda d: ivmse(d, 'P1', 'obs', w3) / ivmse(d, 'M1', 'obs', w3)
print(f"O3 check: IV-MSE M1 {ivmse(o3,'M1','obs',w3):.4f} P1 {ivmse(o3,'P1','obs',w3):.4f} (committed 0.1606, 0.1674)")
for name, d in [('combined', o3), ('LN', o3[o3.stratum == 'LN']), ('SLE', o3[o3.stratum == 'SLE'])]:
    r, ci, p = boot(d, r3)
    print(f"O3 {name}: trials {d.trial.nunique()} ratio P1/M1 {r:.3f} (95% CI {ci[0]:.3f} to {ci[1]:.3f}); share of resamples < 1: {p:.2f}")
rt2 = pd.read_csv('experiments/lumen-bench/control-arm/rt2_predictions.csv'); rt2 = rt2[rt2.spec == 'primary']
w2 = lambda d: 1 / d.se2
r2 = lambda d: ivmse(d, 'M1', 'y', w2) / min(ivmse(d, 'B1', 'y', w2), ivmse(d, 'B2', 'y', w2))
print(f"RT-2 check: IV-MSE M1 {ivmse(rt2,'M1','y',w2):.4f} B1 {ivmse(rt2,'B1','y',w2):.4f} B2 {ivmse(rt2,'B2','y',w2):.4f} (committed 0.236, 0.227, 0.223)")
for name, d in [('combined', rt2), ('LN', rt2[rt2.stratum == 'LN']), ('SLE', rt2[rt2.stratum == 'SLE'])]:
    r, ci, p = boot(d, r2)
    print(f"RT-2 {name}: trials {d.trial.nunique()} ratio M1/best {r:.3f} (95% CI {ci[0]:.3f} to {ci[1]:.3f}); share of resamples < 1: {p:.2f}")
