"""RT-20261211-1 freeze (PREREG-RT-SITE.md + addendum 1). Write-once."""
import json, glob, collections, os, datetime, subprocess, hashlib
from lumen.layers import drug_effect, site_mix
D = 'experiments/rt-20261211-1-site-prospective/'
W1 = json.load(open('experiments/lumen-bench/prospective/w1-sle/frozen_2026-11-26.json'))
W3 = json.load(open('experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json'))
T = {k: dict(set='W1-SLE', molecule=v['molecule'], target=v['target']) for k, v in W1.items() if k != '_meta' and v.get('endpoint') == 'SRI-4'}
for k, v in W3.items():
    if isinstance(v, dict) and v.get('table') == 'sri4':
        T[k] = dict(set='W3', molecule=v.get('molecule'), target=v.get('target'))
found = {}
def walk(o, f):
    if isinstance(o, dict):
        if 'protocolSection' in o:
            n = o['protocolSection']['identificationModule']['nctId']
            if n in T and n not in found:
                found[n] = (o['protocolSection'].get('contactsLocationsModule', {}).get('locations', []), f)
        for v in o.values(): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)
for f in sorted(glob.glob('experiments/lumen-bench/prospective/**/*.json', recursive=True)):
    try: walk(json.load(open(f)), f)
    except Exception: pass
out = {"_meta": {"prereg": D + "PREREG-RT-SITE.md (+ addendum 1)", "frozen_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "git_head": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip(),
       "M0": "drug_effect.forecast(molecule, target, 'sri4') pooled prior (arm-level, last visit <= 104 wk)",
       "M1": "site_mix.adjusted(share): BQ30 trial-level meta-regression, visit nearest 52 wk (EXPLORATORY)",
       "note": "M0/M1 built differently; agree at share 0.3 (1.37 vs 1.38), so the test is mostly of the slope (audit r380)",
       "site_md5_lumen": {p: hashlib.md5(open(p, 'rb').read()).hexdigest() for p in ['lumen/layers/site_mix.py', 'lumen/layers/drug_effect.py']}}}
for n, t in sorted(T.items()):
    L, src = found.get(n, (None, None))
    if not L:
        out[n] = dict(t, share=None, excluded="no listed sites"); continue
    c = collections.Counter(l.get('country') for l in L); us, tot = c.get('United States', 0), sum(c.values())
    m0 = drug_effect.forecast(t['molecule'] or 'unknown', t['target'] or 'unknown', table_name='sri4')
    m1 = site_mix.adjusted(us / tot)
    out[n] = dict(t, us_sites=us, sites=tot, share=round(us / tot, 4), source=src,
                  M0_OR=m0['OR'], M0_OR_95=m0['OR_95'], M1_OR=m1['OR'], M1_OR_95_mean=m1['OR_95_mean'])
p = D + 'frozen_RT_SITE_2026-12-11.json'
if os.path.exists(p): raise SystemExit('write-once: exists')
json.dump(out, open(p, 'w'), indent=1)
md5 = hashlib.md5(open(p, 'rb').read()).hexdigest(); print(p, md5)
for n in sorted(T): print(n, out[n].get('share'), out[n].get('M0_OR'), out[n].get('M1_OR'))
