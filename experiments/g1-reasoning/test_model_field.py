"""Test for the per-record `model` field in freeze_g1.py (reviewer item R-20261219-1, rule 9b: test before code).

Runs the real freeze_g1.py over a throw-away fixture tree, so no file in the repo is touched and no
write-once freeze is read or rewritten. Three branches:
  A  every trial listed in MODEL-MAP.tsv -> each forecast record carries that trial's `model` string, and
     _meta carries model_map_md5 and the map itself.
  B  a trial missing from MODEL-MAP.tsv -> the freeze refuses (nonzero exit naming MODEL-MAP) and writes nothing.
  C  a malformed map row -> the freeze refuses.
Usage: python3 -I experiments/g1-reasoning/test_model_field.py
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(f'{D}/../..')

CARD = """Trial card
Comparisons:
[0] drug vs placebo at week 24
"""

def reply():
    return {'arms': [{'index': 0, 'p_positive': 0.6, 'logOR_point': 0.3,
                      'logOR_50': [0.1, 0.5], 'logOR_95': [-0.3, 0.9], 'knows_result': 'no'}]}

def build(tmp, trials, map_rows):
    g1 = f'{tmp}/experiments/g1-reasoning'
    os.makedirs(f'{g1}/prompts'); os.makedirs(f'{g1}/raw')
    os.makedirs(f'{tmp}/scripts/provenance')
    shutil.copy(f'{ROOT}/scripts/provenance/stamp.py', f'{tmp}/scripts/provenance/stamp.py')
    shutil.copy(f'{D}/freeze_g1.py', f'{g1}/freeze_g1.py')
    for n in trials:
        open(f'{g1}/prompts/{n}_L.txt', 'w').write(CARD)
        open(f'{g1}/prompts/{n}_LP.txt', 'w').write(CARD)
        for fc in ('L', 'LP'):
            for r in (1, 2, 3):
                json.dump(reply(), open(f'{g1}/raw/{n}_{fc}_r{r}.json', 'w'))
    open(f'{g1}/MODEL-MAP.tsv', 'w').write('nct\tmodel\tfreeze\n' + ''.join(map_rows))
    return g1

def run(g1, out):
    return subprocess.run([sys.executable, '-I', f'{g1}/freeze_g1.py', out],
                          capture_output=True, text=True, cwd=g1)

fails = []

# --- A: both trials mapped, two different models
with tempfile.TemporaryDirectory() as tmp:
    rows = ['NCT00000001\tclaude-opus-5-5\t2026-12-04\n', 'NCT00000002\tclaude-opus-5\t2026-12-18\n']
    g1 = build(tmp, ['NCT00000001', 'NCT00000002'], rows)
    out = f'{tmp}/out.json'
    p = run(g1, out)
    if p.returncode != 0:
        fails.append(f'A: freeze exited {p.returncode}: {p.stderr.strip()[-300:]}')
    else:
        res = json.load(open(out))
        got = {(r['nct'], r['forecaster']): r.get('model') for r in res['forecasts']}
        want = {'NCT00000001': 'claude-opus-5-5', 'NCT00000002': 'claude-opus-5'}
        for (n, fc), m in got.items():
            if m != want[n]:
                fails.append(f'A: {n} {fc} model {m!r}, expected {want[n]!r}')
        want_md5 = hashlib.md5(open(f'{g1}/MODEL-MAP.tsv', 'rb').read()).hexdigest()
        if res.get('model_map_md5') != want_md5:
            fails.append(f'A: model_map_md5 {res.get("model_map_md5")!r}, expected {want_md5!r}')
        if res.get('model_map') != want:
            fails.append(f'A: model_map {res.get("model_map")!r}, expected {want!r}')

# --- B: a trial missing from the map
with tempfile.TemporaryDirectory() as tmp:
    g1 = build(tmp, ['NCT00000001', 'NCT00000002'], ['NCT00000001\tclaude-opus-5-5\t2026-12-04\n'])
    out = f'{tmp}/out.json'
    p = run(g1, out)
    if p.returncode == 0:
        fails.append('B: freeze succeeded with a trial missing from MODEL-MAP.tsv')
    elif 'MODEL-MAP' not in (p.stderr + p.stdout):
        fails.append(f'B: refusal does not name MODEL-MAP: {(p.stderr + p.stdout).strip()[-200:]}')
    if os.path.exists(out):
        fails.append('B: freeze wrote an output file on refusal')

# --- C: malformed map row
with tempfile.TemporaryDirectory() as tmp:
    g1 = build(tmp, ['NCT00000001'], ['NCT00000001\n'])
    out = f'{tmp}/out.json'
    p = run(g1, out)
    if p.returncode == 0:
        fails.append('C: freeze succeeded with a malformed MODEL-MAP.tsv row')
    if os.path.exists(out):
        fails.append('C: freeze wrote an output file on refusal')

print('test_model_field:', 'PASS' if not fails else 'FAIL')
for f in fails:
    print(' -', f)
sys.exit(1 if fails else 0)
