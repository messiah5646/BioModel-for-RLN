import json,urllib.request,urllib.parse,time,sys,re
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception as e: time.sleep(3)
    raise
term='(lupus OR "lupus nephritis" OR SLE OR "systemic lupus") AND gse[ETYP] AND "Homo sapiens"[ORGN] AND ("single cell" OR "single-cell" OR scRNA-seq OR snRNA-seq OR "single nucleus" OR CITE-seq OR spatial)'
r=json.loads(get(E+"esearch.fcgi?db=gds&retmax=2000&retmode=json&term="+urllib.parse.quote(term)))
ids=r["esearchresult"]["idlist"]; print("hits",len(ids))
out=[]
for i in range(0,len(ids),100):
    s=json.loads(get(E+"esummary.fcgi?db=gds&retmode=json&id="+",".join(ids[i:i+100])))
    for k in s["result"]["uids"]:
        x=s["result"][k]; out.append(dict(acc=x["accession"],title=x["title"],n=x["n_samples"],date=x["pdat"],summary=x["summary"]))
    time.sleep(0.4)
json.dump(out,open(sys.argv[1],"w"))
kw=re.compile(r"(before and after|pre- and post|pre and post|post-treatment|posttreatment|longitudinal|follow-up|after treatment|treated with|CAR[- ]?T|anifrolumab|belimumab|rituximab|daratumumab|obinutuzumab|teclistamab|blinatumomab|bispecific|mycophenol|tacrolimus|voclosporin|hydroxychloroquine|glucocorticoid|steroid|therapy|week|month|timepoint|time point|serial)",re.I)
c=[o for o in out if kw.search(o["title"]+" "+o["summary"])]
print("keyword candidates",len(c))
for o in c: print(o["acc"],o["n"],o["date"],"|",o["title"][:150])
