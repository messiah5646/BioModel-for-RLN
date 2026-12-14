"""Post hoc, descriptive (not pre-registered): does the RT5 headline depend on whether a trial reached a journal?

Groups the 57 scored RT5 trials by publication status, using files already committed:
  J  = journal-only trials added by RT5 (pubaug_table.csv)
  RP = registry trials with a result paper found by the S1 PubMed [si] search (public_dates.csv, pmid present)
  RU = registry trials with no such paper found
A second pass searched PubMed by drug name for every RU trial (done after the first grouping was seen).
It found result papers not tagged with their NCT number for three RU trials; SECOND_PASS moves them to RP.
It also showed that the [si] hit for AURA-LV (NCT02141672) is the guselkumab LN paper, not AURA-LV;
AURA-LV stays in RP on its own paper (PMID 30420324). Both groupings are printed.
For each group: IV-weighted mean observed log OR (drug vs control) and the pooled/null error ratio.
CIs: whole-trial bootstrap, 10,000 resamples, seed 20261214. Run from repo root:
  python3 -I experiments/review-2026-12-14/pubdir_check.py
Research only. Not clinical guidance.
"""
import os, numpy as np, pandas as pd
D = 'experiments/lumen-bench/pubaug'
P = pd.read_csv(os.path.join(D, 'rt5_predictions.csv'))
J = set(pd.read_csv(os.path.join(D, 'pubaug_table.csv')).trial)
pdts = pd.read_csv(os.path.join(D, 'public_dates.csv')).set_index('nct')
def grp(r):
    if r.trial in J: return 'J'
    pm = pdts.pmid.get(r.nct)
    return 'RP' if pd.notna(pm) and str(pm).strip() else 'RU'
P['w'] = 1 / P.se_obs**2
def stats(d):
    w = d.w
    return dict(mean_logOR=float((w*d.obs).sum()/w.sum()),
                ratio=float((w*(d.obs-d.M1)**2).sum()/(w*(d.obs-d.M0)**2).sum()))
def report():
  # per-trial sums make the whole-trial bootstrap fast; identical to resampling rows trial by trial
  rng = np.random.default_rng(20261214)
  out = []
  for g, d in [('all', P)] + list(P.groupby('grp')):
    T = d.assign(wy=d.w*d.obs, e1=d.w*(d.obs-d.M1)**2, e0=d.w*(d.obs-d.M0)**2).groupby('trial')[['w','wy','e1','e0']].sum().to_numpy()
    s = stats(d)
    idx = rng.integers(0, len(T), size=(10000, len(T)))
    S = T[idx].sum(axis=1)
    bm, br = S[:,1]/S[:,0], S[:,2]/S[:,3]
    out.append(f"{g:4s} trials={len(T):2d} arms={len(d):3d} mean_logOR={s['mean_logOR']:.2f} ({np.percentile(bm,2.5):.2f} to {np.percentile(bm,97.5):.2f})  ratio={s['ratio']:.2f} ({np.percentile(br,2.5):.2f} to {np.percentile(br,97.5):.2f})")
  print('\n'.join(out))
SECOND_PASS = {'NCT00626197': '23740801',   # BELONG, ocrelizumab LN, Arthritis Rheum 2013
               'NCT01135459': '23172751',   # CEP-33457 = Lupuzor/P140 phase IIb, Ann Rheum Dis 2013
               'NCT02660944': '38325898'}   # RSLV-132 phase 2a, Lupus Sci Med 2024
for label, sp in [('first pass ([si] tag only)', {}), ('after second pass (drug-name search)', SECOND_PASS)]:
    P['grp'] = P.apply(lambda r: 'RP' if r.nct in sp else grp(r), axis=1)
    print('##', label); report()

