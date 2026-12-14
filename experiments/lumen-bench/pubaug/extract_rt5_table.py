# RT5 extraction helper as run on 2026-12-14. It reads PubMed/PMC texts fetched into /tmp (not committed: publisher text).
# Every number it writes is checked against its verbatim quote by check_quotes.py; the quotes are in pubaug_table.csv.
import json,glob,csv,sys
FT={}
for f in sorted(glob.glob('/tmp/rt5ft/*.json')):
    for a in json.load(open(f))['articles']: FT[a['identifiers']['pmid']]=(a.get('abstract') or '')+'\n'+(a.get('full_text') or '')
M=json.load(open('/tmp/rt5meta/all.json'))
def AB(p):
    a=M[p]['abstract']; return a if isinstance(a,str) else json.dumps(a)
def V(p, *frags, src=None):
    t=src if src is not None else FT[p]
    for fr in frags: assert fr in t, (p, fr)
    return ' | '.join(f.replace('\t',' ').replace('\n',' ') for f in frags)
rows=[]
def row(trial,nct,arm,mol,tgt,cls,wk,rd,nd,rc,nc,pmid,pub,quote,stratum):
    rows.append(dict(trial=trial,nct=nct,arm=arm,molecule=mol,target=tgt,cls=cls,week=wk,r_drug=rd,n_drug=nd,r_ctrl=rc,n_ctrl=nc,
        measure_drug=0,measure_ctrl=0,source='pubmed',pmid=pmid,pub_date=pub,quote=quote,stratum=stratum))
# HCQ children LN (36752895)
p='36752895'; ns='the HCQ group (n = 30) and the placebo group (n = 30)'
row('HCQ-paediatric-LN','NCT03687905','hydroxychloroquine','hydroxychloroquine','antimalarial','other',26,5,30,3,30,p,'2023-02-08',
    V(p,ns,'The cumulative probabilities of developing primary end-points (LN partial remission and complete remission) at 6 months of the HCQ group were 24 cases (80%) and 5 (17%), respectively','There was complete remission in three cases (10%)'),'LN')
row('HCQ-paediatric-LN','NCT03687905','hydroxychloroquine','hydroxychloroquine','antimalarial','other',52,18,30,12,30,p,'2023-02-08',
    V(p,ns,'at 12 m; primary end-points of the HCQ group were partial remission in 11 cases (37%), complete remission in 18 cases (60%)','placebo group that was partial remission in 13 cases (43%), complete remission in 12 cases (40%)'),'LN')
# ustekinumab ph2 (30249507) abstract only
p='30249507'
row('ustekinumab-ph2','NCT02349061','ustekinumab','ustekinumab','IL-12/23','slow',24,37,60,14,42,p,'2018-09-21',
    V(p,'At week 24, 37 (62%) of 60 patients in the ustekinumab group and 14 (33%) of 42 patients in the placebo group achieved an SRI-4 response',src=AB(p)),'SLE')
# low-dose IL-2 2020 (31537547)
p='31537547'
row('lowdose-IL2-ph2','NCT02465580','low-dose IL-2','IL-2','IL-2R','other',12,16,29,9,30,p,'2019-09-19',
    V(p,'The SRI-4 response rates of IL-2 and placebo groups at week 12 were 55.17% (16/29) and 30.00% (9/30), respectively.'),'SLE')
row('lowdose-IL2-ph2','NCT02465580','low-dose IL-2','IL-2','IL-2R','other',24,19,29,11,30,p,'2019-09-19',
    V(p,'the response rates proceeded for further 12 weeks until the end of follow-up period at week 24','At this time point, the SRI-4 response rate was 65.52% (19/29) in low-dose IL-2 group and 36.67% (11/30) in the placebo group'),'SLE')
# telitacicept 2b (38129117)
p='38129117'; hdr='Table 2 Clinical outcomes at week 48 (full analysis set)'
tr='SRI-4 response, n (%)\t47/62 (75.8)*\t41.9 (26.0, 57.8)\t<0.001\t43/63 (68.3)*\t34.4 (17.9, 50.8)\t<0.001\t44/62 (71.0)*\t37.1 (20.8, 53.4)\t<0.001\t21/62 (33.9)'
for arm,r,n in [('telitacicept 240 mg',47,62),('telitacicept 160 mg',43,63),('telitacicept 80 mg',44,62)]:
    row('telitacicept-ph2b','NCT02885610',arm,'telitacicept','BAFF/APRIL','slow',48,r,n,21,62,p,'2024-03-12',V(p,hdr,tr),'SLE')
# telitacicept ph3 (41092329) abstract only
p='41092329'
row('telitacicept-ph3','NCT04082416','telitacicept 160 mg','telitacicept','BAFF/APRIL','slow',52,112,167,55,168,p,'2025-10-16',
    V(p,'335 underwent randomization (167 to the telitacicept group and 168 to the placebo group)','At week 52, significantly more participants receiving telitacicept had a response on the modified SRI-4 than those receiving placebo (67.1% vs. 32.7%',src=AB(p)),'SLE')
# MUSE (28130918)
p='28130918'
w24='SRI(4) (excluding oral corticosteroid taper)\t41/102 (40.2)\t53/99 (53.5)\t1.77 (1.10–2.84)\t0.047\t59/104 (56.7)'
w52='SRI[4] (excluding oral corticosteroid taper)\t41/102 (40.2)\t62/99 (62.6)\t2.66 (1.64–4.31)\t<0.001\t56/104 (53.8)'
t=FT[p]; i=t.find('Table 2 Summary of efficacy'); seg=t[i:i+3000]
assert seg.find('Week 24')<seg.find(w24)<seg.find('Week 52')<seg.find(w52)
for arm,(r24,n),(r52,_) in [('anifrolumab 300 mg',(53,99),(62,99)),('anifrolumab 1000 mg',(59,104),(56,104))]:
    row('MUSE','NCT01438489',arm,'anifrolumab','IFNAR','fast',24,r24,n,41,102,p,'2017-02',V(p,'Week 24',w24),'SLE')
    row('MUSE','NCT01438489',arm,'anifrolumab','IFNAR','fast',52,r52,n,41,102,p,'2017-02',V(p,'Week 52',w52),'SLE')
# EMBRACE (34164944)
p='34164944'
row('EMBRACE','NCT01632241','belimumab 10 mg/kg IV','belimumab','BAFF','slow',52,146,299,62,149,p,'2021-12-09',
    V(p,'(n = 299)\t(n = 149)','The SRI–SLEDAI‐2K response rate at week 52, the primary efficacy end point of the double‐blind phase, was numerically but not statistically greater in the belimumab group (48.7%) compared with the placebo group (41.6%)'),'SLE')
out=sys.argv[1]
with open(out,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows),'rows', len({r['trial'] for r in rows}),'trials')
