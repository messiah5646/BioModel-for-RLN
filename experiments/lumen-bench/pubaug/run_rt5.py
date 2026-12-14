"""RT5: journal-augmented time-forward test of the pooled prior (PREREG-RT5.md, commit 0fda5ec).

Written and committed BEFORE any PubMed search for RT5, so the analysis code is fixed before the data.
Run from the repo root:  python3 -I experiments/lumen-bench/pubaug/run_rt5.py
With an empty pubaug_table.csv it must reproduce RT-1 S3 exactly (combined ratio 0.716); --selftest checks that.

Scoring is RT-1's own code: run_rt1.score_stratum on the augmented tables, subset 'all' (= S3).
Implementation choices fixed here, before data:
- Trial date: ClinicalTrials.gov resultsFirstPostDate where the trial has posted results in the committed snapshot
  (as RT-1); otherwise the row's pub_date. A PubMed date with no day is taken as the 1st of its month.
- A journal-only trial without an NCT id is keyed 'PMID:<pmid>'.
- "LN without voclosporin" removes the voclosporin trials from the data, so no later forecast uses them
  (the refitted version the paper reports since v0.5.2).
- "Journal-only trials alone": the journal-only trials' rows from the full time-forward run.
- S1 (earliest public date) needs public_dates.csv (nct,first_public_date) for the registry trials; if that file
  is absent, S1 is reported as not run.
- UNDERPOWERED counts journal-only trials in pubaug_table.csv that pass check_quotes.py, before burn-in.
Research only. Not clinical guidance.
"""
import sys, os, json
import numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'lumen-bench', 'timeforward'))
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'lumen-bench'))
import run_rt1 as rt1                      # shipped RT-1 code, unchanged
from lumen_forecast import load
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ['trial', 'nct', 'arm', 'molecule', 'target', 'cls', 'week', 'r_drug', 'n_drug', 'r_ctrl', 'n_ctrl',
        'measure_drug', 'measure_ctrl', 'source', 'pmid', 'pub_date', 'quote', 'stratum']

def norm_date(s):
    s = str(s).strip()
    return s + '-01' if len(s) == 7 else s

def read_aug(path):
    if not os.path.exists(path):
        return pd.DataFrame(columns=COLS + ['lor', 'se'])
    P = load(path)
    missing = [c for c in COLS if c not in P.columns]
    assert not missing, f'pubaug_table.csv missing columns {missing}'
    P['pub_date'] = P.pub_date.map(norm_date)
    P['nct'] = [n if isinstance(n, str) and n.startswith('NCT') else f'PMID:{int(p)}' for n, p in zip(P.nct, P.pmid)]
    for _, r in P.iterrows():
        assert r.stratum in ('LN', 'SLE'), r.stratum
        assert r.week <= rt1.CFG[r.stratum]['late_max'], f'{r.trial}: week {r.week} beyond the stratum limit'
        assert min(r.n_drug, r.n_ctrl) >= 10, f'{r.trial}: arm under 10'
    old = set(rt1.LN.nct) | set(rt1.SLE.nct)
    clash = sorted(set(P.nct) & old)
    assert not clash, f'already in the registry tables: {clash}'
    assert not (set(P.trial) & (set(rt1.LN.trial) | set(rt1.SLE.trial))), 'trial name clash with registry tables'
    return P

def dates_for(P):
    for nct, d in P[['nct', 'pub_date']].drop_duplicates().itertuples(index=False):
        if not rt1.DATE.get(nct):
            rt1.DATE[nct] = d

def score(LN, SLE):
    rows = rt1.score_stratum(LN, 'LN', 'tf') + rt1.score_stratum(SLE, 'SLE', 'tf')
    D = pd.DataFrame(rows)
    return D[D.subset == 'all'].copy()

def ivmse(d, m):
    w = 1 / d.se_obs ** 2
    return float((w * (d.obs - d[m]) ** 2).sum() / w.sum())

def summary(d, boot=True, seed=20261214, B=10000):
    if not len(d):
        return dict(n_trials=0, n_arms=0)
    m0, m1 = ivmse(d, 'M0'), ivmse(d, 'M1')
    out = dict(n_trials=int(d.trial.nunique()), n_arms=int(len(d)), ivmse_M0=round(m0, 4), ivmse_M1=round(m1, 4),
               ratio=round(m1 / m0, 3))
    if boot:
        rng = np.random.default_rng(seed); tr = d.trial.unique(); g = {t: d[d.trial == t] for t in tr}
        r = []
        for _ in range(B):
            s = pd.concat([g[t] for t in rng.choice(tr, len(tr), replace=True)])
            r.append(ivmse(s, 'M1') / ivmse(s, 'M0'))
        lo, hi = np.percentile(r, [2.5, 97.5])
        out.update(ci_lo=round(float(lo), 3), ci_hi=round(float(hi), 3), share_ratio_ge_1=round(float(np.mean(np.array(r) >= 1)), 3))
    return out

def run(aug_path, write=True):
    if os.path.exists(aug_path):   # no scoring until every number matches its quote
        import subprocess
        rc = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'check_quotes.py'), aug_path]).returncode
        assert rc == 0, 'check_quotes.py failed: fix rows by re-reading the source, then rerun'
    base_dates = dict(rt1.DATE)
    P = read_aug(aug_path); dates_for(P)
    journal = set(P.trial)
    LN = pd.concat([rt1.LN, P[P.stratum == 'LN']], ignore_index=True); LN['stratum'] = 'LN'
    SLE = pd.concat([rt1.SLE, P[P.stratum == 'SLE']], ignore_index=True); SLE['stratum'] = 'SLE'
    A = score(LN, SLE)
    out = dict(prereg='experiments/lumen-bench/pubaug/PREREG-RT5.md', journal_only_trials_included=sorted(journal))
    out['primary_combined'] = summary(A)
    pr = out['primary_combined']
    if len(journal) < 5:
        out['verdict'] = f'UNDERPOWERED ({len(journal)} journal-only trials; descriptive only, headline label unchanged)'
    elif pr['ratio'] >= 1:
        out['verdict'] = 'FAIL'
    elif pr['ci_hi'] < 1:
        out['verdict'] = 'PASS'
    else:
        out['verdict'] = 'INCONCLUSIVE'
    out['secondary_LN'] = summary(A[A.stratum == 'LN'])
    out['secondary_SLE'] = summary(A[A.stratum == 'SLE'])
    LNv = LN[LN.molecule.str.lower() != 'voclosporin']
    out['secondary_LN_without_voclosporin_refitted'] = summary(score(LNv, SLE.iloc[0:0]))
    J = A[A.trial.isin(journal)]
    out['secondary_journal_only'] = summary(J)
    pdp = os.path.join(HERE, 'public_dates.csv')
    if os.path.exists(pdp):
        pdates = pd.read_csv(pdp).set_index('nct').first_public_date.map(norm_date).to_dict()
        for k, v in pdates.items():
            if rt1.DATE.get(k) and v < rt1.DATE[k]:
                rt1.DATE[k] = v
        out['S1_earliest_public_date'] = summary(score(LN, SLE))
    else:
        out['S1_earliest_public_date'] = 'not run (public_dates.csv absent)'
    rt1.DATE.clear(); rt1.DATE.update(base_dates)
    if write:
        A.to_csv(os.path.join(HERE, 'rt5_predictions.csv'), index=False)
        json.dump(out, open(os.path.join(HERE, 'rt5_result.json'), 'w'), indent=1, default=str)
    return out

if __name__ == '__main__':
    if '--selftest' in sys.argv:
        o = run(os.path.join(HERE, '__no_such_file__.csv'), write=False)
        c = o['primary_combined']
        print(json.dumps(c))
        assert c['n_trials'] == 50 and abs(c['ratio'] - 0.716) < 0.0015, 'does not reproduce RT-1 S3'
        print('selftest ok: empty augmentation reproduces RT-1 S3')
    else:
        print(json.dumps(run(os.path.join(HERE, 'pubaug_table.csv')), indent=1, default=str))
