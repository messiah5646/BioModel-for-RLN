"""Test before code (rule 9b) for the BQ32 held-out screen, round 425.

Run: python3 -I experiments/bq32-held-out-retrospective/test_screen_bq32.py
Exits non-zero on any wrong branch. Committed and verified FAILING before screen_bq32.py existed.

Every branch is a synthetic study built here; no file in data/ is read, so running this test
produces no count on the held-out set and does not touch the PREREG's one-hour clock.

Branches, one per screen rule in PREREG-BQ32 section 3, plus the held-out definition:
  PASS  randomised ph2 SLE trial, placebo arm, n >= 20, responder primary with both arms' counts
  R1    not randomised                      -> '1 not randomised phase 2/3 interventional'
  R2    not lupus                           -> '2 not SLE/LN'
  R3    no control arm                      -> '3 no placebo/SoC arm'
  R4    enrolled 19                         -> '4 enrolled < 20'
  R5a   primary endpoint is a mean change   -> '5 primary endpoint not a responder proportion'
  R5b   responder primary but the results table has no control-arm measurement
                                            -> '5b no arm-level counts for both arms'
  HELD  a trial whose id is in a LUMEN fitting table is not held out at all
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import screen_bq32 as S
except ImportError as e:
    print('screen_bq32 not importable yet (%s) - this is the expected pre-code failure' % e)
    sys.exit(1)

fails = []


def check(cond, msg):
    print(('  ok   ' if cond else '  FAIL ') + msg)
    if not cond:
        fails.append(msg)


def study(nct='NCT99000001', allocation='RANDOMIZED', phases=('PHASE2',), cond='Systemic Lupus Erythematosus',
          arms=(('drug', 'EXPERIMENTAL'), ('placebo', 'PLACEBO_COMPARATOR')), n=120,
          measure='SRI-4 response rate', param='COUNT_OF_PARTICIPANTS',
          groups=(('OG000', 'drug'), ('OG001', 'placebo')), values=(('OG000', '40'), ('OG001', '20')),
          denoms=(('OG000', '60'), ('OG001', '60'))):
    return {
        'hasResults': True,
        'protocolSection': {
            'identificationModule': {'nctId': nct, 'briefTitle': nct + ' study'},
            'conditionsModule': {'conditions': [cond]},
            'statusModule': {'overallStatus': 'COMPLETED'},
            'designModule': {'studyType': 'INTERVENTIONAL', 'phases': list(phases),
                             'designInfo': {'allocation': allocation},
                             'enrollmentInfo': {'count': n}},
            'armsInterventionsModule': {'armGroups': [{'label': a, 'type': t, 'description': a} for a, t in arms]},
            'outcomesModule': {'primaryOutcomes': [{'measure': measure, 'description': measure,
                                                    'timeFrame': 'Week 52'}]},
        },
        'resultsSection': {
            'outcomeMeasuresModule': {'outcomeMeasures': [{
                'type': 'PRIMARY', 'title': measure, 'timeFrame': 'Week 52', 'paramType': param,
                'unitOfMeasure': 'Participants',
                'groups': [{'id': g, 'title': t} for g, t in groups],
                'denoms': [{'units': 'Participants', 'counts': [{'groupId': g, 'value': v} for g, v in denoms]}],
                'classes': [{'categories': [{'measurements': [{'groupId': g, 'value': v} for g, v in values]}]}],
            }]},
        },
    }


print('Branch PASS - a clean randomised SLE trial with both arms in the results table')
r = S.screen_one(study(), used_ids=set())
check(r['screenable'] is True, 'screenable is True (got %r, reason %r)' % (r['screenable'], r.get('reason')))
check(r['reason'] == 'passed', "reason is 'passed' (got %r)" % r.get('reason'))

for label, kw, expected in [
    ('R1 not randomised', dict(allocation='NON_RANDOMIZED'), '1 not randomised phase 2/3 interventional'),
    ('R2 not lupus', dict(cond='Rheumatoid Arthritis'), '2 not SLE/LN'),
    ('R3 no control arm', dict(arms=(('drug a', 'EXPERIMENTAL'), ('drug b', 'EXPERIMENTAL'))), '3 no placebo/SoC arm'),
    ('R4 enrolled 19', dict(n=19), '4 enrolled < 20'),
    ('R5a mean-change primary', dict(measure='Change from baseline in SLEDAI-2K score'),
     '5 primary endpoint not a responder proportion'),
    ('R5b no control-arm measurement', dict(values=(('OG000', '40'),), denoms=(('OG000', '60'),)),
     '5b no arm-level counts for both arms'),
]:
    print('Branch ' + label)
    r = S.screen_one(study(**kw), used_ids=set())
    check(r['screenable'] is False, 'screened out')
    check(r['reason'] == expected, 'reason is %r (got %r)' % (expected, r.get('reason')))

print('Branch HELD - a trial already used by LUMEN is not held out')
r = S.screen_one(study(nct='NCT99000002'), used_ids={'NCT99000002'})
check(r['screenable'] is False, 'screened out')
check(r['reason'] == '0 already used by LUMEN (not held out)', 'reason names the held-out rule (got %r)' % r.get('reason'))

print('Branch ORDER - the held-out rule is checked before anything else')
r = S.screen_one(study(nct='NCT99000003', cond='Rheumatoid Arthritis'), used_ids={'NCT99000003'})
check(r['reason'] == '0 already used by LUMEN (not held out)',
      'a used id that also fails rule 2 reports the held-out rule (got %r)' % r.get('reason'))

print()
if fails:
    print('FAILED %d check(s):' % len(fails))
    for m in fails:
        print('  - ' + m)
    sys.exit(1)
print('all BQ32 screen checks passed')
