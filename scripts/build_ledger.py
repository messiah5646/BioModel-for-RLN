"""Build docs/TEST-LEDGER.md: every PREREG file in the repo, when it was first committed, and the first
verdict word found in a RESULT file beside it. Run from the repo root."""
import re, subprocess, pathlib, sys
root = pathlib.Path(sys.argv[1])
VERD = re.compile(r'\b(PASS|FAIL|INCONCLUSIVE|UNDERPOWERED|ROBUST(?:-NEUTRAL)?|NOT VALIDATED|SUPPORTED|NOT DISCRIMINATING|UNAVAILABLE|CLASS-NEUTRAL|IMPLAUSIBLE-STRENGTH|UNRESOLVED|EXPLORATORY|KEEP-OPEN|SWITCH|ADD)\b')
CONF = {  # the paper's primary tests, by path, with verdicts as reported in the preprint section 3.1/3.2
    'experiments/lumen-bench/timeforward/PREREG-RT1.md': 'FAIL for the shrunk early update; pooled vs null in secondary S3 (preprint 3.1-3.2)',
    'experiments/lumen-bench/control-arm/PREREG-RT2.md': 'INCONCLUSIVE overall, LN FAIL (preprint 3.1)',
    'experiments/lumen-v3/PREREG-O1.md': 'INCONCLUSIVE (preprint 3.1)',
    'experiments/lumen-v3/PREREG-O2.md': 'FAIL (preprint 3.1)',
    'experiments/lumen-v3/PREREG-O3.md': 'INCONCLUSIVE (preprint 3.1)',
    'experiments/lumen-v3/PREREG-CAL1.md': 'FAIL (preprint 3.1)'}
NOTE = {  # exploratory tests whose scraped verdict word needs its qualifier beside it
    'experiments/lumen-bench/pubaug/PREREG-RT5.md': 'PASS by the locked code; UNDERPOWERED on a strict journal-only count; headline label not raised (RESULT-RT5.md)',
    'experiments/lumen-bench/calib/PREREG-RT6.md': 'INCONCLUSIVE: M4/M1 0.99 (0.87-1.11); M1 stays default (RESULT-RT6.md)'}
def first_commit(p):
    out = subprocess.run(['git', '-C', str(root), 'log', '--diff-filter=A', '--format=%cs', '--', str(p)],
                         capture_output=True, text=True).stdout.split()
    return out[-1] if out else ''
rows = []
for p in sorted(root.rglob('PREREG*')):
    if '.git' in p.parts or not p.is_file() or 'TEMPLATE' in p.name: continue
    rel = p.relative_to(root)
    tid = re.sub(r'^PREREG[-_]?', '', p.stem) or p.parent.name
    verdict = ''
    for r in sorted(p.parent.glob('RESULT*')):
        m = VERD.search(r.read_text(errors='ignore'))
        if m: verdict = f'{m.group(1)} ({r.name})'; break
    data = 'simulation' if re.search(r'sim|pow|cure|bq', str(rel), re.I) else 'see PREREG'
    kind = 'confirmatory (paper primary)' if str(rel) in CONF else 'exploratory'
    if str(rel) in CONF: verdict = CONF[str(rel)]
    if str(rel) in NOTE: verdict = NOTE[str(rel)]
    rows.append((tid, str(rel), first_commit(rel), verdict or 'no RESULT file beside PREREG (see round docs)', kind))
print('# Test ledger (generated 2026-12-12 by scripts/build_ledger.py)\n')
print('Every pre-registration file in this repository, when it was first committed, and the first verdict word found in a '
      'RESULT file in the same folder. Only the six tests marked confirmatory support the paper\'s primary claims; all others '
      'are exploratory or procedural. Many tests reuse the same 50-60 trial table, so a reader should weigh any single '
      'exploratory result against this whole list. Verdicts are scraped automatically: check the RESULT file before relying on one.\n')
print(f'Count: {len(rows)} PREREG files (template excluded); {sum(r[4].startswith("confirm") for r in rows)} confirmatory.\n')
print('| Test | PREREG file | First committed | Verdict (auto-scraped) | Role |\n|---|---|---|---|---|')
for r in rows: print('| ' + ' | '.join(x.replace('|', '/') for x in r) + ' |')
