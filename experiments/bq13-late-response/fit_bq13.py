"""BQ13 analysis (committed with the PREREG before harvest, round 292)."""
import sys, json, csv, pathlib, math
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
MEM = {"NOBILITY"}
def dd(r):
    t52, n_t, c52, n_c = int(r["t52"]), int(r["n_t"]), int(r["c52"]), int(r["n_c"]); t104, c104 = int(r["t104"]), int(r["c104"])
    p = lambda x, n: x/n; v = lambda x, n: p(x, n)*(1-p(x, n))/n
    d = (p(t104, n_t) - p(c104, n_c)) - (p(t52, n_t) - p(c52, n_c))
    return d, v(t104, n_t) + v(c104, n_c) + v(t52, n_t) + v(c52, n_c), n_t + n_c
def pool(rows):
    if not rows: return {"k": 0, "n": 0, "verdict": "UNDERPOWERED"}
    xs = [dd(r) for r in rows]; w = [1/v for _, v, _ in xs]; m = sum(wi*d for wi, (d, _, _) in zip(w, xs))/sum(w); se = sum(w)**-.5
    n = sum(x[2] for x in xs); k = len(xs); lo, hi = m - 1.96*se, m + 1.96*se
    v = "UNDERPOWERED" if k < 2 or n < 200 else ("LATE BENEFIT SUPPORTED" if lo > 0 else ("NOT SUPPORTED" if hi < 0.05 else "UNRESOLVED"))
    return dict(k=k, n=n, dd=m, lo=lo, hi=hi, per_trial=[round(x[0], 3) for x in xs], verdict=v)
if __name__ == "__main__":
    rows = list(csv.DictReader(open(HERE / "trials.tsv"), delimiter="\t"))
    res = {"primary": pool(rows), "without_memory_trial": pool([r for r in rows if r["trial"] not in MEM])}
    print(json.dumps(res))
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "bq13_result.json").write_text(json.dumps(provenance.stamp({"rows": rows, "result": res}, prereg="experiments/bq13-late-response/PREREG-BQ13.md"), indent=1))
