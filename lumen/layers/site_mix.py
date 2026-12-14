"""EXPLORATORY US-site-share adjustment for SRI-4 drug_effect forecasts (H-SITE, round 377; relabelled round 378, R-20261211-1).
Outside the shipped forecast: only returned when drug_effect.forecast(..., exploratory=True, us_site_share=x) is called.

Evidence: BQ30 (round 373) in-sample, SRI-4 k 40: OR all-US vs no-US sites 0.52 (CI 0.30-0.90, p 0.019); BICLA k 26 not
replicated (1.00). BQ30F (round 376) time-forward, 20 held-out SRI-4 trials: IV-MSE 0.889x the pooled prior (threshold 0.90;
post hoc bootstrap 0.81-1.02); BICLA 1.07x (no gain). Within-target estimate 0.52 (23 trials, 8 targets).
Rows as BQ30: per trial, the visit closest to week 52, drug arms summed vs the shared control; DL random-effects
meta-regression of log OR on the US share of CT.gov-listed sites.
"""
from __future__ import annotations
import csv, gzip, json, math
from collections import Counter
import numpy as np
from ..provenance import verify

LABEL = ("EXPLORATORY: 1 of 5 modifiers on the same 40 SRI-4 trials (BQ26-BQ30; BQ30 p 0.019, Bonferroni p 0.095); "
         "held-out trials also used for covariate selection; bootstrap includes no gain (BQ30F ratio 0.889, 0.81-1.02); "
         "BICLA not replicated. Not part of the forecast; awaits prospective test RT-20261211-1.")
_FIT = None


def _rows():
    ct = {s['protocolSection']['identificationModule']['nctId']: s
          for s in json.load(gzip.open(verify('data/real/ctgov/lupus_with_results.json.gz')))}
    rows = list(csv.DictReader(open(verify('experiments/lumen-bench/sle/sri4_table.csv'))))
    best = {}
    for i, r in enumerate(rows):
        k = (abs(int(r['week']) - 52), i)
        if r['nct'] not in best or k < best[r['nct']]:
            best[r['nct']] = k
    T = {}
    for r in rows:
        if int(r['week']) != int(rows[best[r['nct']][1]]['week']):
            continue
        t = T.setdefault(r['nct'], {'rd': 0, 'nd': 0, 'rc': int(r['r_ctrl']), 'nc': int(r['n_ctrl']), 'arms': set()})
        if r['arm'] in t['arms']:
            continue
        t['arms'].add(r['arm']); t['rd'] += int(r['r_drug']); t['nd'] += int(r['n_drug'])
    out = []
    for n, t in T.items():
        a, b, c, d = t['rd'] + .5, t['nd'] - t['rd'] + .5, t['rc'] + .5, t['nc'] - t['rc'] + .5
        L = ct[n]['protocolSection']['contactsLocationsModule']['locations']
        cc = Counter(l.get('country') for l in L)
        out.append((cc.get('United States', 0) / sum(cc.values()), math.log(a * d / (b * c)), 1/a + 1/b + 1/c + 1/d))
    return out


def fit():
    """DL meta-regression of log OR on US site share. Returns coef, covariance, tau2, k."""
    global _FIT
    if _FIT is None:
        R = _rows(); x = np.array([r[0] for r in R]); y = np.array([r[1] for r in R]); v = np.array([r[2] for r in R])
        X = np.c_[np.ones_like(x), x]

        def wls(t2):
            W = np.diag(1 / (v + t2)); C = np.linalg.inv(X.T @ W @ X); return C @ X.T @ W @ y, C, W
        b, C, W = wls(0.0); Q = float((y - X @ b) @ W @ (y - X @ b)); P = W - W @ X @ C @ X.T @ W
        t2 = max(0.0, (Q - (len(y) - 2)) / np.trace(P)); b, C, _ = wls(t2)
        _FIT = (b, C, t2, len(y))
    return _FIT


def adjusted(us_share: float) -> dict:
    if not 0.0 <= us_share <= 1.0:
        raise ValueError("us_site_share must be between 0 and 1")
    b, C, t2, k = fit(); xv = np.array([1.0, us_share])
    m = float(xv @ b); se = math.sqrt(float(xv @ C @ xv))
    return {"us_site_share": us_share, "OR": round(math.exp(m), 2),
            "OR_95_mean": [round(math.exp(m - 1.96 * se), 2), round(math.exp(m + 1.96 * se), 2)],
            "OR_all_US_vs_none": round(math.exp(float(b[1])), 3), "k_trials": k, "label": LABEL}
