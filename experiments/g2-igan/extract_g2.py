"""G2 round 194: extract one log proteinuria ratio (drug / control) per active arm from the re-fetched CT.gov records,
following PREREG-G2 s4 hierarchy (a)-(d). Mechanical choices per trial are listed in SPEC (outcome index, method).
Run from repo root: python3 -I experiments/g2-igan/extract_g2.py   -> experiments/g2-igan/extraction_g2.csv
CI half-widths use the CI level the record states (2*z for 80/90/95/96%); PREREG s4(a) wrote 3.92 assuming 95% CIs.
Research only."""
import json, math, csv, os
from statistics import NormalDist
D = 'experiments/g2-igan/results'
z = lambda lvl: NormalDist().inv_cdf(0.5 + float(lvl) / 200)
def om(n, i):
    d = json.load(open(f'{D}/{n}.json'))
    return d, d['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][i]
def meas(o):
    out = {}
    for c in o['classes']:
        for cat in c['categories']:
            for m in cat['measurements']: out[m['groupId']] = m
    return out
def ana(o, g):
    for a in o.get('analyses', []):
        if sorted(a.get('groupIds', [])) == sorted(g): return a
# trial: (molecule, outcome index, control group, [(active group, label)], method, note)
SPEC = {
 'NCT00793585': ('allopurinol', 1, None, [], 'drop', 'end-of-treatment UPCR level per arm (no change, no baseline in record): not in (a)-(d)'),
 'NCT00318474': ('mycophenolate', 0, None, [], 'drop', 'UPCR level after 6 months per arm (no change, no baseline in record): not in (a)-(d)'),
 'NCT00498368': ('rituximab', 0, None, [], 'drop', 'counts of >50% reduction only: no continuous effect'),
 'NCT02112838': ('fostamatinib', 0, None, [], 'drop', 'mean change mg/g with SE but no baseline proteinuria in record: (d) not computable'),
 'NCT03373461': ('iptacopan', 0, 'OG004', [('OG000','10mg'),('OG001','50mg'),('OG002','100mg'),('OG003','200mg')], 'a', 'ratio to placebo, 80% CI, MCP-Mod'),
 'NCT03841448': ('cemdisiran', 0, 'OG000', [('OG001','600mg')], 'a_pct', 'placebo-adjusted GM % change, 90% CI'),
 'NCT03762850': ('sparsentan', 0, 'OG001', [('OG000','sparsentan')], 'a', 'GM ratio vs irbesartan, 95% CI'),
 'NCT04287985': ('sibeprenlimab', 4, 'OG003', [('OG000','2mg/kg'),('OG001','4mg/kg'),('OG002','8mg/kg')], 'b_log', 'LS mean change in ln uPCR month 12, SE per arm'),
 'NCT03643965': ('budesonide-TRF', 0, 'OG001', [('OG000','16mg')], 'a', 'ratio of geometric LS means, 96% CI, 9 months'),
 'NCT05097989': ('vemircopan', 0, 'OG002', [('OG000','120mg'),('OG001','180mg')], 'a_pct_or_b', 'IgAN cohort; 180 mg vs placebo analysis 90% CI (a); 120 mg per-arm 95% CI (b)'),
 'NCT03608033': ('narsoplimab', 0, 'OG001', [('OG000','narsoplimab')], 'b_pct_logse', 'LS mean % change of log-transformed UPE, SE on log scale, week 36'),
 'NCT04564339': ('ravulizumab', 0, 'OG001', [('OG000','ravulizumab')], 'a_pct', 'IgAN cohort; percentage difference 90% CI, week 26'),
 'NCT05065970': ('felzartamab', 0, 'OG000', [('OG001','M1'),('OG002','M2'),('OG003','M3')], 'a', 'GM LS mean ratio, 95% CI, month 9'),
 'NCT04716231': ('atacicept', 0, 'OG001', [('OG000','150mg')], 'b_pct_ci', 'per-arm GM % change 95% CI, week 36'),
 'NCT04578834': ('iptacopan', 0, 'OG001', [('OG000','200mg')], 'a', 'GM ratio, 95% CI, 9-month interim (primary)'),
}
rows = []
for n, (mol, i, ctl, arms, meth, note) in SPEC.items():
    d, o = om(n, i)
    date = d['protocolSection']['statusModule']['resultsFirstPostDateStruct']['date']
    if meth == 'drop':
        rows.append(dict(nct=n, molecule=mol, arm='', date=date, method='drop', lor='', se='', note=note)); continue
    M = meas(o)
    for g, lab in arms:
        a = ana(o, [g, ctl]); m = 'a'
        if meth in ('a', 'a_pct') or (meth == 'a_pct_or_b' and a is not None):
            v, lo, hi = float(a['paramValue']), float(a['ciLowerLimit']), float(a['ciUpperLimit'])
            if meth != 'a': v, lo, hi = 1 + v / 100, 1 + lo / 100, 1 + hi / 100
            lor = math.log(v); se = (math.log(hi) - math.log(lo)) / (2 * z(a['ciPctValue'])); ci = a['ciPctValue']
        elif meth == 'b_log':
            lor = float(M[g]['value']) - float(M[ctl]['value'])
            se = math.hypot(float(M[g]['spread']), float(M[ctl]['spread'])); m = 'b'; ci = 'SE'
        elif meth == 'b_pct_logse':
            lor = math.log(1 + float(M[g]['value']) / 100) - math.log(1 + float(M[ctl]['value']) / 100)
            se = math.hypot(float(M[g]['spread']), float(M[ctl]['spread'])); m = 'b'; ci = 'SE'
        else:  # per-arm % change with 95% CI -> (b)
            def arm(x):
                v, lo, hi = [1 + float(M[x][k]) / 100 for k in ('value', 'lowerLimit', 'upperLimit')]
                return math.log(v), (math.log(hi) - math.log(lo)) / (2 * z(95))
            l1, s1 = arm(g); l0, s0 = arm(ctl); lor = l1 - l0; se = math.hypot(s1, s0); m = 'b'; ci = 95
        rows.append(dict(nct=n, molecule=mol, arm=lab, date=date, method=f'{m} ({ci})', lor=round(lor, 5), se=round(se, 5), note=note))
with open('experiments/g2-igan/extraction_g2.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(r['date'], r['nct'], r['molecule'], r['arm'], r['method'], r['lor'], r['se'])
