"""AMENDMENT-W3-connector-3 s2.4: turn stamped get_trial_details payloads into CT.gov-shaped raw files
for catalogue_w3.py (committed md5 2ad1a322cb8f5b46aa44681300185a99), run UNCHANGED in this directory.

Inputs
  --payload   connector/payload_details_batchK_<date>.json  ({"_format": str, "trials": [field-subset records]})
  --enum      connector/enumeration_batchK_<date>.json      ({"open": [nct...], "closed": [nct...], "totals": {...}})
  --committed the 2026-11-28 id set (one NCT per line) derived from ../w3/raw/ctgov_lupus_*.json
Outputs raw/ctgov_lupus_open.json and raw/ctgov_lupus_closed.json, each {"studies": [...]}, holding ONLY the NEW
records, split by the status group they were enumerated in.

Guards (s3): every NEW id must be in the enumeration; every payload record must be NEW (disjoint from --committed);
every record must carry has_results; a NEW id with no record is reported and dropped, never screened on a probe.
`first_posted` is unavailable on any connector path, so studyFirstPostDateStruct.date is written as 'NA (connector)'
(round 389). No screening rule reads it (AMENDMENT-W3-connector-2 s0).
"""
import json, argparse, sys, os

OPEN_ST = {'RECRUITING', 'NOT_YET_RECRUITING', 'ENROLLING_BY_INVITATION'}


def to_ctgov(r):
    """Map one field-subset connector record into the CT.gov nesting catalogue_w3.py reads."""
    return {
        'hasResults': bool(r.get('has_results')),
        'protocolSection': {
            'identificationModule': {'nctId': r['nct_id'], 'briefTitle': r.get('brief_title', '')},
            'conditionsModule': {'conditions': list(r.get('conditions') or [])},
            'designModule': {
                'studyType': r.get('study_type', ''),
                'phases': list(r.get('phase') or []),
                'designInfo': {'allocation': r.get('allocation', '')},
                'enrollmentInfo': {'count': r.get('enrollment') or 0},
            },
            'armsInterventionsModule': {
                'armGroups': [{'label': a.get('label', ''), 'type': a.get('type', ''),
                               'description': a.get('description', '') or ''} for a in (r.get('arms') or [])],
                'interventions': [{'name': i} for i in (r.get('interventions') or [])],
            },
            'statusModule': {
                'overallStatus': r.get('status', ''),
                'studyFirstPostDateStruct': {'date': 'NA (connector)'},
                'primaryCompletionDateStruct': {'date': r.get('primary_completion_date', '') or ''},
            },
            'outcomesModule': {'primaryOutcomes': [
                {'measure': o.get('measure', ''), 'timeFrame': o.get('time_frame', '') or '',
                 'description': o.get('description', '') or ''} for o in (r.get('primary_outcomes') or [])]},
            'sponsorCollaboratorsModule': {'leadSponsor': {'name': r.get('sponsor', '') or ''}},
        },
    }


def build(payload, enum, committed, outdir, report=print):
    enum_open, enum_closed = set(enum['open']), set(enum['closed'])
    enumerated = enum_open | enum_closed
    new_ids = enumerated - set(committed)
    recs = {}
    for r in payload['trials']:
        nct = r['nct_id']
        if nct in committed:
            raise SystemExit('guard: payload holds an id already in the committed 2026-11-28 pull: ' + nct)
        if nct not in enumerated:
            raise SystemExit('guard: payload holds an id absent from the enumeration: ' + nct)
        if 'has_results' not in r:
            report('dropped (no has_results, screening rule 1 reads it): ' + nct); continue
        recs[nct] = r
    missing = sorted(new_ids - set(recs))
    if missing:
        report('NEW ids with no value-level payload, dropped from the batch: ' + ', '.join(missing))
    groups = {'open': [], 'closed': []}
    for nct, r in sorted(recs.items()):
        groups['open' if r.get('status') in OPEN_ST else 'closed'].append(to_ctgov(r))
    os.makedirs(outdir, exist_ok=True)
    for g, studies in groups.items():
        with open(os.path.join(outdir, f'ctgov_lupus_{g}.json'), 'w') as f:
            json.dump({'studies': studies}, f, indent=1)
    report(f'enumerated {len(enumerated)} ({len(enum_open)} open, {len(enum_closed)} closed); '
           f'committed {len(committed)}; NEW {len(new_ids)}; written {len(recs)} '
           f'({len(groups["open"])} open, {len(groups["closed"])} closed); dropped {len(missing)}')
    return dict(enumerated=len(enumerated), new=len(new_ids), written=len(recs), dropped=missing)


def _selftest():
    rec = dict(nct_id='NCT00000001', brief_title='A randomised trial in systemic lupus erythematosus',
               status='RECRUITING', phase=['PHASE3'], study_type='INTERVENTIONAL', allocation='RANDOMIZED',
               conditions=['Systemic Lupus Erythematosus'], interventions=['drug', 'Placebo'],
               arms=[{'label': 'A', 'type': 'EXPERIMENTAL', 'description': 'drug'},
                     {'label': 'B', 'type': 'PLACEBO_COMPARATOR', 'description': 'Placebo'}],
               sponsor='Sp', enrollment=100, start_date='2026-01', primary_completion_date='2028-01',
               primary_outcomes=[{'measure': 'SRI-4 response', 'time_frame': 'Week 52', 'type': 'PRIMARY'}],
               has_results=False)
    enum = {'open': ['NCT00000001', 'NCT00000002'], 'closed': ['NCT00000003']}
    out = '/tmp/_bk_selftest'
    log = []
    r = build({'trials': [rec]}, enum, {'NCT00000003'}, out, report=log.append)
    assert r['new'] == 2 and r['written'] == 1 and r['dropped'] == ['NCT00000002'], r
    s = json.load(open(out + '/ctgov_lupus_open.json'))['studies'][0]
    assert s['protocolSection']['designModule']['designInfo']['allocation'] == 'RANDOMIZED'
    assert s['protocolSection']['statusModule']['studyFirstPostDateStruct']['date'] == 'NA (connector)'
    assert s['hasResults'] is False
    for bad, why in (([dict(rec, nct_id='NCT00000003')], 'committed'), ([dict(rec, nct_id='NCT00000009')], 'enumeration')):
        try:
            build({'trials': bad}, enum, {'NCT00000003'}, out, report=log.append)
        except SystemExit as e:
            assert why in str(e), e
        else:
            raise AssertionError('guard did not fire: ' + why)
    norec = dict(rec); norec.pop('has_results')
    log2 = []
    r2 = build({'trials': [norec]}, enum, {'NCT00000003'}, out, report=log2.append)
    assert r2['written'] == 0 and any('no has_results' in m for m in log2), log2
    print('selftest PASS')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--payload'); ap.add_argument('--enum'); ap.add_argument('--committed')
    ap.add_argument('--outdir', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw'))
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        _selftest(); sys.exit(0)
    committed = {l.strip() for l in open(a.committed) if l.strip()}
    build(json.load(open(a.payload)), json.load(open(a.enum)), committed, a.outdir)
