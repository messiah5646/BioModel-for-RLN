"""BQ8 analysis (committed before any harvest, round 267) + synthetic power check of the PREREG-BQ8 rule."""
import sys, json, csv, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq6-s4-share")); from pool_bq6 import dl_pool
COMP = (0.70, 0.51, 0.86)   # anti-CD20 rescue ORR 12 mo, PMID 42806593 (fixed in PREREG)
PRED, HALF = 0.22, 0.11
def compare(r):
    se_pt = (r["hi"] - r["lo"]) / (2*1.96); se_c = (COMP[2] - COMP[1]) / (2*1.96)
    d = r["p"] - COMP[0]; se = (se_pt**2 + se_c**2) ** 0.5
    return dict(diff=d, lo=d-1.96*se, hi=d+1.96*se)
def verdict(r, c):
    if r["k"] < 3 or r["n"] < 20: return "UNDERPOWERED"
    if c["lo"] > 0 and c["lo"] <= PRED <= c["hi"]: return "LEVER SUPPORTED"
    if c["hi"] < HALF: return "LEVER TOO STRONG"
    return "UNRESOLVED"
def power(gap, k, rng, reps=2000):
    out = {}
    for _ in range(reps):
        n = rng.integers(3, 16, k); x = rng.binomial(n, min(0.99, COMP[0] + gap))
        r = dl_pool(x, n); v = verdict(r, compare(r)); out[v] = out.get(v, 0) + 1
    return {a: round(b/reps, 3) for a, b in sorted(out.items())}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "power":
        rng = np.random.default_rng(267)
        res = {f"gap{g}_k{k}": power(g, k, rng) for g in (-0.2, -0.1, 0.0, 0.11, 0.22, 0.29) for k in (3, 5, 8)}
        for a, b in res.items(): print(a, b)
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq8_power.json").write_text(json.dumps(provenance.stamp({"n_i": "U[3,15]", "results": res}, prereg="experiments/bq8-plasma-lever/PREREG-BQ8.md"), indent=1))
    else:
        rows = list(csv.DictReader(open(HERE / "cohorts.tsv"), delimiter="\t"))
        r = dl_pool([int(x["resp"]) for x in rows], [int(x["n"]) for x in rows]); c = compare(r)
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        out = provenance.stamp({"pool": r, "vs_cd20": c, "verdict": verdict(r, c)}, prereg="experiments/bq8-plasma-lever/PREREG-BQ8.md")
        (HERE / "bq8_result.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
