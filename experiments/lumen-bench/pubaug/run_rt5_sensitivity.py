import sys,json
sys.path.insert(0,'experiments/lumen-bench/pubaug')
import run_rt5
out={}
for k,p in [('strict_journal_only_4',' /tmp/rt5sens/strict.csv'.strip()),('plus_IL2_IIb_per_protocol','/tmp/rt5sens/withIL2b.csv')]:
    o=run_rt5.run(p,write=False); out[k]={x:o[x] for x in ['journal_only_trials_included','primary_combined','verdict','secondary_LN','secondary_SLE','secondary_journal_only']}
print(json.dumps(out,indent=1))
json.dump(out,open('/tmp/rt5sens/sens.json','w'),indent=1)
