"""BQ32 held-out screen (PREREG-BQ32 s2-s3, commit 7a9cb5a). Rounds 424/425.

screen_one() decides one study and is the whole of the screen logic; __main__ applies it to the
committed snapshot and writes the counts. Rules 1-4 mirror catalogue_w3.py deliberately, so the
screen is the project's existing instrument and not a new one. NO responder value is read by the
screen: rule 5b checks only that a measurement EXISTS for both an experimental and a control arm.
"""
import gzip, json, os, re, sys, csv
from collections import Counter

D = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(D, '..', 'lumen-bench')
SNAP = os.path.join(D, '..', '..', 'data', 'real', 'ctgov', 'lupus_with_results.json.gz')
USED_FILES = ['resp_table.csv', 'resp_table_plus_pub.csv', 'sle/sri4_table.csv', 'sle/bicla_table.csv',
              'regdocs/rt4_rows.csv', 'newtrials/candidates_frozen.csv', 'newtrials/ctgov_candidates.csv']

# the same expressions catalogue_w3.py uses, copied verbatim
RESP = re.compile(r'respon|remission|\bSRI\b|SRI-?\d|BICLA|\bCRR\b|\bPRR\b|\bORR\b', re.I)
NONDA = re.compile(r'vaccin|LLDAS|DORIS|CLASI|pharmacokinet|safety|adverse|pregnan|fatigue|cardiovasc|bone|thromb', re.I)
CTRL = re.compile(r'placebo|standard (of )?care|\bSoC\b|background|conventional', re.I)


def used_ids():
    out = set()
    for f in USED_FILES:
        p = os.path.join(B, f)
        if os.path.exists(p):
            out |= set(re.findall(r'NCT\d{8}', open(p).read()))
    return out


def _ctrl_group_ids(om, ctrl_labels):
    """Group ids in a results outcome whose title looks like a control arm."""
    out = set()
    for g in om.get('groups', []):
        t = (g.get('title') or '') + ' ' + (g.get('description') or '')[:200]
        if CTRL.search(t) or any(lbl and lbl.lower() in t.lower() for lbl in ctrl_labels):
            out.add(g.get('id'))
    return out


def screen_one(s, used_ids):
    """Return {'nct', 'screenable', 'reason', ...}. The reason strings are fixed by the PREREG."""
    p = s.get('protocolSection', {})
    nct = p.get('identificationModule', {}).get('nctId', '')
    title = p.get('identificationModule', {}).get('briefTitle', '')
    out = dict(nct=nct, title=title, screenable=False, reason='', outcome_title='', timeframe='')

    def no(reason):
        out['reason'] = reason
        return out

    # rule 0, checked first and deliberately before everything else
    if nct in used_ids:
        return no('0 already used by LUMEN (not held out)')

    dm = p.get('designModule', {}) or {}
    phases = set(dm.get('phases') or [])
    if (dm.get('studyType') != 'INTERVENTIONAL'
            or (dm.get('designInfo', {}) or {}).get('allocation') != 'RANDOMIZED'
            or not (phases & {'PHASE2', 'PHASE3'})):
        return no('1 not randomised phase 2/3 interventional')

    conds = ';'.join((p.get('conditionsModule', {}) or {}).get('conditions', []))
    if not re.search(r'systemic lupus|\bSLE\b|lupus nephritis', conds + ' ' + title, re.I):
        return no('2 not SLE/LN')

    arms = (p.get('armsInterventionsModule', {}) or {}).get('armGroups', []) or []
    ctrl = [a for a in arms if a.get('type') in ('PLACEBO_COMPARATOR', 'NO_INTERVENTION', 'SHAM_COMPARATOR')
            or (CTRL.search((a.get('label') or '') + ' ' + (a.get('description') or '')[:300])
                and a.get('type') != 'EXPERIMENTAL')]
    if not ctrl:
        return no('3 no placebo/SoC arm')

    n = ((dm.get('enrollmentInfo', {}) or {}).get('count', 0) or 0)
    if n < 20:
        return no('4 enrolled < 20')

    prim = (p.get('outcomesModule', {}) or {}).get('primaryOutcomes', []) or []
    resp = [o for o in prim
            if RESP.search((o.get('measure') or '') + ' ' + (o.get('description') or '')[:300])
            and not NONDA.search(o.get('measure') or '')]
    if not resp:
        return no('5 primary endpoint not a responder proportion')

    # rule 5b: a results-table entry for that outcome carrying a measurement for BOTH arms.
    # Only the PRESENCE of a measurement is inspected here; no value is read.
    ctrl_labels = [a.get('label') for a in ctrl]
    oms = ((s.get('resultsSection', {}) or {}).get('outcomeMeasuresModule', {}) or {}).get('outcomeMeasures', []) or []
    for o in resp:
        want = (o.get('measure') or '').strip().lower()
        for om in oms:
            t = (om.get('title') or '').strip().lower()
            if not (t == want or want[:40] in t or t[:40] in want):
                continue
            if om.get('paramType') not in ('COUNT_OF_PARTICIPANTS', 'NUMBER'):
                continue
            cg = _ctrl_group_ids(om, ctrl_labels)
            seen = set()
            for cls in om.get('classes', []) or []:
                for cat in cls.get('categories', []) or []:
                    for m in cat.get('measurements', []) or []:
                        if m.get('value') not in (None, ''):
                            seen.add(m.get('groupId'))
            if seen & cg and seen - cg:
                out.update(screenable=True, reason='passed', outcome_title=om.get('title', '')[:200],
                           timeframe=(om.get('timeFrame') or '')[:120])
                return out
    return no('5b no arm-level counts for both arms')


if __name__ == '__main__':
    u = used_ids()
    studies = json.load(gzip.open(SNAP))
    rows = [screen_one(s, u) for s in studies]
    c = Counter(r['reason'] for r in rows)
    print('snapshot studies:', len(studies), '| LUMEN-used ids in the fitting files:', len(u))
    for k, v in sorted(c.items()):
        print(f'  {v:4d}  {k}')
    ok = [r for r in rows if r['screenable']]
    print('SCREENABLE held-out trials:', len(ok), '| PREREG power floor: 20')
    with open(os.path.join(D, 'screen_bq32.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['nct', 'title', 'screenable', 'reason', 'outcome_title', 'timeframe'])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r['nct']))
    print('wrote screen_bq32.csv')
