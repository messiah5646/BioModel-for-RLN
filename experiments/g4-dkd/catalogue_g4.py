"""G4 step 1 count gate (copy of catalogue_g2.py, unchanged logic). Reads only registry design metadata
(hasResults flag, arm types, primary outcome titles, dates). Reads NO outcome values."""
import json, re, sys, csv
f = sys.argv[1]
d = json.load(open(f))
rows = []
for s in d['studies']:
    p = s['protocolSection']
    nct = p['identificationModule']['nctId']
    arms = p.get('armsInterventionsModule', {}).get('armGroups', [])
    types = [a.get('type', '') for a in arms]
    prim = ' | '.join(o.get('measure', '') for o in p.get('outcomesModule', {}).get('primaryOutcomes', []))
    ctrl = 'PLACEBO_COMPARATOR' in types or 'SHAM_COMPARATOR' in types
    soc = (not ctrl) and ('NO_INTERVENTION' in types or any(re.search(r'standard|supportive|usual|conventional|optimi[sz]ed', a.get('label','')+a.get('description',''), re.I) for a in arms if a.get('type')=='ACTIVE_COMPARATOR'))
    kid = bool(re.search(r'protein|UPCR|UPC|albumin|eGFR|GFR|creatinine|kidney failure|ESRD|ESKD|renal', prim, re.I))
    rows.append(dict(nct=nct, title=p['identificationModule']['briefTitle'][:90], has_results=s.get('hasResults', False),
        phase=','.join(p.get('designModule', {}).get('phases', [])), placebo=ctrl, soc_ctrl=soc, kidney_primary=kid,
        status=p['statusModule']['overallStatus'],
        pcd=p['statusModule'].get('primaryCompletionDateStruct', {}).get('date', ''),
        results_posted=p['statusModule'].get('resultsFirstPostDateStruct', {}).get('date', ''),
        n=p.get('designModule', {}).get('enrollmentInfo', {}).get('count', '')))
w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), delimiter='\t'); w.writeheader(); [w.writerow(r) for r in rows]
q = [r for r in rows if r['has_results'] and (r['placebo'] or r['soc_ctrl']) and r['kidney_primary']]
print(f"# total randomized {len(rows)}; with results {sum(r['has_results'] for r in rows)}; QUALIFYING (results + placebo/SoC control + kidney primary) {len(q)}", file=sys.stderr)
print("# qualifying:", ' '.join(f"{r['nct']}({r['results_posted']},{r['n']})" for r in sorted(q, key=lambda r: r['results_posted'])), file=sys.stderr)
