"""PREREG-TREND (R-20261220-7, round 420): does the US-site share of registering lupus trials fall over time?

Reads ONLY committed files: the 2026-11-28 fetch.sh raw pull behind the W3 screen, and universe_39.txt for the
overlap check. No network, no connector call. Everything below follows PREREG-TREND commit ea481a1; the thresholds,
minima, exclusions and verdict rules were fixed there before any count was produced.
"""
import json, math, os, csv

D = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(D, '..', 'lumen-bench', 'prospective', 'w3', 'raw')
FROZEN = os.path.join(D, '..', 'rt-20261219-1-scoring-date', 'universe_39.txt')

rows = []
for t in ['open', 'closed']:
    for s in json.load(open(os.path.join(RAW, f'ctgov_lupus_{t}.json')))['studies']:
        p = s['protocolSection']
        nct = p['identificationModule']['nctId']
        date = (p.get('statusModule', {}) or {}).get('studyFirstPostDateStruct', {}).get('date', '')
        locs = (p.get('contactsLocationsModule', {}) or {}).get('locations')
        rows.append(dict(nct=nct, year=int(date[:4]) if date[:4].isdigit() else None,
                         has_locs=locs is not None,
                         us=any((l.get('country') or '') == 'United States' for l in (locs or []))))
frozen = set(open(FROZEN).read().split())


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (float('nan'), float('nan'))
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (c - h, c + h)


def norm_sf(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def cochran_armitage(items):
    """Trend test of a binary outcome against a numeric score. items = [(score, outcome 0/1)].
    Z = sum w_i (x_i - xbar) / sqrt(p(1-p) * sum n_i (x_i - xbar)^2), the standard linear-trend statistic."""
    n = len(items)
    if n == 0:
        return float('nan'), float('nan'), 0
    k = sum(o for _, o in items); p = k / n
    xbar = sum(x for x, _ in items) / n
    num = sum((x - xbar) * (o - p) for x, o in items)
    den = p * (1 - p) * sum((x - xbar) ** 2 for x, _ in items)
    if den <= 0:
        return float('nan'), float('nan'), n
    z = num / math.sqrt(den)
    return z, 2 * norm_sf(abs(z)), n


def period(items, cut):
    a = [o for x, o in items if x <= cut]; b = [o for x, o in items if x > cut]
    return (sum(a), len(a)), (sum(b), len(b))


def report(label, items):
    z, p, n = cochran_armitage(items)
    k = sum(o for _, o in items)
    lo, hi = wilson(k, n) if n else (float('nan'),) * 2
    print(f'\n[{label}] n={n}  US-site {k}/{n} = {k/n:.4f} (Wilson {lo:.3f}-{hi:.3f})' if n else f'\n[{label}] n=0')
    print(f'  Cochran-Armitage trend: Z = {z:+.3f}, two-sided p = {p:.4g}, '
          f'direction = {"downward" if z < 0 else "upward"}')
    (ka, na), (kb, nb) = period(items, 2015)
    if na and nb:
        fa, fb = ka / na, kb / nb
        se = math.sqrt(fa * (1 - fa) / na + fb * (1 - fb) / nb)
        d = fb - fa
        print(f'  secondary period split 1999-2015 vs 2016-2026: {ka}/{na} = {fa:.4f} vs {kb}/{nb} = {fb:.4f}, '
              f'difference {d:+.4f} (95% {d-1.96*se:+.4f} to {d+1.96*se:+.4f})')
    return dict(label=label, n=n, k=k, z=z, p=p,
                period=dict(early_k=ka, early_n=na, late_k=kb, late_n=nb,
                            diff=(kb / nb - ka / na) if na and nb else None))


dated = [r for r in rows if r['year'] is not None]
primary_rows = [r for r in dated if r['has_locs']]
print(f'studies in the committed pull: {len(rows)}; with a first-posted date: {len(dated)}; '
      f'also with a locations key: {len(primary_rows)}; no locations key: {len(dated) - len(primary_rows)}')
print(f'minima from the PREREG: >= 150 studies with both fields, >= 40 per period cell')

out = {}
out['primary'] = report('PRIMARY - 250 studies with both fields',
                        [(r['year'], int(r['us'])) for r in primary_rows])
out['sensitivity'] = report('SENSITIVITY - the 9 missing-locations studies counted as no US site',
                            [(r['year'], int(r['us'])) for r in dated])
out['no_frozen'] = report('WITHOUT the frozen 39 (the hypothesis-generating trials)',
                          [(r['year'], int(r['us'])) for r in primary_rows if r['nct'] not in frozen])

overlap = [r['nct'] for r in primary_rows if r['nct'] in frozen]
print(f'\noverlap with the frozen 39 inside the primary set: {len(overlap)}')

print('\nper-year US-site share (descriptive, as the PREREG requires beside the tests):')
years = sorted({r['year'] for r in primary_rows})
with open(os.path.join(D, 'trend_by_year.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['year', 'n', 'us_site', 'share'])
    for y in years:
        g = [r for r in primary_rows if r['year'] == y]
        k = sum(r['us'] for r in g)
        w.writerow([y, len(g), k, round(k / len(g), 4)])
        print(f'  {y}: {k:3d}/{len(g):3d} = {k/len(g):.3f}')
json.dump(dict(counts=dict(total=len(rows), dated=len(dated), primary=len(primary_rows)),
               overlap_with_frozen=sorted(overlap), results=out),
          open(os.path.join(D, 'trend_result.json'), 'w'), indent=1, default=str)
print('\nwrote trend_result.json and trend_by_year.csv')
