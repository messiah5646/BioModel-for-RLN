"""Render the fixed PROMPT-L / PROMPT-LP templates for each trial into prompts/<NCT>_<arm>.txt (PREREG-G1 s6)."""
import json, csv, os, collections, argparse
# AMENDMENT-G1-batchK (round 394): --questions/--blocks for a later batch; templates untouched.
_ap = argparse.ArgumentParser()
_ap.add_argument('--questions', default=None); _ap.add_argument('--blocks', default=None)
A = _ap.parse_args()
D = 'experiments/g1-reasoning'
os.makedirs(f'{D}/prompts', exist_ok=True)
lp = json.load(open(A.blocks or f'{D}/lp_blocks.json'))
Q = collections.defaultdict(list)
for r in csv.DictReader(open(A.questions or f'{D}/questions.csv')): Q[r['nct']].append(r)
for nct in sorted(lp):
    card = open(f'{D}/cards/{nct}.txt').read().rstrip('\n')
    qs = '\n'.join(f"[{r['arm_index']}] {r['question']}" for r in Q[nct])
    for arm in ('L', 'LP'):
        t = open(f'{D}/PROMPT-{arm}.txt').read()
        t = t.replace('{CARD}', card).replace('{QUESTIONS}', qs).replace('{LP_BLOCK}', lp[nct])
        open(f'{D}/prompts/{nct}_{arm}.txt', 'w').write(t)
print(len(lp) * 2, 'prompts')
