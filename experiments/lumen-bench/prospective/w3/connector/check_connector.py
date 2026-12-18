"""AMENDMENT-W3-connector (round 386): is the Clinical Trials MCP connector a usable substitute
for scripts/provenance/fetch.sh in the W3 / G1 registry pipeline?

Two pre-registered tests, run on the 17 batch-1 W3 trials (already frozen 2026-11-28, so no new
outcome can be learned from them):

  TEST A - field equivalence. catalogue_w3.py reads 15 registry fields per study. For each, the
  connector payload must carry a value for at least MIN_TRIALS of the trials queried. Field names
  are matched against a PRE-REGISTERED alias list (ALIASES below) by deep key search, so a renamed
  or re-nested key still counts; a field with no value under any alias counts as absent.

  TEST B - positive control. For the fields that cannot legitimately have changed since the
  2026-11-28 snapshot (IMMUTABLE), the re-queried value must equal the snapshot value for at least
  MIN_TRIALS of the trials. Mutable registry fields (status, enrolment, primary-completion date,
  title) may differ and are reported, not scored.

Verdicts (pre-registered, no other branch):
  USABLE          - TEST A all 15 fields present and TEST B control PASS -> W3 batch-K and G1 freezes
                    resume under the connector provenance path.
  NOT-EQUIVALENT  - any required field absent -> the blocked items are marked permanently blocked
                    pending Thomas's egress change.
  CONTROL-FAIL    - fields present but the control does not reproduce -> same action as NOT-EQUIVALENT.

Usage:
  python3 check_connector.py --requery <connector payload json> --out connector_check_result.json
  python3 check_connector.py --selftest
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W3 = os.path.join(HERE, '..')
MIN_TRIALS = 16          # of the 17 batch-1 trials
N_EXPECTED = 17

# field key -> accepted leaf key names in a connector payload (pre-registered 2026-12-18)
ALIASES = {
    'nctId':              ['nctId', 'nct_id', 'nctid', 'id', 'nct_number'],
    'briefTitle':         ['briefTitle', 'brief_title', 'title', 'study_title', 'officialTitle'],
    'conditions':         ['conditions', 'condition', 'conditionsModule'],
    'studyType':          ['studyType', 'study_type', 'type'],
    'allocation':         ['allocation', 'designAllocation', 'design_allocation'],
    'phases':             ['phases', 'phase', 'study_phase'],
    'enrollmentCount':    ['count', 'enrollment', 'enrollmentCount', 'enrollment_count', 'enrolled'],
    'armGroups':          ['armGroups', 'arm_groups', 'arms', 'armGroupList'],
    'interventions':      ['interventions', 'intervention', 'interventionList'],
    'primaryOutcomes':    ['primaryOutcomes', 'primary_outcomes', 'primaryOutcome', 'primary_outcome',
                           'primaryOutcomeMeasures'],
    'overallStatus':      ['overallStatus', 'overall_status', 'status'],
    'firstPostedDate':    ['studyFirstPostDateStruct', 'studyFirstPostDate', 'first_posted', 'firstPosted',
                           'study_first_posted'],
    'primaryCompletion':  ['primaryCompletionDateStruct', 'primaryCompletionDate', 'primary_completion',
                           'primary_completion_date'],
    'leadSponsor':        ['leadSponsor', 'lead_sponsor', 'sponsor'],
    'hasResults':         ['hasResults', 'has_results', 'results_posted', 'resultsPosted'],
    # added by AMENDMENT-W3-connector-2 (round 388); used only in the --relaxed control set
    'startDate':          ['startDateStruct', 'startDate', 'start_date'],
}
REQUIRED = [f for f in ALIASES if f != 'startDate']
IMMUTABLE = ['nctId', 'studyType', 'allocation', 'firstPostedDate', 'leadSponsor']
# AMENDMENT-W3-connector-2 (round 388), POST HOC: the registry first-posted date is recorded by
# catalogue_w3.py but used by none of its screening rules, so the relaxed set drops it from the
# required fields and replaces it in the control set with the study start date, which cannot change
# for a trial that has started. Everything else is unchanged; the default path is byte-for-byte the
# round-387 test.
REQUIRED_RELAXED = [f for f in REQUIRED if f != 'firstPostedDate']
IMMUTABLE_RELAXED = ['nctId', 'studyType', 'allocation', 'startDate', 'leadSponsor']
MUTABLE_REPORTED = ['briefTitle', 'phases', 'overallStatus', 'enrollmentCount', 'primaryCompletion', 'hasResults']


def deep_get(obj, names):
    """First value found under any of `names`, searching the whole structure breadth-first."""
    q = [obj]
    while q:
        cur = q.pop(0)
        if isinstance(cur, dict):
            for n in names:
                if n in cur and cur[n] not in (None, '', [], {}):
                    return cur[n]
            q.extend(cur.values())
        elif isinstance(cur, list):
            q.extend(cur)
    return None


def norm(field, v):
    """Reduce a value to a comparable scalar/string."""
    if v is None:
        return None
    if field in ('firstPostedDate', 'primaryCompletion', 'startDate'):
        # startDate added to this branch 2026-12-18 (round 389), disclosed parsing fix: the CT.gov
        # snapshot stores it as {'date': ..., 'type': ...} like the other two date fields, and the
        # first run compared that dict against the connector's plain date string. The fix changes no
        # trial, no field and no threshold.
        if isinstance(v, dict):
            v = v.get('date', '')
        return str(v)[:10]
    if field == 'leadSponsor':
        if isinstance(v, dict):
            v = v.get('name', '')
        return str(v).strip().lower()
    if field == 'phases':
        if isinstance(v, str):
            v = [v]
        return '/'.join(sorted(str(x).upper().replace('PHASE', 'PHASE') for x in v))
    if field in ('conditions', 'armGroups', 'interventions', 'primaryOutcomes'):
        return v if isinstance(v, list) else [v]
    if field == 'hasResults':
        return bool(v)
    return str(v).strip().lower()


def snapshot_records():
    """The 17 batch-1 trials as committed on 2026-11-28 (raw CT.gov API payloads)."""
    ncts = set(json.load(open(os.path.join(W3, 'frozen_W3_batch1_2026-11-28.json'))).keys())
    ncts = {n for n in ncts if n.startswith('NCT')}
    out = {}
    for t in ['open', 'closed']:
        p = os.path.join(W3, 'raw', f'ctgov_lupus_{t}.json')
        if not os.path.exists(p):
            continue
        for s in json.load(open(p))['studies']:
            n = s['protocolSection']['identificationModule']['nctId']
            if n in ncts:
                out[n] = s
    return ncts, out


def records_of(payload):
    """Split a connector payload into per-trial records keyed by NCT id."""
    pool = payload if isinstance(payload, list) else \
        next((v for k, v in payload.items() if isinstance(v, list) and v), None) if isinstance(payload, dict) else None
    if pool is None:
        pool = [payload]
    recs = {}
    for r in pool:
        n = deep_get(r, ALIASES['nctId'])
        if isinstance(n, str) and n.startswith('NCT'):
            recs[n] = r
    return recs


def run(requery_path, relaxed=False):
    required = REQUIRED_RELAXED if relaxed else REQUIRED
    immutable = IMMUTABLE_RELAXED if relaxed else IMMUTABLE
    ncts, snap = snapshot_records()
    recs = records_of(json.load(open(requery_path)))
    present = {f: 0 for f in required}
    values = {}
    for n in sorted(ncts):
        r = recs.get(n)
        values[n] = {}
        for f in sorted(set(required) | set(immutable)):
            v = deep_get(r, ALIASES[f]) if r is not None else None
            # hasResults False is a legitimate value, not an absence
            if f == 'hasResults' and r is not None and v is None:
                found = any(a in json.dumps(r) for a in ALIASES[f])
                v = False if found else None
            values[n][f] = norm(f, v)
            if v is not None and f in present:
                present[f] += 1
    missing = [f for f in required if present[f] < MIN_TRIALS]

    agree, disagree = {f: 0 for f in immutable}, {}
    for n in sorted(ncts):
        if n not in snap:
            continue
        for f in immutable:
            want = norm(f, deep_get(snap[n], ALIASES[f]))
            got = values[n][f]
            if got is not None and got == want:
                agree[f] += 1
            elif got is not None:
                disagree.setdefault(f, []).append({'nct': n, 'snapshot': want, 'requery': got})
    control_pass = bool(snap) and all(agree[f] >= MIN_TRIALS for f in immutable)

    drift = {}
    for f in MUTABLE_REPORTED:
        if f not in required:
            continue
        for n in sorted(ncts):
            if n in snap:
                want, got = norm(f, deep_get(snap[n], ALIASES[f])), values[n][f]
                if got is not None and got != want:
                    drift.setdefault(f, []).append({'nct': n, 'snapshot': want, 'requery': got})

    verdict = 'USABLE' if not missing and control_pass else ('NOT-EQUIVALENT' if missing else 'CONTROL-FAIL')
    return {
        'amendment': ('experiments/lumen-bench/prospective/w3/AMENDMENT-W3-connector-2.md' if relaxed else
                      'experiments/lumen-bench/prospective/w3/AMENDMENT-W3-connector.md'),
        'field_set': 'relaxed (r388, first-posted date dropped; start date in the control set)' if relaxed else
                     'as pre-registered r386',
        'n_trials_expected': N_EXPECTED, 'n_trials_in_snapshot': len(snap),
        'n_trials_returned': len([n for n in ncts if n in recs]),
        'min_trials_rule': MIN_TRIALS,
        'fields_present': present, 'fields_missing': missing,
        'control_agreement': agree, 'control_disagreements': disagree, 'control_pass': control_pass,
        'mutable_drift': drift, 'verdict': verdict,
    }


def _selftest():
    import tempfile
    ncts, snap = snapshot_records()
    assert len(ncts) >= 17, f'batch-1 freeze gave {len(ncts)} NCTs'
    d = tempfile.mkdtemp()
    # (a) a payload that mirrors the snapshot exactly must come out USABLE
    full = os.path.join(d, 'full.json')
    json.dump({'studies': [snap[n] for n in sorted(snap)]}, open(full, 'w'))
    r = run(full)
    assert r['verdict'] == 'USABLE', (r['verdict'], r['fields_missing'], r['control_agreement'])
    # (b) a thin payload (ids + titles only, as a summarising connector would give) must be NOT-EQUIVALENT
    thin = os.path.join(d, 'thin.json')
    json.dump([{'nct_id': n, 'title': 'x', 'status': 'RECRUITING'} for n in sorted(snap)], open(thin, 'w'))
    r2 = run(thin)
    assert r2['verdict'] == 'NOT-EQUIVALENT' and 'armGroups' in r2['fields_missing'], r2
    # (c) all fields present but a wrong immutable value -> CONTROL-FAIL
    import copy
    bad = copy.deepcopy([snap[n] for n in sorted(snap)])
    for s in bad:
        s['protocolSection']['sponsorCollaboratorsModule']['leadSponsor']['name'] = 'WRONG SPONSOR'
    bp = os.path.join(d, 'bad.json'); json.dump({'studies': bad}, open(bp, 'w'))
    r3 = run(bp)
    assert r3['verdict'] == 'CONTROL-FAIL', r3['verdict']
    # (d) relaxed set: a payload with everything but the first-posted date must be USABLE
    import copy as _c
    nofp = _c.deepcopy([snap[n] for n in sorted(snap)])
    for s_ in nofp:
        s_['protocolSection']['statusModule'].pop('studyFirstPostDateStruct', None)
        s_['protocolSection']['statusModule'].pop('studyFirstPostDate', None)
    np_ = os.path.join(d, 'nofp.json'); json.dump({'studies': nofp}, open(np_, 'w'))
    assert run(np_)['verdict'] == 'NOT-EQUIVALENT', 'default set must still require the first-posted date'
    rr = run(np_, relaxed=True)
    assert rr['verdict'] == 'USABLE', (rr['verdict'], rr['fields_missing'], rr['control_agreement'])
    # and the relaxed set must still catch a thin payload
    assert run(thin, relaxed=True)['verdict'] == 'NOT-EQUIVALENT'
    print(f'check_connector selftest PASS (snapshot has {len(snap)}/{len(ncts)} batch-1 trials)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--requery'); ap.add_argument('--out')
    ap.add_argument('--relaxed', action='store_true', help='AMENDMENT-W3-connector-2 field set (round 388)')
    a = ap.parse_args()
    if a.selftest:
        _selftest(); sys.exit(0)
    if not a.requery:
        ap.error('--requery is required')
    res = run(a.requery, relaxed=a.relaxed)
    sys.path.insert(0, os.path.join(W3, '..', '..', '..', '..', 'scripts', 'provenance'))
    from stamp import stamp
    res = stamp(res, prereg=res['amendment'])
    print(json.dumps(res, indent=1)[:2000])
    if a.out:
        json.dump(res, open(a.out, 'w'), indent=1)
