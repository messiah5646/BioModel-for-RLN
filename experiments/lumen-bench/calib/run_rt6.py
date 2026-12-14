"""RT6 (PREREG-RT6.md): track-record shrinkage M4 = b * M1, b learned time-forward from earlier scored arms.
Run from the repo root:  python3 -I experiments/lumen-bench/calib/run_rt6.py
Research only. Not clinical guidance.
"""
import sys, os, json
import numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'lumen-bench', 'pubaug'))
import run_rt5                      # imports run_rt1 as run_rt5.rt1; both unchanged
rt1 = run_rt5.rt1
HERE = os.path.dirname(os.path.abspath(__file__))
MIN_ARMS, SEED, B = 10, 20261214, 10000

def add_m4(A):
    A = A.copy(); A['w'] = 1 / A.se_obs ** 2
    bs = []
    for i, r in A.iterrows():
        E = A[A.date < r.date]                     # arms of strictly earlier trials, both strata
        if len(E) < MIN_ARMS:
            b = 1.0
        else:
            b = float((E.w * E.obs * E.M1).sum() / (E.w * E.M1 ** 2).sum())
            b = min(1.0, max(0.0, b))
        bs.append(b)
    A['b'] = bs; A['M4'] = A.b * A.M1
    return A

def ivmse(d, m):
    return float((d.w * (d.obs - d[m]) ** 2).sum() / d.w.sum())

def ratio_ci(d, num, den):
    T = d.assign(a=d.w * (d.obs - d[num]) ** 2, c=d.w * (d.obs - d[den]) ** 2).groupby('trial')[['a', 'c']].sum().to_numpy()
    r = ivmse(d, num) / ivmse(d, den)
    idx = np.random.default_rng(SEED).integers(0, len(T), size=(B, len(T)))
    S = T[idx].sum(axis=1); br = S[:, 0] / S[:, 1]
    lo, hi = np.percentile(br, [2.5, 97.5])
    return dict(n_trials=int(d.trial.nunique()), n_arms=int(len(d)), ratio=round(r, 3),
                ci_lo=round(float(lo), 3), ci_hi=round(float(hi), 3), share_ge_1=round(float((br >= 1).mean()), 3))

def main():
    out = dict(prereg='experiments/lumen-bench/calib/PREREG-RT6.md')
    A = add_m4(run_rt5.score(rt1.LN, rt1.SLE))                # primary: registry-only RT-1 S3
    p = ratio_ci(A, 'M4', 'M1'); out['primary_M4_over_M1'] = p
    out['verdict'] = 'FAIL' if p['ratio'] >= 1 else ('PASS' if p['ci_hi'] < 1 else 'INCONCLUSIVE')
    out['M4_over_M0'] = ratio_ci(A, 'M4', 'M0')
    out['M1_over_M0_check'] = ratio_ci(A, 'M1', 'M0')         # should reproduce RT-1 S3 (0.716)
    for st in ['LN', 'SLE']:
        out[f'M4_over_M1_{st}'] = ratio_ci(A[A.stratum == st], 'M4', 'M1')
    out['b_path'] = A.groupby('date').b.first().round(3).to_dict()
    A.to_csv(os.path.join(HERE, 'rt6_predictions_primary.csv'), index=False)
    # secondary: RT5 journal-augmented set
    base = dict(rt1.DATE)
    P = run_rt5.read_aug(os.path.join(ROOT, 'experiments/lumen-bench/pubaug/pubaug_table.csv')); run_rt5.dates_for(P)
    LN = pd.concat([rt1.LN, P[P.stratum == 'LN']], ignore_index=True); LN['stratum'] = 'LN'
    SLE = pd.concat([rt1.SLE, P[P.stratum == 'SLE']], ignore_index=True); SLE['stratum'] = 'SLE'
    A2 = add_m4(run_rt5.score(LN, SLE))
    rt1.DATE.clear(); rt1.DATE.update(base)
    out['secondary_augmented_M4_over_M1'] = ratio_ci(A2, 'M4', 'M1')
    out['secondary_augmented_M4_over_M0'] = ratio_ci(A2, 'M4', 'M0')
    json.dump(out, open(os.path.join(HERE, 'rt6_result.json'), 'w'), indent=1, default=str)
    print(json.dumps({k: v for k, v in out.items() if k != 'b_path'}, indent=1, default=str))

if __name__ == '__main__':
    main()
