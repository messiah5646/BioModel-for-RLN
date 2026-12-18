"""G1 (PREREG-G1 s4-s6): build one plain-text trial card + question per trial from the re-fetched CT.gov JSON.
Writes cards/<NCT>.txt (card only), questions.csv, lp_blocks.json. No outcome data are read (hasResults false 38/38).
Run: python3 -I experiments/g1-reasoning/build_cards.py   (from repo root)"""
import json, csv, os, math, argparse
# AMENDMENT-G1-batchK (round 394): --freeze/--only let a later W3 batch be carded with the same functions.
# With no arguments this file behaves exactly as the committed 2026-12-04 run did.
_ap = argparse.ArgumentParser()
_ap.add_argument('--freeze', help='source freeze to card in place of the three 2026-11/12 freezes')
_ap.add_argument('--only', help='comma-separated NCTs from that freeze')
_ap.add_argument('--questions', default=None, help='output questions CSV (default questions.csv)')
_ap.add_argument('--blocks', default=None, help='output LP-block JSON (default lp_blocks.json)')
A = _ap.parse_args()
D = 'experiments/g1-reasoning'; P = 'experiments/lumen-bench/prospective'
REC1 = json.load(open(f'{P}/rec1/frozen_REC1_2026-11-28.json'))
W3 = json.load(open(f'{P}/w3/frozen_W3_batch1_2026-11-28.json'))
SLE = json.load(open(f'{P}/w1-sle/frozen_2026-11-26.json'))
BATCH = None
if A.freeze:
    assert A.only, '--freeze needs --only'
    W3 = json.load(open(A.freeze))
    BATCH = [n.strip() for n in A.only.split(',') if n.strip()]
    for n in BATCH:
        assert n in W3, f'{n} is not in {A.freeze}'                      # guard: --only must name trials in the freeze
        assert not os.path.exists(f'{D}/cards/{n}.txt'), f'{n} already carded in an earlier G1 batch'
Q_OUT = A.questions or f'{D}/questions.csv'
LP_OUT = A.blocks or f'{D}/lp_blocks.json'
EXCLUDED = {  # listed, not frozen (topline_screen_2026-12-03.md)
    'NCT06559163': 'topline reported ~2026-11-30 (Zenas press release: BICLA primary endpoint missed)',
    'NCT07038382': 'no control arm in armGroups; source freeze: unscorable unless results name a comparator',
}
# Randomised comparison at the registered primary visit only; open-label, extension, re-randomised and
# phase-Ib sentinel cohorts are not active arms of the primary comparison (operationalisation, stated in round doc).
OVERRIDE = {
    'NCT05843643': [('Study 1- Upadacitinib Dose A', 'Study 1- Placebo'), ('Study 2- Upadacitinib Dose A', 'Study 2- Placebo')],
    'NCT05268289': [('Iptacopan + standard of care (part 1)', 'Placebo matching iptacopan + standard of care (part 1)'),
                    ('Iptacopan + standard of care (part 2)', 'Placebo matching iptacopan + standard of care (part 2)'),
                    ('Iptacopan + placebo (part 2)', 'Placebo matching iptacopan + standard of care (part 2)')],
    'NCT06015230': [('treatment group 3-Ⅱ', 'treatment group 5-Ⅱ'), ('treatment group 4-Ⅱ', 'treatment group 5-Ⅱ')],
    'NCT05039619': [('Blinded Obinutuzumab', 'Placebo')],
}
def card(ps):
    i, s, d = ps['identificationModule'], ps['statusModule'], ps.get('designModule', {})
    L = [f"Trial: {i['nctId']}", f"Brief title: {i.get('briefTitle','')}", f"Official title: {i.get('officialTitle','')}",
         f"Sponsor: {ps['sponsorCollaboratorsModule']['leadSponsor']['name']}",
         f"Conditions: {'; '.join(ps.get('conditionsModule',{}).get('conditions',[]))}",
         f"Phase: {', '.join(d.get('phases',[]))}",
         f"Allocation: {d.get('designInfo',{}).get('allocation','NA')}; masking: {d.get('designInfo',{}).get('maskingInfo',{}).get('masking','NA')}",
         f"Start date: {s.get('startDateStruct',{}).get('date','NA')}",
         f"Enrollment: {d.get('enrollmentInfo',{}).get('count','NA')} ({d.get('enrollmentInfo',{}).get('type','NA')})", "Arms:"]
    am = ps.get('armsInterventionsModule', {})
    for a in am.get('armGroups', []):
        L.append(f"  - {a.get('label')} [{a.get('type','')}]: {a.get('description','')}")
        if a.get('interventionNames'): L.append(f"    interventions: {'; '.join(a['interventionNames'])}")
    L.append("Interventions:")
    for x in am.get('interventions', []):
        L.append(f"  - {x.get('type','')}: {x.get('name','')}: {x.get('description','')}")
    L.append("Primary outcomes:")
    for o in ps.get('outcomesModule', {}).get('primaryOutcomes', []):
        L.append(f"  - {o.get('measure','')} (time frame: {o.get('timeFrame','')})")
    L.append("Eligibility (first 1500 characters):")
    L.append(ps.get('eligibilityModule', {}).get('eligibilityCriteria', '')[:1500])
    return '\n'.join(L)
rows, lp = [], {}
meta_p0 = REC1['_meta']['p0_nominal_control_rate']
for nct in (sorted(BATCH) if BATCH else sorted(l.strip() for l in open(f'{D}/trials.txt') if l.strip())):
    if nct in EXCLUDED: continue
    ps = json.load(open(f'{D}/sources/{nct}.json'))['protocolSection']
    labels = [a['label'] for a in ps['armsInterventionsModule']['armGroups']]
    if nct in W3:
        f = W3[nct]; ep, wk = f['endpoint'], f['primary_week']
        pairs = [(a, f['control_arms'][0]) for a in f['active_arms']]
        M1, sd, B = f['M1_pooled']['prior_logOR'], f['M1_pooled']['prior_sd'], f['REC1_style']['B']
        lo95, hi95 = f['M1_pooled']['logOR_95']
    else:
        f = REC1[nct]
        if f['table'] == 'ln': ep, wk = 'complete renal response (CRR, protocol-defined; a CRR secondary if the primary is not CRR)', 'the registered primary timepoint'
        else: ep, wk = SLE[nct]['endpoint'], SLE[nct]['primary_week']
        pairs = OVERRIDE.get(nct) or [(a, f['control_arms'][0]) for a in labels if a not in f['control_arms']]
        M1, sd, B = f['M1'], math.sqrt(f['v']), f['B']
        lo95, hi95 = M1 - 1.96 * sd, M1 + 1.96 * sd
    for a, c in pairs: assert a in labels and c in labels, (nct, a, c)
    wtxt = f'week {wk}' if isinstance(wk, (int, float)) else wk
    q = [f'arm "{a}" vs control arm "{c}", endpoint {ep} at {wtxt}' for a, c in pairs]
    open(f'{D}/cards/{nct}.txt', 'w').write(card(ps) + '\n')
    tab = f['table']; p0 = meta_p0[tab]['median']; nA = f['n_per_arm_anticipated']
    lp[nct] = (f"LUMEN's pooled prior for this endpoint's table ({tab}): log OR mean {M1:.3f}, sd {sd:.3f} "
               f"(95% interval {lo95:.2f} to {hi95:.2f}); share of past active arms with observed log OR > 0 in this table: "
               f"{B:.2f}; nominal control-arm rate p0 {p0:.2f}; anticipated per-arm n {nA:.0f}.")
    for k, (a, c) in enumerate(pairs):
        rows.append({'nct': nct, 'arm_index': k, 'active_arm': a, 'control_arm': c, 'question': q[k], 'P1': f.get('P1', f.get('REC1_style', {}).get('P1')), 'B': B})
with open(Q_OUT, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(lp, open(LP_OUT, 'w'), indent=1)
print(len(lp), 'trials,', len(rows), 'arms; excluded:', list(EXCLUDED))
