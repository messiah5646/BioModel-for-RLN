"""BQ7 analysis per PREREG-BQ7 (committed before any harvest, round 261).
Part A: random-effects meta-regression of logit(CR) on mean baseline CI (DL tau2 from residuals).
Part B: per-patient logistic regression CR ~ CI (+ cohort fixed effects), profile-likelihood CI."""
import csv, json, sys, pathlib
import numpy as np
from scipy import optimize, stats

def meta_reg(rows):
    x = np.array([r["ci"] for r in rows], float); e = np.array([r["cr"] for r in rows], float); n = np.array([r["n"] for r in rows], float)
    ea, na = e + 0.5, n + 1.0
    y = np.log(ea/(na-ea)); v = 1/ea + 1/(na-ea)
    X = np.c_[np.ones_like(x), x]
    def wls(w):
        W = np.diag(w); cov = np.linalg.inv(X.T@W@X); b = cov@X.T@W@y; return b, cov
    b0, _ = wls(1/v); res = y - X@b0; Q = float(((res**2)/v).sum()); k = len(y)
    W = np.diag(1/v); P = W - W@X@np.linalg.inv(X.T@W@X)@X.T@W
    tau2 = max(0.0, (Q-(k-2))/np.trace(P))
    b, cov = wls(1/(v+tau2)); se = float(np.sqrt(cov[1,1]))
    # intercept-only baseline
    w0 = 1/(v+tau2); m0 = (w0*y).sum()/w0.sum()
    return dict(k=k, n=int(n.sum()), slope=float(b[1]), lo=float(b[1]-1.96*se), hi=float(b[1]+1.96*se), tau2=float(tau2),
                Q=Q, OR_per_CI=float(np.exp(b[1])), pooled_cr_intercept_only=float(1/(1+np.exp(-m0))))

def logit_pp(rows):
    cohorts = sorted({r["cohort"] for r in rows}); ci = np.array([r["ci"] for r in rows], float); yv = np.array([r["cr"] for r in rows], float)
    C = np.array([[1.0 if r["cohort"] == c else 0.0 for c in cohorts] for r in rows])
    def nll(theta, b_fixed=None):
        b = theta[0] if b_fixed is None else b_fixed; a = theta[1:] if b_fixed is None else theta
        eta = C@a + b*ci; return float(np.sum(np.logaddexp(0, eta) - yv*eta))
    k = len(cohorts); fit = optimize.minimize(nll, np.zeros(k+1), method="BFGS"); bhat = fit.x[0]
    prof = lambda b: optimize.minimize(lambda a: nll(a, b), np.zeros(k), method="BFGS").fun - fit.fun - stats.chi2.ppf(0.95,1)/2
    def root(lo, hi):
        try: return float(optimize.brentq(prof, lo, hi))
        except ValueError: return None
    lo = root(bhat-10, bhat); hi = root(bhat, bhat+10)
    hiCI = ci >= 4
    return dict(n=len(rows), cohorts=k, slope=float(bhat), lo=lo, hi=hi, OR_per_CI=float(np.exp(bhat)),
                cr_ci_ge4=f"{int(yv[hiCI].sum())}/{int(hiCI.sum())}", cr_ci_lt4=f"{int(yv[~hiCI].sum())}/{int((~hiCI).sum())}")

def verdict(A, B):
    pa = A is not None and A["k"] >= 8; pb = B is not None and B["n"] >= 30
    if not pa and not pb: return "UNDERPOWERED"
    S2 = -0.29
    parts = [p for p, ok in ((A, pa), (B, pb)) if ok]
    if any(p["hi"] is not None and p["hi"] < 0 for p in parts) and not any(p["lo"] is not None and p["lo"] > 0 for p in parts):
        return "DAMAGE MATTERS"
    if all(p["lo"] is not None and p["lo"] > S2 and p["hi"] is not None and p["hi"] >= 0 and p["lo"] <= 0 for p in parts):
        return "DAMAGE DOES NOT EXPLAIN RESCUE FAILURE"
    return "UNRESOLVED"

if __name__ == "__main__":
    d = pathlib.Path(__file__).parent
    A = B = None
    if (d/"cohorts.tsv").exists():
        rows = [dict(r, ci=float(r["ci"]), cr=int(r["cr"]), n=int(r["n"])) for r in csv.DictReader(open(d/"cohorts.tsv"), delimiter="\t")]
        if len(rows) >= 3: A = meta_reg(rows)
    if (d/"patients.tsv").exists():
        rows = [dict(r, ci=float(r["ci"]), cr=int(r["cr"])) for r in csv.DictReader(open(d/"patients.tsv"), delimiter="\t")]
        if len(rows) >= 5: B = logit_pp(rows)
    sys.path.insert(0, str(d.parents[1])); from lumen import provenance
    out = provenance.stamp({"partA": A, "partB": B, "verdict": verdict(A, B)}, prereg="experiments/bq7-damage-rescue/PREREG-BQ7.md")
    (d/"bq7_result.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
