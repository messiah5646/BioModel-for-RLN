"""G4 round 198: extract one log albuminuria ratio (drug / control) per active arm from the re-fetched CT.gov records
(experiments/g4-dkd/results/, fetched 2026-12-04T08:40:52Z via fetch.sh), following PREREG-G4 s4 hierarchy (a)-(d).
Mechanical choices per trial are listed in SPEC (outcome index, control group, arms, method, note). Natural log throughout.
CI half-widths use the CI level each record states. Run from repo root: python3 -I experiments/g4-dkd/extract_g4.py
-> experiments/g4-dkd/extraction_g4.csv.  Research only."""
import json, math, csv
from statistics import NormalDist
D = 'experiments/g4-dkd/results'
z = lambda lvl: NormalDist().inv_cdf(0.5 + float(lvl) / 200)
def om(n, i):
    d = json.load(open(f'{D}/{n}.json'))
    return d, d['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][i]
def meas(o, cls=None):
    out = {}
    for c in o['classes']:
        if cls is not None and c.get('title') != cls: continue
        for cat in c['categories']:
            for m in cat['measurements']: out[m['groupId']] = m
    return out
def denom(o):
    return {c['groupId']: int(c['value']) for dd in o.get('denoms', []) for c in dd['counts']}
def ana(o, g):
    for a in o.get('analyses', []):
        if sorted(a.get('groupIds', [])) == sorted(g) and a.get('paramValue') is not None: return a
FIRSTNOTALB = {'NCT03217591'}   # first primary is TEAEs (albuminuria is primary #2); used for S2
# nct: (molecule, outcome index, class title or None, control group, [(active group, label)], method, note)
SPEC = {
 'NCT00421733': ('paricalcitol', 0, None, 'OG000', [('OG002', '1ug'), ('OG003', '2ug')], 'b_logsd',
                 'per-arm mean change in log UACR (natural log; placebo -0.03 = -3% matches), SD/sqrt(n); combined arm OG001 not used (double count)'),
 'NCT00324675': ('rosiglitazone', 0, None, None, [], 'drop', 'per-arm proteinuria levels at baseline/6/12 mo with SE of levels; no change SE: not in (a)-(d)'),
 'NCT00552409': ('cholecalciferol', 0, None, 'OG001', [('OG000', 'D3')], 'a_pct',
                 'posted % difference -17 (95% CI -56 to 251); CI not log-symmetric (possible entry error), used as posted per hierarchy (a)'),
 'NCT01712061': ('PF-04634817', 0, None, 'OG001', [('OG000', '200/150mg')], 'a', 'ratio of geometric mean changes, 95% CI, week 12'),
 'NCT00108485': ('niacin-ER', 0, None, None, [], 'drop', 'NUMBER without dispersion'),
 'NCT01265563': ('NAC/silibin', 0, None, None, [], 'drop', 'mean change mg/g with SD but no baseline albuminuria in record: (d) not computable'),
 'NCT01683409': ('baricitinib', 0, None, 'OG000', [('OG001', '0.75QD'), ('OG002', '0.75BID'), ('OG003', '1.5mg'), ('OG004', '4mg')], 'b_ratio_se',
                 'LS mean values are ratio-to-baseline (0.66-1.12, unit says mg/g); se_log = SE/ratio (delta method), week 24'),
 'NCT01774981': ('LY3016859', 0, None, None, [], 'drop', 'Part B mean change g/12h with SD but no baseline proteinuria in record: (d) not computable'),
 'NCT00130208': ('sulodexide', 0, None, None, [], 'drop', 'counts of conversion / >50% reduction only'),
 'NCT01214356': ('cholecalciferol', 0, None, None, [], 'drop', 'mean change in ACR with SD but no baseline ACR in record: (d) not computable'),
 'NCT00672451': ('rhubarb', 0, None, None, [], 'drop', 'end level per arm with SD 0; no change, no baseline'),
 'NCT01200394': ('PF-00489791', 0, None, 'OG000', [('OG001', '20mg')], 'a', 'geometric mean ratio, 95% credible interval, week 12'),
 'NCT01752985': ('BMS-813160', 0, 'Week 12', 'OG002', [('OG000', '150QD'), ('OG001', '300BID')], 'c_sd',
                 'per-arm arithmetic mean % change week 12 with SD -> SE = SD/sqrt(n); se = SE_p/(1+p)'),
 'NCT01874431': ('finerenone', 0, None, 'OG007', [('OG000', '1.25'), ('OG001', '2.5'), ('OG002', '5'), ('OG003', '7.5'), ('OG004', '10'), ('OG005', '15'), ('OG006', '20')], 'a',
                 'LS mean ratio vs placebo, 90% CI, day 90'),
 'NCT03804879': ('nidufexor', 0, 'Day 169', 'OG001', [('OG000', 'LMB763')], 'b_ci',
                 'first primary (UACR ratio to baseline) at the last visit (day 169), per-arm 80% CI'),
 'NCT03449199': ('TMX-049', 0, None, 'OG000', [('OG001', '40mg'), ('OG002', '200mg')], 'a_log', 'LS mean difference in change of log UACR, 95% CI, week 12'),
 'NCT03217591': ('praliciguat', 1, None, 'OG000', [('OG001', '20mg'), ('OG002', '40mg')], 'a_pct',
                 'outcome #2 (first primary is TEAEs); GM % change vs placebo, 90% CI; pooled arm OG003 not used'),
 'NCT02251431': ('exenatide-ER', 12, None, None, [], 'drop', 'ACR levels at baseline / week 38 with SD; no change SE: not in (a)-(d)'),
 'NCT04419467': ('CSL346', 0, None, 'OG002', [('OG000', 'low'), ('OG001', 'high')], 'a_pct', 'GM % treatment difference, 80% CI, week 16'),
 'NCT04492722': ('AZD5718', 0, None, 'OG003', [('OG000', 'dose1'), ('OG001', 'dose2'), ('OG002', 'dose3')], 'b_ci',
                 'per-arm GM ratio to baseline (values 0.77-0.84), 95% CI, week 20; all arms on dapagliflozin'),
 'NCT04170543': ('MEDI3506', 0, None, 'OG000', [('OG001', '30mg'), ('OG002', '60mg'), ('OG003', '120mg'), ('OG004', '300mg')], 'a_pct',
                 '"LS mean difference in percent change" equals the ratio of (1+p) per arm (checked: 0.8275/0.8518 = -2.85%), 90% CI, day 169'),
 'NCT04750577': ('avenciguat', 0, None, 'OG003', [('OG000', '1mg'), ('OG001', '2mg'), ('OG002', '3mg')], 'a_log', 'difference in change of log UACR, 95% CI, week 20'),
 'NCT05182840': ('vicadrostat', None, None, None, None, 'bi690517', 'treatment-period arms vs placebo arm of the same background (outcomes #2 placebo-empa, #4 empa), difference of log UACR, 95% CI, week 14'),
 'NCT04736628': ('avenciguat', 0, None, 'OG003', [('OG000', '1mg'), ('OG001', '2mg'), ('OG002', '3mg')], 'a_log',
                 'difference in change of log UACR, 95% CI, week 20. NOTE: record excludes diabetic kidney disease (catalogue error, see DEVIATIONS-G4.md D1)'),
 'NCT04595370': ('AZD9977', 0, None, 'OG004', [('OG000', '15mg+dapa'), ('OG001', '50mg+dapa'), ('OG002', '150mg+dapa')], 'b_pct_ci',
                 'per-arm % change, 95% CI symmetric on log scale (geometric despite MEAN label) -> (b); control = dapagliflozin alone; AZD9977-alone arm dropped (placebo CI NA)'),
 'NCT04515849': ('cotadutide', 0, None, 'OG003', [('OG000', '100ug'), ('OG001', '300ug'), ('OG002', '600ug')], 'b_pct_ci', 'per-arm GM % change, 95% CI, week 14'),
 'NCT02010242': ('GKT137831', 0, 'Adjusted End of treatment Geom. Mean', 'OG001', [('OG000', 'GKT')], 'b_ci',
                 'ANCOVA (log baseline) adjusted end-of-treatment GMs with 90% CI per arm; ratio of adjusted GMs = between-arm ratio; se from per-arm CIs'),
}
def lci(m, lvl, pct=False):
    f = (lambda x: 1 + float(x) / 100) if pct else float
    v, lo, hi = f(m['value']), f(m['lowerLimit']), f(m['upperLimit'])
    return math.log(v), (math.log(hi) - math.log(lo)) / (2 * z(lvl))
rows = []
for n, (mol, i, cls, ctl, arms, meth, note) in SPEC.items():
    d0 = json.load(open(f'{D}/{n}.json'))
    date = d0['protocolSection']['statusModule']['resultsFirstPostDateStruct']['date']
    base = dict(nct=n, molecule=mol, date=date, first_primary_albuminuria=0 if n in FIRSTNOTALB else 1, note=note)
    if meth == 'drop':
        rows.append(dict(base, arm='', method='drop', lor='', se='')); continue
    if meth == 'bi690517':
        for oi, bg in ((2, 'pboEmpa'), (4, 'empa')):
            _, o = om(n, oi)
            for g, lab in (('OG000', '3mg'), ('OG001', '10mg'), ('OG002', '20mg')):
                a = ana(o, [g, 'OG003']); v, lo, hi = float(a['paramValue']), float(a['ciLowerLimit']), float(a['ciUpperLimit'])
                rows.append(dict(base, arm=f'{lab}-{bg}', method='a (95)', lor=round(v, 5), se=round((hi - lo) / (2 * z(a['ciPctValue'])), 5)))
        continue
    _, o = om(n, i); M = meas(o, cls); N = denom(o); lvl = o.get('dispersionType', '')
    for g, lab in arms:
        if meth in ('a', 'a_pct', 'a_log'):
            a = ana(o, [g, ctl]); v, lo, hi = float(a['paramValue']), float(a['ciLowerLimit']), float(a['ciUpperLimit'])
            if meth == 'a_pct': v, lo, hi = 1 + v / 100, 1 + lo / 100, 1 + hi / 100
            if meth == 'a_log': lor, se = v, (hi - lo) / (2 * z(a['ciPctValue']))
            else: lor, se = math.log(v), (math.log(hi) - math.log(lo)) / (2 * z(a['ciPctValue']))
            m = f"a ({a['ciPctValue']})"
        elif meth == 'b_logsd':
            s1 = float(M[g]['spread']) / math.sqrt(N[g]); s0 = float(M[ctl]['spread']) / math.sqrt(N[ctl])
            lor = float(M[g]['value']) - float(M[ctl]['value']); se = math.hypot(s1, s0); m = 'b (SD/sqrt n)'
        elif meth == 'b_ratio_se':
            r1, r0 = float(M[g]['value']), float(M[ctl]['value'])
            lor = math.log(r1 / r0); se = math.hypot(float(M[g]['spread']) / r1, float(M[ctl]['spread']) / r0); m = 'b (SE delta)'
        elif meth in ('b_ci', 'b_pct_ci'):
            lv = 80 if '80%' in lvl else 90 if '90%' in lvl else 95
            l1, s1 = lci(M[g], lv, meth == 'b_pct_ci'); l0, s0 = lci(M[ctl], lv, meth == 'b_pct_ci')
            lor = l1 - l0; se = math.hypot(s1, s0); m = f'b ({lv})'
        elif meth == 'c_sd':
            p1, p0 = float(M[g]['value']) / 100, float(M[ctl]['value']) / 100
            e1 = float(M[g]['spread']) / 100 / math.sqrt(N[g]); e0 = float(M[ctl]['spread']) / 100 / math.sqrt(N[ctl])
            lor = math.log(1 + p1) - math.log(1 + p0); se = math.hypot(e1 / (1 + p1), e0 / (1 + p0)); m = 'c (SD/sqrt n)'
        rows.append(dict(base, arm=lab, method=m, lor=round(lor, 5), se=round(se, 5)))
cols = ['nct', 'molecule', 'arm', 'date', 'method', 'lor', 'se', 'first_primary_albuminuria', 'note']
with open('experiments/g4-dkd/extraction_g4.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
for r in sorted(rows, key=lambda r: r['date']): print(r['date'], r['nct'], r['molecule'], r['arm'], r['method'], r['lor'], r['se'])
