"""BQ10 analysis (committed with the PREREG before any harvest, round 272) + synthetic power check."""
import sys, json, csv, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
PRED = 0.86
def logrr(xr, nr, xn, nn):
    if min(xr, nr - xr, xn, nn - xn) == 0: xr, nr, xn, nn = xr + .5, nr + 1, xn + .5, nn + 1
    return np.log((xr/nr)/(xn/nn)), 1/xr - 1/nr + 1/xn - 1/nn
def dl(ys, vs):
    y, v = np.array(ys), np.array(vs); w = 1/v; yf = (w*y).sum()/w.sum(); k = len(y)
    Q = (w*(y-yf)**2).sum(); c = w.sum() - (w**2).sum()/w.sum(); t2 = max(0., (Q-(k-1))/c) if k > 1 else 0.
    ws = 1/(v+t2); m = (ws*y).sum()/ws.sum(); se = ws.sum()**-.5
    return dict(rr=float(np.exp(m)), lo=float(np.exp(m-1.96*se)), hi=float(np.exp(m+1.96*se)), tau2=float(t2), k=k)
def verdict(r, n):
    if r["k"] < 3 or n < 300: return "UNDERPOWERED"
    if r["hi"] < 1: return "ACCUMULATION SUPPORTED"
    if r["lo"] > PRED: return "ACCUMULATION NOT SUPPORTED"
    return "UNRESOLVED"
def power(rr, k, rng, reps=2000, p_new=0.40):
    out = {}
    for _ in range(reps):
        ys, vs, N = [], [], 0
        for _ in range(k):
            n = int(rng.integers(60, 230)); nr = int(round(n*rng.uniform(.3, .5))); nn = n - nr
            xr = rng.binomial(nr, p_new*rr); xn = rng.binomial(nn, p_new)
            y, v = logrr(xr, nr, xn, nn); ys.append(y); vs.append(v); N += n
        a = verdict(dl(ys, vs), N); out[a] = out.get(a, 0) + 1
    return {a: round(b/reps, 3) for a, b in sorted(out.items())}
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "power":
        rng = np.random.default_rng(272)
        res = {f"rr{r}_k{k}": power(r, k, rng) for r in (1.0, 0.86, 0.75, 0.65) for k in (3, 5, 8)}
        for a, b in res.items(): print(a, b)
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq10_power.json").write_text(json.dumps(provenance.stamp({"arm_n": "U[60,230], relapsing 30-50%, p_new 0.40", "results": res}, prereg="experiments/bq10-relapse-accumulation/PREREG-BQ10.md"), indent=1))
    else:
        rows = list(csv.DictReader(open(HERE / "arms.tsv"), delimiter="\t"))
        ys, vs = zip(*[logrr(int(r["x_rel"]), int(r["n_rel"]), int(r["x_new"]), int(r["n_new"])) for r in rows])
        N = sum(int(r["n_rel"]) + int(r["n_new"]) for r in rows)
        r = dl(ys, vs); r["n"] = N; r["verdict"] = verdict(r, N); print(json.dumps(r))
        sys.path.insert(0, str(ROOT)); from lumen import provenance
        (HERE / "bq10_result.json").write_text(json.dumps(provenance.stamp({"arms": rows, "pool": r}, prereg="experiments/bq10-relapse-accumulation/PREREG-BQ10.md"), indent=1))
