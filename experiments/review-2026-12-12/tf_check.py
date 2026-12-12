"""Trial-clustered bootstrap CI for the time-forward pooled-vs-null comparison (RT-1 secondary S3).
Usage: python3 experiments/review-2026-12-12/tf_check.py experiments/lumen-bench/timeforward/rt1_predictions.csv
Post hoc, descriptive; reads only the committed RT-1 prediction file; seed fixed."""
import sys, numpy as np, pandas as pd
df = pd.read_csv(sys.argv[1])
df = df[(df['mode']=='tf') & (df['subset']=='all')].copy()
df['w'] = 1/df.se_obs**2
def ivmse(d, col): return float((d.w*(d.obs-d[col])**2).sum()/d.w.sum())
rng = np.random.default_rng(20261212)
out = {}
for name, d in [('LN', df[df.stratum=='LN']), ('SLE', df[df.stratum=='SLE']), ('combined', df)]:
    m0, m1 = ivmse(d,'M0'), ivmse(d,'M1')
    floor = float(len(d)/d.w.sum())   # expected IV-MSE from sampling noise alone if pred == true effect
    trials = d.trial.unique(); diffs=[]; ratios=[]
    g = {t: d[d.trial==t] for t in trials}
    for _ in range(10000):
        s = pd.concat([g[t] for t in rng.choice(trials, len(trials), replace=True)])
        a, b = ivmse(s,'M0'), ivmse(s,'M1'); diffs.append(b-a); ratios.append(b/a)
    lo, hi = np.percentile(diffs,[2.5,97.5]); rlo, rhi = np.percentile(ratios,[2.5,97.5])
    pos = float((d.obs>0).mean())
    print(f"{name}: arms {len(d)} trials {len(trials)} | IV-MSE null {m0:.4f} pooled {m1:.4f} | diff {m1-m0:+.4f} (95% CI {lo:+.4f} to {hi:+.4f}) | ratio {m1/m0:.2f} ({rlo:.2f}-{rhi:.2f}) | P(ratio>=1) {np.mean(np.array(ratios)>=1):.3f} | noise floor {floor:.4f} | share obs>0 {pos:.2f}")
