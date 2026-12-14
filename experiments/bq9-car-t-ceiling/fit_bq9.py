"""BQ9 analysis (committed with the PREREG, before any harvest, round 269) + synthetic power check."""
import sys, json, csv, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq6-s4-share")); from pool_bq6 import dl_pool
CEIL, FLOOR = 0.86, 0.77          # 1 - S2 for S2 = 0.14 and 0.23 (r268)
def verdict(r):
    if r["k"] < 3 or r["n"] < 20: return "UNDERPOWERED"
    if r["lo"] > CEIL: return "CEILING BROKEN"
    if r["hi"] < FLOOR: return "BELOW CEILING"
    return "CONSISTENT"
from scipy.stats import beta
def secondary(x, n):
    """Secondary (pre-registered): pooled counts, exact one-sided 95% Clopper-Pearson lower bound."""
    X, N = int(sum(x)), int(sum(n)); lo = float(beta.ppf(0.05, X, N - X + 1)) if X > 0 else 0.0
    return dict(X=X, N=N, lo1=lo, strained=bool(lo > CEIL))
def power(p, k, rng, reps=2000):
    out = {}
    for _ in range(reps):
        n = rng.integers(3, 16, k); x = rng.binomial(n, p)
        v = verdict(dl_pool(x, n)); out[v] = out.get(v, 0) + 1
        if secondary(x, n)["strained"]: out["sec_STRAINED"] = out.get("sec_STRAINED", 0) + 1
    return {a: round(b/reps, 3) for a, b in sorted(out.items())}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "power":
        rng = np.random.default_rng(269)
        res = {f"p{p}_k{k}": power(p, k, rng) for p in (0.70, 0.80, 0.86, 0.92, 0.97, 1.0) for k in (3, 5, 8)}
        for a, b in res.items(): print(a, b)
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq9_power.json").write_text(json.dumps(provenance.stamp({"n_i": "U[3,15]", "results": res}, prereg="experiments/bq9-car-t-ceiling/PREREG-BQ9.md"), indent=1))
    else:
        rows = list(csv.DictReader(open(HERE / "cohorts.tsv"), delimiter="\t"))
        r = dl_pool([int(x["resp"]) for x in rows], [int(x["n"]) for x in rows])
        r["verdict"] = verdict(r); r["secondary"] = secondary([int(x["resp"]) for x in rows], [int(x["n"]) for x in rows]); print(json.dumps(r))
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq9_result.json").write_text(json.dumps(provenance.stamp({"cohorts": rows, "pool": r}, prereg="experiments/bq9-car-t-ceiling/PREREG-BQ9.md"), indent=1))
