"""Robustness of the time-forward pooled-vs-null headline (RT-1 secondary S3). Post hoc, descriptive.
Usage: python3 experiments/review-2026-12-12/robustness.py experiments/lumen-bench/timeforward/rt1_predictions.csv
NOTE (2026-12-14): the drop-one checks here keep every other forecast as it was (the dropped trial still informs later forecasts).
The refitted version, which rebuilds every forecast without the dropped data, is experiments/review-2026-12-14/independent_rt1.py
and is the one the paper reports.
1. Leave-one-trial-out influence: the error ratio pooled/null with each trial dropped.
2. Trial-level bootstrap SE of the log error ratio, and the number of trials needed for 80% power to show
   the observed ratio (two-sided 5%), assuming SE scales as 1/sqrt(trials). Reads only the committed prediction file."""
import sys, math, numpy as np, pandas as pd
df = pd.read_csv(sys.argv[1]); df = df[(df['mode'] == 'tf') & (df['subset'] == 'all')].copy()
df['w'] = 1 / df.se_obs**2
def ratio(d):
    w = d.w; return float((w*(d.obs-d.M1)**2).sum() / (w*(d.obs-d.M0)**2).sum())
rng = np.random.default_rng(20261212)
for name, d in [('LN', df[df.stratum == 'LN']), ('SLE', df[df.stratum == 'SLE']), ('combined', df)]:
    trials = list(d.trial.unique()); r = ratio(d)
    drops = sorted(((ratio(d[d.trial != t]), t) for t in trials))
    g = {t: d[d.trial == t] for t in trials}
    logs = [math.log(ratio(pd.concat([g[t] for t in rng.choice(trials, len(trials))]))) for _ in range(10000)]
    se = float(np.std(logs, ddof=1)); need = len(trials) * (se / (abs(math.log(r)) / 2.8))**2
    share = {t: float((g[t].w*((g[t].obs-g[t].M0)**2-(g[t].obs-g[t].M1)**2)).sum()) for t in trials}
    tot = sum(share.values()); top = sorted(share.items(), key=lambda x: -x[1])[:3]
    print(f"{name}: trials {len(trials)} ratio {r:.3f} | drop-one range {drops[0][0]:.3f} (without {drops[0][1]}) to {drops[-1][0]:.3f} (without {drops[-1][1]}) "
          f"| ratio >= 1 after one drop: {sum(x >= 1 for x, _ in drops)} of {len(trials)} | SE(log ratio) {se:.3f} "
          f"| trials needed for 80% power at this ratio ~{need:.0f} | top contributors to pooled's gain: "
          + ", ".join(f"{t} {100*v/tot:.0f}%" for t, v in top))

# 3. Leave-one-molecule-out: drop every trial of one molecule (same-drug trials are not independent).
print("leave-one-molecule-out (descriptive; scores held fixed, forecasts not refitted):")
for name, d in [('LN', df[df.stratum == 'LN']), ('SLE', df[df.stratum == 'SLE']), ('combined', df)]:
    mols = d.groupby('molecule').trial.nunique(); multi = list(mols[mols > 1].index)
    rs = sorted(((ratio(d[d.molecule != m]), m, int(mols[m])) for m in mols.index))
    print(f"  {name}: range {rs[0][0]:.3f} (without {rs[0][1]}) to {rs[-1][0]:.3f} (without {rs[-1][1]}, {rs[-1][2]} trials); "
          f"ratio >= 1 after one molecule dropped: {sum(r >= 1 for r, _, _ in rs)} of {len(rs)}; molecules with >1 trial: {', '.join(multi) or 'none'}")
