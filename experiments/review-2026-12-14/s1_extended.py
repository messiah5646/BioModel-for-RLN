"""Post hoc, not pre-registered: RT5's S1 with the three result papers the [si] search missed and a
drug-name search found (pubdir_check.py SECOND_PASS), plus AURA-LV's own paper.
Rebuilds public_dates.csv in a scratch folder and calls the locked run_rt5.run() unchanged.
Run from the repo root: python3 -I experiments/review-2026-12-14/s1_extended.py
"""
import os, sys, shutil, tempfile, json
import pandas as pd
sys.path.insert(0, 'experiments/lumen-bench/pubaug')
import run_rt5
EXTRA = {'NCT02141672': ('30420324', '2018-11-09'),   # AURA-LV, Kidney Int, epub
         'NCT00626197': ('23740801', '2013-09-01'),   # BELONG, Arthritis Rheum
         'NCT01135459': ('23172751', '2012-11-21'),   # Lupuzor/P140 IIb, Ann Rheum Dis, epub
         'NCT02660944': ('38325898', '2024-02-07')}   # RSLV-132 2a, Lupus Sci Med
src = os.path.join(run_rt5.HERE, 'public_dates.csv')
pdts = pd.read_csv(src, dtype=str)
for nct, (pm, jd) in EXTRA.items():
    i = pdts.index[pdts.nct == nct][0]
    old = pdts.at[i, 'journal_date']
    if pd.isna(old) or jd < str(old):
        pdts.at[i, 'pmid'] = pm; pdts.at[i, 'journal_date'] = jd
    pdts.at[i, 'first_public_date'] = min(x for x in (str(pdts.at[i, 'journal_date']), pdts.at[i, 'registry_date']) if x and x != 'nan')
tmp = tempfile.mkdtemp()
pdts.to_csv(os.path.join(tmp, 'public_dates.csv'), index=False)
shutil.copy(os.path.join(run_rt5.HERE, 'check_quotes.py'), tmp)
aug = os.path.join(run_rt5.HERE, 'pubaug_table.csv')
run_rt5.HERE = tmp
o = run_rt5.run(aug, write=False)
print('moved earlier:', int((pdts.first_public_date < pdts.registry_date).sum()), 'of', len(pdts))
print(json.dumps({k: o[k] for k in ['primary_combined', 'S1_earliest_public_date']}, indent=1))
