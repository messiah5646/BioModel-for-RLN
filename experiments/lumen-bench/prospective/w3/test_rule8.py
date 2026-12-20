"""Test before code (rule 9b) for AMENDMENT-W3-reportability rule 8, round 414/417.

Run: python3 experiments/lumen-bench/prospective/w3/test_rule8.py
Exits non-zero and prints FAIL lines if any branch is wrong. Written and verified FAILING
before catalogue_w3.py was touched; the pre-patch failure output is kept in RESULT-RULE8.

Branches, exactly as the amendment fixes them:
  A  INDUSTRY lead sponsor + a US facility  -> passes rule 8, reaches w3_candidates.csv
  B  INDUSTRY lead sponsor + no US facility -> screened out with the exact rule-8 string
  C  no leadSponsor.class key at all        -> screened out (fails, never passes by default)
                                               and counted in the missing-class tally
  R  regression: with --no-rule8 and the committed 2026-11-28 raw files, w3_screen.csv and
     w3_candidates.csv must come back BYTE-IDENTICAL to the committed ones. Batches 1-2 were
     screened without rule 8 and must stay reproducible.

Every branch runs the real script as a subprocess in a throw-away tree. Nothing in the repo
is written to.
"""
import csv, hashlib, json, os, shutil, subprocess, sys, tempfile

D = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(D, 'catalogue_w3.py')
RULE8 = '8 reportability (no industry sponsor or no US site)'
fails = []


def check(cond, msg):
    print(('  ok   ' if cond else '  FAIL ') + msg)
    if not cond:
        fails.append(msg)


def study(nct, sponsor_class='INDUSTRY', countries=('United States',), drop_class=False):
    """A study that passes rules 1-7, so only rule 8 can screen it out."""
    sponsor = {'name': 'Fixture Pharma'}
    if not drop_class:
        sponsor['class'] = sponsor_class
    return {
        'hasResults': False,
        'protocolSection': {
            'identificationModule': {'nctId': nct, 'briefTitle': f'{nct} systemic lupus erythematosus study'},
            'conditionsModule': {'conditions': ['Systemic Lupus Erythematosus']},
            'statusModule': {'overallStatus': 'RECRUITING',
                             'studyFirstPostDateStruct': {'date': '2026-01-01'},
                             'primaryCompletionDateStruct': {'date': '2028-01-01'}},
            'designModule': {'studyType': 'INTERVENTIONAL', 'phases': ['PHASE2'],
                             'designInfo': {'allocation': 'RANDOMIZED'},
                             'enrollmentInfo': {'count': 120}},
            'armsInterventionsModule': {
                'armGroups': [{'label': 'drug', 'type': 'EXPERIMENTAL', 'description': 'active'},
                              {'label': 'placebo', 'type': 'PLACEBO_COMPARATOR', 'description': 'placebo'}],
                'interventions': [{'name': 'fixturemab'}]},
            'outcomesModule': {'primaryOutcomes': [
                {'measure': 'SRI-4 response rate', 'description': 'proportion of responders',
                 'timeFrame': 'Week 52'}]},
            'sponsorCollaboratorsModule': {'leadSponsor': sponsor},
            'contactsLocationsModule': {'locations': [{'country': c} for c in countries]},
        },
    }


def run_fixture(studies, args=()):
    """Build a minimal tree, run the script in it, return (screen rows, candidate ncts, stdout)."""
    tmp = tempfile.mkdtemp(prefix='rule8_')
    try:
        d = os.path.join(tmp, 'lumen-bench', 'prospective', 'w3')
        os.makedirs(os.path.join(d, 'raw'))
        b = os.path.join(tmp, 'lumen-bench')
        os.makedirs(os.path.join(b, 'prospective', 'w1'))
        os.makedirs(os.path.join(b, 'prospective', 'rec1'))
        os.makedirs(os.path.join(b, 'prospective', 'w1-sle'))
        json.dump({}, open(os.path.join(b, 'prospective/w1/w1_frozen_2026-11-21.json'), 'w'))
        json.dump({}, open(os.path.join(b, 'prospective/rec1/frozen_REC1_2026-11-28.json'), 'w'))
        open(os.path.join(b, 'prospective/w1-sle/topline_screen.csv'), 'w').write('nct\n')
        json.dump({'studies': studies}, open(os.path.join(d, 'raw/ctgov_lupus_open.json'), 'w'))
        json.dump({'studies': []}, open(os.path.join(d, 'raw/ctgov_lupus_closed.json'), 'w'))
        shutil.copy(SCRIPT, d)
        r = subprocess.run([sys.executable, os.path.join(d, 'catalogue_w3.py'), *args],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return None, None, (r.stdout + r.stderr)
        screen = {row['nct']: row['failed_rule'] for row in
                  csv.DictReader(open(os.path.join(d, 'w3_screen.csv')))}
        cp = os.path.join(d, 'w3_candidates.csv')
        cands = [row['nct'] for row in csv.DictReader(open(cp))] if os.path.exists(cp) else []
        return screen, cands, r.stdout
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


print('Branch A - industry sponsor and a US site passes rule 8')
screen, cands, out = run_fixture([study('NCT90000001')])
if screen is None:
    check(False, 'script ran without error (got: %s)' % out.strip().splitlines()[-1:])
else:
    check(screen.get('NCT90000001', '').startswith('passed'), 'A is marked passed in w3_screen.csv')
    check('NCT90000001' in cands, 'A reaches w3_candidates.csv')

print('Branch B - industry sponsor, no US site, is screened out with the exact rule-8 string')
screen, cands, out = run_fixture([study('NCT90000002', countries=('China',))])
if screen is None:
    check(False, 'script ran without error (got: %s)' % out.strip().splitlines()[-1:])
else:
    check(screen.get('NCT90000002') == RULE8,
          'B failed_rule is exactly %r (got %r)' % (RULE8, screen.get('NCT90000002')))
    check('NCT90000002' not in cands, 'B does NOT reach w3_candidates.csv')

print('Branch C - a payload with no leadSponsor.class fails, and is counted')
screen, cands, out = run_fixture([study('NCT90000003', drop_class=True)])
if screen is None:
    check(False, 'script ran without error (got: %s)' % out.strip().splitlines()[-1:])
else:
    check(screen.get('NCT90000003') == RULE8, 'C is screened out by rule 8, not passed')
    check('NCT90000003' not in cands, 'C does NOT reach w3_candidates.csv')
    check('missing leadSponsor.class' in out,
          'the missing-class tally is printed (stdout had: %r)' % out.strip()[-200:])

print('Branch R - regression: --no-rule8 reproduces the committed 2026-11-28 outputs byte-identically')
tmp = tempfile.mkdtemp(prefix='rule8_reg_')
try:
    dst = os.path.join(tmp, 'lumen-bench')
    shutil.copytree(os.path.join(D, '..', '..'), dst, symlinks=True,
                    ignore=shutil.ignore_patterns('.git'))
    w3 = os.path.join(dst, 'prospective', 'w3')
    for f in ('w3_screen.csv', 'w3_candidates.csv'):
        os.remove(os.path.join(w3, f))
    shutil.copy(SCRIPT, w3)
    r = subprocess.run([sys.executable, os.path.join(w3, 'catalogue_w3.py'), '--no-rule8'],
                       capture_output=True, text=True)
    check(r.returncode == 0, '--no-rule8 is accepted and the script exits 0 (stderr: %r)'
          % r.stderr.strip()[-300:])
    if r.returncode == 0:
        for f in ('w3_screen.csv', 'w3_candidates.csv'):
            a = hashlib.md5(open(os.path.join(D, f), 'rb').read()).hexdigest()
            bb = hashlib.md5(open(os.path.join(w3, f), 'rb').read()).hexdigest()
            check(a == bb, '%s is byte-identical under --no-rule8 (%s vs %s)' % (f, a, bb))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print()
if fails:
    print('FAILED %d check(s):' % len(fails))
    for m in fails:
        print('  - ' + m)
    sys.exit(1)
print('all rule-8 checks passed')
