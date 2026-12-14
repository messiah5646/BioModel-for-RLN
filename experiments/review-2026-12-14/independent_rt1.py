"""Independent re-implementation of the headline (RT-1 secondary S3), written without importing any project code.
Usage (repo root): python3 -I experiments/review-2026-12-14/independent_rt1.py
Reads only the committed inputs: the two response tables and the ClinicalTrials.gov snapshot (for posting dates).
Rebuilds, for every trial in posting order, the inverse-variance pooled log odds ratio of all strictly earlier trials
(last arm visit up to week 104 LN / 52 SLE; 0.5 added to every cell), scores it against "no effect", and compares
the forecasts arm by arm with the committed rt1_predictions.csv."""
import csv, gzip, json, math
dates = {}
for s in json.load(gzip.open('data/real/ctgov/lupus_with_results.json.gz')):
    p = s['protocolSection']
    dates[p['identificationModule']['nctId']] = p['statusModule'].get('resultsFirstPostDateStruct', {}).get('date')
def rows(path, stratum):
    out = []
    for r in csv.DictReader(open(path)):
        a, b = float(r['r_drug']) + .5, float(r['n_drug']) - float(r['r_drug']) + .5
        c, d = float(r['r_ctrl']) + .5, float(r['n_ctrl']) - float(r['r_ctrl']) + .5
        out.append(dict(stratum=stratum, trial=r['trial'], nct=r['nct'], arm=r['arm'], week=float(r['week']),
                        lor=math.log(a * d / (b * c)), se=math.sqrt(1/a + 1/b + 1/c + 1/d)))
    return out
LIMIT = {'LN': 104, 'SLE': 52}
def last_arms(R, lim):
    best = {}
    for r in R:
        if r['week'] <= lim:
            k = (r['trial'], r['arm'])
            if k not in best or r['week'] >= best[k]['week']: best[k] = r
    return list(best.values())
def score(R, stratum):
    lim = LIMIT[stratum]; trials = {}
    for r in R: trials[r['trial']] = dates[r['nct']]
    out = []
    for t, dt in trials.items():
        train = [r for r in R if trials[r['trial']] < dt]
        if len({r['trial'] for r in train}) < 5: continue
        P = last_arms(train, lim); w = [1 / r['se']**2 for r in P]
        mu = sum(wi * r['lor'] for wi, r in zip(w, P)) / sum(w)
        for r in last_arms([r for r in R if r['trial'] == t], lim):
            out.append(dict(r, M1=mu))
    return out
A = score(rows('experiments/lumen-bench/resp_table.csv', 'LN'), 'LN') + score(rows('experiments/lumen-bench/sle/sri4_table.csv', 'SLE'), 'SLE')
def ivmse(D, key):
    w = [1 / r['se']**2 for r in D]; return sum(wi * (r['lor'] - (0.0 if key == 'M0' else r['M1']))**2 for wi, r in zip(w, D)) / sum(w)
for name, D in [('LN', [r for r in A if r['stratum'] == 'LN']), ('SLE', [r for r in A if r['stratum'] == 'SLE']), ('combined', A)]:
    print(f"{name}: arms {len(D)} trials {len({r['trial'] for r in D})} | IV-MSE null {ivmse(D,'M0'):.4f} pooled {ivmse(D,'M1'):.4f} | ratio {ivmse(D,'M1')/ivmse(D,'M0'):.3f}")
ref = {(r['trial'], r['arm']): float(r['M1']) for r in csv.DictReader(open('experiments/lumen-bench/timeforward/rt1_predictions.csv'))
       if r['mode'] == 'tf' and r['subset'] == 'all'}
diff = [abs(ref[(r['trial'], r['arm'])] - r['M1']) for r in A if (r['trial'], r['arm']) in ref]
print(f"arms matched to committed predictions: {len(diff)} of {len(A)} (committed {len(ref)}); max |M1 difference| {max(diff):.2e}")

# Refitted influence check (descriptive): remove one molecule from the data entirely (it is neither scored nor used
# to forecast later trials), rebuild every forecast, and recompute the ratio. Complements robustness.py, which held
# the forecasts fixed.
import collections
LN0 = rows('experiments/lumen-bench/resp_table.csv', 'LN'); SLE0 = rows('experiments/lumen-bench/sle/sri4_table.csv', 'SLE')
mol = {}
for path in ['experiments/lumen-bench/resp_table.csv', 'experiments/lumen-bench/sle/sri4_table.csv']:
    for r in csv.DictReader(open(path)): mol[(r['trial'], r['arm'])] = r['molecule'].lower()
print("refitted, one molecule removed from the data:")
for stratum, R in [('LN', LN0), ('SLE', SLE0)]:
    res = []
    for m in sorted({mol[(r['trial'], r['arm'])] for r in R}):
        keep_trials = {r['trial'] for r in R if mol[(r['trial'], r['arm'])] != m}
        D = score([r for r in R if r['trial'] in keep_trials and mol[(r['trial'], r['arm'])] != m], stratum)
        if D: res.append((ivmse(D, 'M1') / ivmse(D, 'M0'), m, len({r['trial'] for r in D})))
    res.sort()
    print(f"  {stratum}: range {res[0][0]:.3f} (without {res[0][1]}) to {res[-1][0]:.3f} (without {res[-1][1]}, {res[-1][2]} trials scored); ratio >= 1 in {sum(x >= 1 for x, _, _ in res)} of {len(res)}")
print("refitted, one trial removed from the data:")
for stratum, R in [('LN', LN0), ('SLE', SLE0), ('combined', None)]:
    res = []
    src = LN0 + SLE0 if R is None else R
    for t in sorted({r['trial'] for r in src}):
        if R is None:
            D = score([r for r in LN0 if r['trial'] != t], 'LN') + score([r for r in SLE0 if r['trial'] != t], 'SLE')
        else:
            D = score([r for r in R if r['trial'] != t], stratum)
        res.append((ivmse(D, 'M1') / ivmse(D, 'M0'), t))
    res.sort()
    print(f"  {stratum}: range {res[0][0]:.3f} (without {res[0][1]}) to {res[-1][0]:.3f} (without {res[-1][1]}); ratio >= 1 in {sum(x >= 1 for x, _ in res)} of {len(res)}")
