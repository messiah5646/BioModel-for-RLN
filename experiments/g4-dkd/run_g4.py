"""G4 round 198: time-forward transfer test of the shipped pooled relative-effect prior to diabetic kidney disease.
Implements experiments/g4-dkd/PREREG-G4.md (commit 034aa77) = PREREG-G2 logic (run_g2.py copied, paths/seed changed,
S2/S5/S6 secondaries added per PREREG-G4 s10). iv()/dl() are the shipped lumen_forecast functions;
prior() and ivmse() follow run_rt1.py (md5 2880d4cd...) with one row per arm (no week structure in G2).
Run from repo root: python3 -I experiments/g4-dkd/run_g4.py.  Write-once result. Research only."""
import sys, os, json
import numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'lumen-bench')); sys.path.insert(0, os.path.join(ROOT, 'scripts', 'provenance'))
from lumen_forecast import iv, dl
from stamp import stamp
OUT = os.path.join(ROOT, 'experiments', 'g4-dkd', 'g4_result.json')
X = pd.read_csv(os.path.join(ROOT, 'experiments', 'g4-dkd', 'extraction_g4.csv'))
DROPPED = X[X.method == 'drop'][['nct', 'molecule', 'note']].to_dict('records')
R = X[X.method != 'drop'].copy(); R['lor'] = R.lor.astype(float); R['se'] = R.se.astype(float)
R['date'] = pd.to_datetime(R.date)

def prior(train):
    mu, semu = iv(train.lor, train.se); t2 = dl(train.lor.values, train.se.values)
    return mu, t2 + semu ** 2

def score(R, mode):
    rows = []; T = R[['nct', 'date']].drop_duplicates()
    for _, tr in T.iterrows():
        tt = T[T.date < tr.date].nct if mode == 'tf' else T[T.nct != tr.nct].nct
        train = R[R.nct.isin(tt)]
        if train.nct.nunique() < 5: continue   # burn-in: 5 earlier trials
        mu, v = prior(train)
        for _, a in R[R.nct == tr.nct].iterrows():
            same = train[train.molecule == a.molecule]
            c0 = iv(same.lor, same.se)[0] if len(same) else np.nan
            rows.append(dict(nct=a.nct, molecule=a.molecule, arm=a.arm, date=str(a.date.date()), n_train=int(train.nct.nunique()),
                             obs=a.lor, se_obs=a.se, M1=mu, v_M1=v, M0=0.0, C0=c0, Bstar=c0 if len(same) else 0.0))
    return pd.DataFrame(rows)

def ivmse(d, m):
    d = d[d[m].notna()]; w = 1 / d.se_obs ** 2
    return float((w * (d.obs - d[m]) ** 2).sum() / w.sum())

def boot(d, a, b, B=2000, seed=20261204):
    rng = np.random.default_rng(seed); tr = d.nct.unique(); out = []
    for _ in range(B):
        s = rng.choice(tr, len(tr), replace=True)
        dd = pd.concat([d[d.nct == t] for t in s]); out.append(ivmse(dd, a) - ivmse(dd, b))
    return [round(float(np.percentile(out, 2.5)), 4), round(float(np.percentile(out, 97.5)), 4)]

def summarise(d, label, decide=False):
    o = dict(label=label, n_trials=int(d.nct.nunique()), n_arms=int(len(d)), trials=sorted(d.nct.unique().tolist()))
    if not len(d): return o
    for m in ['M1', 'M0', 'Bstar']: o['ivmse_' + m] = round(ivmse(d, m), 4)
    c = d[d.C0.notna()]; o['C0_subset_trials'] = int(c.nct.nunique())
    if len(c): o['C0_subset'] = dict(ivmse_C0=round(ivmse(c, 'C0'), 4), ivmse_M1=round(ivmse(c, 'M1'), 4))
    o['ratio_M1_M0'] = round(o['ivmse_M1'] / o['ivmse_M0'], 3); o['ratio_M1_Bstar'] = round(o['ivmse_M1'] / o['ivmse_Bstar'], 3)
    o['boot95_M1_minus_M0'] = boot(d, 'M1', 'M0'); o['boot95_M1_minus_Bstar'] = boot(d, 'M1', 'Bstar')
    half = 1.96 * np.sqrt(d.v_M1 + d.se_obs ** 2); o['coverage95_M1'] = round(float(((d.obs - d.M1).abs() <= half).mean()), 3)
    if decide:
        if o['n_trials'] < 8: v = 'UNDERPOWERED'
        elif (o['ivmse_M1'] >= 1.10 * o['ivmse_M0'] or o['ivmse_M1'] >= 1.10 * o['ivmse_Bstar'] or
              (o['C0_subset_trials'] >= 3 and o['C0_subset']['ivmse_M1'] >= 1.10 * o['C0_subset']['ivmse_C0'])): v = 'FAIL'
        elif (o['ivmse_M1'] <= 0.90 * o['ivmse_M0'] and o['ivmse_M1'] <= 0.90 * o['ivmse_Bstar'] and
              o['boot95_M1_minus_M0'][1] < 0 and o['boot95_M1_minus_Bstar'][1] < 0): v = 'PASS'
        else: v = 'INCONCLUSIVE'
        o['verdict'] = v
    return o

def main():
    if os.path.exists(OUT): sys.exit('write-once: g4_result.json exists')
    tf, lo = score(R, 'tf'), score(R, 'loto')
    out = dict(prereg='experiments/g4-dkd/PREREG-G4.md', count_extractable_trials=int(R.nct.nunique()),
               count_dropped=len(DROPPED), dropped=DROPPED)
    out['primary'] = summarise(tf, 'time-forward, results-first-posted order, burn-in 5', decide=True)
    out['primary_descriptive_note'] = 'numbers below n 8 are descriptive only (PREREG s7)'
    out['S1_loto'] = summarise(lo, 'leave-one-trial-out')
    t3 = tf.copy(); t3['w'] = 1 / t3.se_obs ** 2
    g = t3.groupby('nct').apply(lambda x: pd.Series(dict(obs=(x.w * x.obs).sum() / x.w.sum(), se_obs=1 / np.sqrt(x.w.sum()),
        M1=x.M1.iloc[0], v_M1=x.v_M1.iloc[0], M0=0.0, C0=x.C0.iloc[0], Bstar=x.Bstar.iloc[0]))).reset_index()
    out['S3_one_row_per_trial'] = summarise(g, 'time-forward, IV mean of arms per trial')
    a1 = set(X[X.first_primary_albuminuria == 1].nct)
    out['S2_first_primary_albuminuria'] = summarise(tf[tf.nct.isin(a1)], 'time-forward, test trials whose FIRST primary is albuminuria')
    R5 = R[R.date >= '2019-01-01']
    out['S5_posted_2019_on'] = summarise(score(R5, 'tf'), 'time-forward, training and test results-posted >= 2019')
    S6X = ['NCT04492722', 'NCT04170543', 'NCT05182840', 'NCT04595370']
    out['S6_without_SGLT2i_addon'] = summarise(score(R[~R.nct.isin(S6X)], 'tf'), 'time-forward, add-on-to-SGLT2i trials removed')
    out['D1S_without_NCT04736628'] = summarise(score(R[R.nct != 'NCT04736628'], 'tf'),
        'time-forward, catalogue error NCT04736628 (non-diabetic CKD) removed (DEVIATIONS-G4 D1)', decide=True)
    tf.to_csv(os.path.join(ROOT, 'experiments', 'g4-dkd', 'g4_predictions.csv'), index=False)
    out = stamp(out, prereg='experiments/g4-dkd/PREREG-G4.md')
    json.dump(out, open(OUT, 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))

if __name__ == '__main__':
    main()
