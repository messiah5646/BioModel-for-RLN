"""G1 write-once freeze (PREREG-G1 s6). Reads only prompts/ (comparison list) and raw/ replies; no outcome data.

Frozen forecast per (trial, forecaster, arm) = median across the 3 replicates of p_positive, logOR_point and each
interval end. sd_from_95 = median over replicates of (logOR_95 width / 3.92) (descriptive, for secondary scoring).
A replicate is valid if it parses, has one entry per listed comparison with matching index, p_positive in [0,1]
and numeric fields. A trial/forecaster with no valid replicate is frozen as p 0.5 / logOR 0 / sd 1 (s6 failures).
Usage: python3 freeze_g1.py OUT.json   (refuses to overwrite)
"""
import json, os, re, statistics, sys, hashlib
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(f'{D}/../..')
sys.path.insert(0, f'{ROOT}/scripts/provenance')
from stamp import stamp

out = sys.argv[1]
if os.path.exists(out):
    sys.exit(f'refusing to overwrite {out}')

trials = sorted({f.split('_')[0] for f in os.listdir(f'{D}/prompts')})
cmp_re = re.compile(r'^\[(\d+)\] (.*)$')
def comparisons(nct):
    lines = open(f'{D}/prompts/{nct}_L.txt', encoding='utf-8').read().splitlines()
    i = lines.index('Comparisons:')
    out = []
    for ln in lines[i + 1:]:
        m = cmp_re.match(ln)
        if not m:
            break
        out.append(m.group(2))
    return out

def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)

def valid(rep, n):
    try:
        arms = rep['arms']
        if len(arms) != n:
            return False
        for k, a in enumerate(arms):
            if a['index'] != k or not num(a['p_positive']) or not 0 <= a['p_positive'] <= 1:
                return False
            if not num(a['logOR_point']):
                return False
            for key in ('logOR_50', 'logOR_95'):
                if len(a[key]) != 2 or not all(num(v) for v in a[key]):
                    return False
        return True
    except Exception:
        return False

med = statistics.median
frozen, problems = [], []
for nct in trials:
    comps = comparisons(nct)
    for fc in ('L', 'LP'):
        reps = []
        for r in (1, 2, 3):
            p = f'{D}/raw/{nct}_{fc}_r{r}.json'
            try:
                rep = json.load(open(p))
            except Exception as e:
                problems.append(f'{nct} {fc} r{r}: {e}')
                continue
            if valid(rep, len(comps)):
                reps.append(rep)
            else:
                problems.append(f'{nct} {fc} r{r}: invalid structure')
        for k, c in enumerate(comps):
            if reps:
                A = [rp['arms'][k] for rp in reps]
                rec = {
                    'p_positive': med([a['p_positive'] for a in A]),
                    'logOR_point': med([a['logOR_point'] for a in A]),
                    'logOR_50': [med([a['logOR_50'][0] for a in A]), med([a['logOR_50'][1] for a in A])],
                    'logOR_95': [med([a['logOR_95'][0] for a in A]), med([a['logOR_95'][1] for a in A])],
                    'sd_from_95': round(med([(a['logOR_95'][1] - a['logOR_95'][0]) / 3.92 for a in A]), 4),
                    'knows_result_yes': sum(str(a.get('knows_result', '')).strip().lower() == 'yes' for a in A),
                    'n_valid_replicates': len(A),
                    'replicates_p_positive': [a['p_positive'] for a in A],
                    'default': False,
                }
            else:
                rec = {'p_positive': 0.5, 'logOR_point': 0.0, 'sd_from_95': 1.0, 'n_valid_replicates': 0,
                       'default': True}
            frozen.append({'nct': nct, 'forecaster': fc, 'arm_index': k, 'comparison': c, **rec})

raw_md5 = {f: hashlib.md5(open(f'{D}/raw/{f}', 'rb').read()).hexdigest() for f in sorted(os.listdir(f'{D}/raw'))}
result = {
    'what': 'G1 write-once freeze: reasoning-model forecasts (L = card only, LP = card + LUMEN prior) for unreported trials',
    'prereg': 'experiments/g1-reasoning/PREREG-G1.md',
    'model_configured': 'claude-opus-5-5 (Agent tool, general-purpose, no override; serving model can differ)',
    'n_trials': len(trials), 'n_raw_replies': len(raw_md5),
    'n_records': len(frozen), 'n_default_records': sum(r['default'] for r in frozen),
    'problems': problems,
    'raw_md5': raw_md5,
    'forecasts': frozen,
}
with open(out, 'x') as fh:
    json.dump(stamp(result, prereg='experiments/g1-reasoning/PREREG-G1.md'), fh, indent=1)
print(out, len(trials), 'trials', len(frozen), 'records', 'problems:', len(problems))
