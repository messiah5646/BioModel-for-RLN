import csv, numpy as np, json, sys
src = open('experiments/g3-ifn/power_g3.py').read().split('sets = {')[0]
src = src.replace('rng = np.random.default_rng(20261204)', 'rng = np.random.default_rng(2026120400)')
ns = {}; sys.argv = ['x', 'experiments/g3-ifn/strata_g3.csv']; exec(src, ns)
rows = ns['rows']; prim = [r for r in rows if not r['grade'].startswith('approx')]
out = {}
for name, rs in [('primary k5', prim), ('plus ROSE k6', rows)]:
    p = ns['power'](rs, 2, .2, nsim=50000); out[name] = {'power': p, 'mc_se': (p*(1-p)/50000)**.5}
print(json.dumps(out))
