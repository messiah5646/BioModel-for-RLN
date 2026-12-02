"""W2 weekly scan (re-runnable). Usage: python -I scan_w2.py OUTDIR
Same query as W2-2026-11-22; diff vs geo_lupus_series.csv + previous W2 JSONs."""
import sys, json, csv, time, urllib.request, urllib.parse, re, glob, os
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
E_ = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(u, timeout=60).read()
        except Exception as e: time.sleep(3); err = e
    raise err
# Round-184 correction (found 2026-12-02): GEO summaries that say only "SLE" were missed (GSE304878, 5 SLE pts pre/post BCMA/CD19 CAR-T).
term = '(lupus OR "lupus nephritis" OR SLE OR "systemic lupus") AND gse[ETYP] AND ("single cell" OR "single-cell" OR scRNA-seq OR snRNA-seq OR "single nucleus" OR spatial OR CITE-seq)'
r = json.loads(get(E_+"esearch.fcgi?db=gds&retmax=2000&retmode=json&term="+urllib.parse.quote(term)))
ids = r["esearchresult"]["idlist"]; print("esearch hits", len(ids))
rows = []
for i in range(0, len(ids), 100):
    s = json.loads(get(E_+"esummary.fcgi?db=gds&retmode=json&id="+",".join(ids[i:i+100])))["result"]
    for k in s.get("uids", []):
        x = s[k]; rows.append(dict(acc=x.get("accession"), title=x.get("title"), n=x.get("n_samples"),
            date=x.get("pdat"), taxon=x.get("taxon"), gpl=x.get("gpl"), summary=x.get("summary", "")[:600]))
    time.sleep(0.4)
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(os.path.dirname(here))
known = {r_["accession"] if "accession" in r_ else list(r_.values())[0] for r_ in csv.DictReader(open(os.path.join(root, "data/real/catalogues/geo_lupus_series.csv")))}
for f in glob.glob(os.path.join(here, "geo_human_sc_lupus_*.json")):
    known |= {x["acc"] for x in json.load(open(f))}
human = [x for x in rows if x["taxon"] and "Homo sapiens" in x["taxon"]]
new = [x for x in human if x["acc"] not in known]
lup = [x for x in new if re.search(r"lupus|SLE\b|nephritis", (x["title"] or "")+" "+x["summary"], re.I)]
json.dump(dict(n_hits=len(rows), n_human=len(human), n_known=len(known), new_human=new, new_human_lupus=lup), open(os.path.join(out, "geo_scan.json"), "w"), indent=1)
print("hits", len(rows), "human", len(human), "new human", len(new), "new human lupus-text", len(lup))
for x in lup: print(x["acc"], x["date"], x["n"], x["title"])
# CELLxGENE
c = json.loads(get("https://api.cellxgene.cziscience.com/curation/v1/collections"))
hit = [dict(id=x.get("collection_id"), name=x.get("name"), revised=x.get("revised_at"), published=x.get("published_at"))
       for x in c if re.search(r"lupus|\bSLE\b|nephritis", (x.get("name") or "")+" "+(x.get("description") or ""), re.I)]
json.dump(dict(n_collections=len(c), lupus=hit), open(os.path.join(out, "cxg_scan.json"), "w"), indent=1)
print("cxg collections", len(c), "lupus", len(hit)); [print(h) for h in hit]
