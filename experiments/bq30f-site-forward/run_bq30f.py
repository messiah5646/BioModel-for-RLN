"""BQ30-F: time-forward test of a US-site-share term vs the pooled prior. PREREG-BQ30F.md."""
import importlib.util, io, contextlib, json, math, csv
import numpy as np
spec = importlib.util.spec_from_file_location('b', 'experiments/bq30-site-region/run_bq30.py'); b = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(b)   # reuses trials(), us_share(), dl_metareg(); its own run output is discarded
def pooled(y, v):
    w = 1 / v; fe = (w * y).sum() / w.sum(); Q = (w * (y - fe) ** 2).sum(); C = w.sum() - (w ** 2).sum() / w.sum()
    t2 = max(0.0, (Q - (len(y) - 1)) / C); w = 1 / (v + t2); return (w * y).sum() / w.sum()
res = {}
for name, f in [('SRI4_primary', 'sri4_table.csv'), ('BICLA_secondary', 'bicla_table.csv')]:
    T = sorted(b.trials(f), key=lambda t: (b.start_year(t[0]), t[0]))
    k = len(T); h0 = k - k // 2   # held out: the latest half
    rows = []
    for i in range(h0, k):
        tr = [t for t in T[:i] if b.start_year(t[0]) < b.start_year(T[i][0])]   # addendum 1: strictly earlier start month
        y = np.array([t[2] for t in tr]); v = np.array([t[3] for t in tr]); x = np.array([t[1] for t in tr])
        be, _, _ = b.dl_metareg(y, v, x)
        rows.append(dict(nct=T[i][0], obs=T[i][2], v=T[i][3], null=0.0, M0=pooled(y, v), M1=be[0] + be[1] * T[i][1]))
    w = np.array([1 / r['v'] for r in rows])
    mse = {m: float((w * np.array([(r['obs'] - r[m]) ** 2 for r in rows])).sum() / w.sum()) for m in ['null', 'M0', 'M1']}
    ratio = mse['M1'] / mse['M0']
    verdict = 'SITE-TERM-HELPS' if (ratio <= 0.9 and mse['M1'] < mse['null']) else ('SITE-TERM-HURTS' if ratio >= 1.1 else 'NO-GAIN')
    res[name] = dict(k=k, held_out=len(rows), ivmse={m: round(x, 4) for m, x in mse.items()}, M1_over_M0=round(ratio, 3), verdict=verdict)
    print(name, res[name])
# descriptive confounding check (primary table): US-share slope with target fixed effects, targets with >= 2 trials
R = list(csv.DictReader(open('experiments/lumen-bench/sle/sri4_table.csv'))); tg = {r['nct']: r['target'] for r in R}
T = b.trials('sri4_table.csv'); from collections import Counter; c = Counter(tg[t[0]] for t in T)
S = [t for t in T if c[tg[t[0]]] >= 2]; G = sorted({tg[t[0]] for t in S})
X = np.array([[t[1]] + [1.0 if tg[t[0]] == g else 0.0 for g in G] for t in S]); y = np.array([t[2] for t in S]); W = np.diag([1 / t[3] for t in S])
C = np.linalg.pinv(X.T @ W @ X); be = C @ X.T @ W @ y; se = math.sqrt(C[0, 0])
res['within_target_descriptive'] = dict(trials=len(S), targets=len(G), OR_all_US_vs_none=round(math.exp(be[0]), 3),
    CI=[round(math.exp(be[0] - 1.96 * se), 3), round(math.exp(be[0] + 1.96 * se), 3)], note='fixed-effect, descriptive')
print('within_target', res['within_target_descriptive'])
json.dump(res, open('experiments/bq30f-site-forward/bq30f_result.json', 'w'), indent=1)
