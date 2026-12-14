"""BQ6 pooling (DerSimonian-Laird on logit proportions) + synthetic power check of the PREREG-BQ6 decision rule.
Code committed before any harvest (round 257). No literature data used here."""
import json, sys, pathlib
import numpy as np

def dl_pool(x, n):
    x, n = np.asarray(x, float), np.asarray(n, float)
    xa, na = x + 0.5, n + 1.0                      # continuity correction (all studies)
    y = np.log(xa / (na - xa)); v = 1/xa + 1/(na - xa)
    w = 1/v; yf = (w*y).sum()/w.sum()
    Q = (w*(y-yf)**2).sum(); k = len(y)
    c = w.sum() - (w**2).sum()/w.sum()
    tau2 = max(0.0, (Q-(k-1))/c) if k > 1 else 0.0
    ws = 1/(v+tau2); m = (ws*y).sum()/ws.sum(); se = ws.sum()**-0.5
    ex = lambda z: 1/(1+np.exp(-z))
    return dict(p=float(ex(m)), lo=float(ex(m-1.96*se)), hi=float(ex(m+1.96*se)), tau2=float(tau2), k=int(k), n=int(n.sum()))

def verdict(r, rq=None):
    if r["k"] < 3 or r["n"] < 40: return "UNDERPOWERED"
    if r["hi"] < 0.25: return "ALL-COMERS"
    if rq is not None and rq["k"] >= 2 and rq["lo"] >= 0.25: return "STRATIFY-STANDS"
    return "UNRESOLVED"

def sim(p_true, tau, k, rng, reps=2000, q_frac=0.5, q_ratio=1.0):
    out = {}
    for _ in range(reps):
        n = rng.integers(8, 31, k); mu = np.log(p_true/(1-p_true))
        pi = 1/(1+np.exp(-(mu + tau*rng.standard_normal(k))))
        x = rng.binomial(n, pi)
        nq = rng.binomial(n, q_frac); pq = np.clip(pi*q_ratio, 0, 1); xq = rng.binomial(nq, pq)
        keep = nq >= 3
        rq = dl_pool(xq[keep], nq[keep]) if keep.sum() >= 2 else None
        v = verdict(dl_pool(x, n), rq); out[v] = out.get(v, 0) + 1
    return {k_: round(c/reps, 3) for k_, c in sorted(out.items())}

if __name__ == "__main__":
    rng = np.random.default_rng(256)
    res = {}
    for k in (3, 5, 8):
        for tau in (0.0, 0.5):
            for p in (0.05, 0.10, 0.20, 0.30, 0.50):
                res[f"k{k}_tau{tau}_p{p}"] = sim(p, tau, k, rng)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
    from lumen import provenance
    out = provenance.stamp({"what": "BQ6 rule power on synthetic data", "q_frac": 0.5, "q_ratio": 1.0, "n_i": "U[8,30]", "results": res},
                           prereg="experiments/bq6-s4-share/PREREG-BQ6.md")
    pathlib.Path(__file__).with_name("bq6_power.json").write_text(json.dumps(out, indent=1))
    for kk, v in res.items(): print(kk, v)
