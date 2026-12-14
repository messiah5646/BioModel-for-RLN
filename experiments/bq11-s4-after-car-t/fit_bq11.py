"""BQ11 analysis (committed with the PREREG before any harvest, round 276)."""
import sys, json, csv, pathlib
from scipy.stats import beta
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
SEEN = {"41612420", "41644365"}
def cp(x, n): return (float(beta.ppf(.025, x, n-x+1)) if x > 0 else 0.0, float(beta.ppf(.975, x+1, n-x)) if x < n else 1.0)
def verdict(x, n):
    if n < 15: return "UNDERPOWERED"
    lo, hi = cp(x, n)
    if hi < 0.25: return "S4 SMALL"
    if lo >= 0.25: return "S4 SUBSTANTIAL"
    return "UNRESOLVED"
def run(rows):
    x = sum(int(r["events"]) for r in rows); n = sum(int(r["biopsied"]) for r in rows); lo, hi = cp(x, n)
    return dict(x=x, n=n, p=x/n if n else None, lo=lo, hi=hi, verdict=verdict(x, n))
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "power":
        print({n: cp(0, n)[1] for n in (11, 13, 15, 20, 30)}, {n: cp(1, n)[1] for n in (15, 20, 30)}, {n: cp(2, n)[1] for n in (20, 30)})
    else:
        rows = list(csv.DictReader(open(HERE / "biopsies.tsv"), delimiter="\t"))
        res = {"primary": run(rows), "unseen_only": run([r for r in rows if r["pmid"] not in SEEN])}
        print(json.dumps(res))
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq11_result.json").write_text(json.dumps(provenance.stamp({"rows": rows, "result": res}, prereg="experiments/bq11-s4-after-car-t/PREREG-BQ11.md"), indent=1))
