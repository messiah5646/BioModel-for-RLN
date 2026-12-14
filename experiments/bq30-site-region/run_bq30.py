"""BQ30: does the share of US trial sites modify the drug-vs-placebo effect? PREREG-BQ30.md. Reuses BQ29 code (addendum-1 visit rule)."""
import collections
import csv, gzip, json, math, sys
import numpy as np
from scipy import stats
R = 'experiments/lumen-bench/sle/'
ct = {s['protocolSection']['identificationModule']['nctId']: s for s in json.load(gzip.open('data/real/ctgov/lupus_with_results.json.gz'))}
def us_share(nct):
    L = ct[nct]['protocolSection']['contactsLocationsModule']['locations']
    c = collections.Counter(l.get('country') for l in L); return c.get('United States', 0) / sum(c.values())
def start_year(nct):
    d = ct[nct]['protocolSection']['statusModule']['startDateStruct']['date']
    y, m = int(d[:4]), int(d[5:7]) if len(d) >= 7 else 6
    return y + (m - 0.5) / 12
def trials(f):
    # Addendum 1 (audit r370): the tables hold several visits per arm. Per trial keep only the visit closest to week 52
    # (ties: earlier file row), then sum the drug arms at that visit vs the control at that visit.
    rows = list(csv.DictReader(open(R + f)))
    best = {}
    for i, r in enumerate(rows):
        key = (abs(int(r['week']) - 52), i)
        if r['nct'] not in best or key < best[r['nct']]: best[r['nct']] = key
    T = {}
    for i, r in enumerate(rows):
        if int(r['week']) != int(rows[best[r['nct']][1]]['week']): continue
        t = T.setdefault(r['nct'], {'rd': 0, 'nd': 0, 'rc': int(r['r_ctrl']), 'nc': int(r['n_ctrl']), 'arms': set()})
        if r['arm'] in t['arms']: continue   # one row per arm
        t['arms'].add(r['arm']); t['rd'] += int(r['r_drug']); t['nd'] += int(r['n_drug'])
    out = []
    for n, t in T.items():
        a, b, c, d = t['rd'] + .5, t['nd'] - t['rd'] + .5, t['rc'] + .5, t['nc'] - t['rc'] + .5
        out.append((n, us_share(n), math.log(a * d / (b * c)), 1/a + 1/b + 1/c + 1/d))
    return out
def dl_metareg(y, v, x):
    X = np.c_[np.ones_like(x), x]
    def fit(tau2):
        W = np.diag(1 / (v + tau2)); C = np.linalg.inv(X.T @ W @ X); b = C @ X.T @ W @ y
        return b, C, W
    b, C, W = fit(0.0); Q = float((y - X @ b) @ W @ (y - X @ b)); k = len(y)
    P = W - W @ X @ C @ X.T @ W
    tau2 = max(0.0, (Q - (k - 2)) / np.trace(P))
    b, C, _ = fit(tau2); return b, np.sqrt(np.diag(C)), tau2
res = {}
for name, f in [('SRI4_primary', 'sri4_table.csv'), ('BICLA_secondary', 'bicla_table.csv')]:
    T = trials(f); y = np.array([t[2] for t in T]); v = np.array([t[3] for t in T])
    x = np.array([t[1] for t in T])   # US site share 0..1
    b, se, tau2 = dl_metareg(y, v, x)
    s, lo, hi = b[1], b[1] - 1.96 * se[1], b[1] + 1.96 * se[1]; p = 2 * stats.norm.sf(abs(s / se[1]))
    if s < 0 and p < 0.05: verdict = 'SMALLER-IN-US'
    elif s > 0 and p < 0.05: verdict = 'LARGER-IN-US'
    elif lo >= math.log(1/1.5) and hi <= math.log(1.5): verdict = 'STABLE'
    else: verdict = 'INCONCLUSIVE'
    res[name] = dict(k=len(T), us_share_range=[round(min(t[1] for t in T), 2), round(max(t[1] for t in T), 2)],
                     OR_all_US_vs_none=round(math.exp(s), 3), CI=[round(math.exp(lo), 3), round(math.exp(hi), 3)],
                     p=round(p, 4), tau2=round(tau2, 4), OR_at_no_US_sites=round(math.exp(b[0]), 3), verdict=verdict)
    print(name, res[name])
json.dump(res, open('experiments/bq30-site-region/bq30_result.json', 'w'), indent=1)
