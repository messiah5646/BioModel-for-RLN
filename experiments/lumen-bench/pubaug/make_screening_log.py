# RT5 extraction helper as run on 2026-12-14. It reads PubMed/PMC texts fetched into /tmp (not committed: publisher text).
# Every number it writes is checked against its verbatim quote by check_quotes.py; the quotes are in pubaug_table.csv.
import json,csv,sys
s=json.load(open('/tmp/rt5meta/all.json'))
extra={'21296403':'Efficacy and safety of belimumab in patients with active systemic lupus erythematosus (BLISS-52)',
 '22127708':'A phase III, randomized, placebo-controlled study of belimumab (BLISS-76)',
 '22337213':'Belimumab in the treatment of SLE: high disease activity predictors of response'}
R={}
def put(reason, ids):
    for p in ids.split(): R[p]=reason
INC='include'
put(INC,'36752895 30249507 31537547 38129117 41092329 28130918 34164944')
put('exclude: main efficacy table is per-protocol; ITT/mITT counts only in a supplement not openly reachable (extraction rule on arm N)','42014401')
put('exclude rule 3: trial already in the registry tables','21296403 22127708 22231479 23740801 24504810 25403681 26293163 26338095 27009916 27672124 28118533 29073347 29295825 30420324 31871140 32699034 32937045 33971155 34042314 34615636 35144924 35294813 36369798 36848918 36848919 39673415 39927615 40813108 41092316 41789864 37192040 23172751 38325898')
put('exclude: post hoc, subgroup, pooled, biomarker, PK or patient-reported analysis of a trial (not a primary report)','11530993 15818711 22337213 22806274 23263865 23524886 23529285 27220348 27353505 27471815 27488472 29420200 29671280 29792370 31769212 33010188 33568389 33626969 33629110 34116715 34528084 34560137 35238725 35578304 36039949 36058429 36208293 37463054 37947366 38110196 38140854 38551711 39648337 40317902 40389370 40451616 41052889 41663906 41870013 42055319 42173278 2024858')
put('exclude rule 1: open-label extension or continuation','24187095 29409143 29807477 33547784 34853089 36302567 37607780 40104960 40829888')
put('exclude rule 1: active comparator, maintenance or regimen comparison (not add-on vs placebo/SoC)','16820790 17728363 18042591 20605876 21976398 22087680 29105558 11863119')
put('exclude rule 1: crossover design','8355469 11349937 2643773 41324239')
put('exclude: phase 1, safety or PK study without the stratum endpoint','10606369 18511650 28780512 29127458 30113724 33245847 10025601')
put('exclude rule 1: open-label single-arm study','29551338')
put('exclude: not lupus','9864836 25281416 32665433')
put('exclude rule 4: an arm under 10 participants','28478399 27110697 22325903 7985937 41290616 29363990')
put('exclude rule 2: outcome is not complete renal response (LN) or SRI-4 (SLE)','18668592 19688181 21742514 40652432')
put('exclude rule 2/5: no per-arm complete-response counts openly readable','21876349 1569973')
put('exclude: review article','36750049')
put('exclude rule 2: no complete renal response reported (open-label paediatric belimumab study)','42128531')
put('exclude rule 2: arm N not printed with the SRI-4 result','42214214 35973803')
put('exclude rule 2: primary SRI-4 carries a steroid condition; plain SRI-4 counts not openly readable','41353079')
put('exclude rule 2/5: SRI-4 counts per arm not openly readable (abstract gives none; full text not open)','38923871 29563108 26038091 24748629')
put('exclude rule 2: SRI-4 shown only in a figure','33956056')
ln=open(sys.argv[1]).read().split(); sl=open(sys.argv[2]).read().split()
allp=sorted(set(ln)|set(sl),key=int)
miss=[p for p in allp if p not in R]; extra_keys=[p for p in R if p not in allp]
print('unassigned',miss,'not in search',extra_keys)
w=csv.writer(open(sys.argv[3],'w',newline=''))
w.writerow(['pmid','search','doi','title','decision','reason'])
for p in allp:
    t=s.get(p,{}).get('title') or extra.get(p,'')
    doi=(s.get(p,{}).get('identifiers') or {}).get('doi') or {'21296403':'10.1016/S0140-6736(10)61354-2','22127708':'10.1002/art.30613','22337213':'10.1136/annrheumdis-2011-200937'}.get(p,'')
    r=R.get(p,'UNASSIGNED')
    w.writerow([p,('LN' if p in ln else '')+('+' if p in ln and p in sl else '')+('SLE' if p in sl else ''),doi,t,'include' if r==INC else 'exclude',r])
from collections import Counter; print(Counter(R[p].split(':')[0] if R.get(p) else 'NA' for p in allp))
