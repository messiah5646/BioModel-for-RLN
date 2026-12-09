"""BQ12 analysis (committed with the PREREG before any harvest, round 281) + power check."""
import sys, json, csv, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq6-s4-share")); from pool_bq6 import dl_pool
SEEN = {"41612420", "41935952", "40866583", "41541778"}
def compare(a, b):                                  # a = CD19-class, b = BCMA-class
    se = lambda r: (r["hi"] - r["lo"]) / (2*1.96)
    d = a["p"] - b["p"]; s = (se(a)**2 + se(b)**2) ** .5
    return dict(diff=d, lo=d - 1.96*s, hi=d + 1.96*s)
def verdict(a, b, c):
    if min(a["k"], b["k"]) < 3 or min(a["n"], b["n"]) < 20: return "UNDERPOWERED"
    if c["lo"] > 0: return "DURABILITY LEVER SUPPORTED"
    if c["hi"] < 0.10: return "NOT SUPPORTED"
    return "UNRESOLVED"
def run(rows):
    g = {c: [r for r in rows if r["cls"] == c] for c in ("CD19", "BCMA")}
    if not g["CD19"] or not g["BCMA"]: return {"verdict": "UNDERPOWERED", "k": {c: len(v) for c, v in g.items()}}
    a, b = (dl_pool([int(r["relapsed"]) for r in g[c]], [int(r["n"]) for r in g[c]]) for c in ("CD19", "BCMA"))
    c = compare(a, b); return dict(cd19=a, bcma=b, diff=c, verdict=verdict(a, b, c))
def power(pa, pb, k, rng, reps=2000):
    out = {}
    for _ in range(reps):
        na, nb = rng.integers(4, 16, k), rng.integers(4, 16, k)
        a, b = dl_pool(rng.binomial(na, pa), na), dl_pool(rng.binomial(nb, pb), nb)
        v = verdict(a, b, compare(a, b)); out[v] = out.get(v, 0) + 1
    return {x: round(y/reps, 3) for x, y in sorted(out.items())}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "power":
        rng = np.random.default_rng(281)
        res = {f"pa{pa}_pb{pb}_k{k}": power(pa, pb, k, rng) for pa, pb in ((0.10, 0.10), (0.25, 0.05), (0.20, 0.10), (0.35, 0.05)) for k in (3, 5, 8)}
        for x, y in res.items(): print(x, y)
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq12_power.json").write_text(json.dumps(provenance.stamp({"n_i": "U[4,15]", "results": res}, prereg="experiments/bq12-car-t-durability/PREREG-BQ12.md"), indent=1))
    else:
        rows = list(csv.DictReader(open(HERE / "cohorts.tsv"), delimiter="\t"))
        res = {"primary": run(rows), "unseen_only": run([r for r in rows if r["pmid"] not in SEEN])}
        print(json.dumps(res))
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq12_result.json").write_text(json.dumps(provenance.stamp({"rows": rows, "result": res}, prereg="experiments/bq12-car-t-durability/PREREG-BQ12.md"), indent=1))
