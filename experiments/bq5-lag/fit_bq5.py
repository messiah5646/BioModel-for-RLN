"""BQ5 part B fit (PREREG-BQ5 43ca5a8), committed before any arm is extracted. Input arms.tsv: trial, arm, n, week, crr (fraction).
Model per arm a: R_a(t) = Rinf_a * (1 - exp(-(t - 12)/tau)), t > 12 weeks; pooled tau. Baseline: R_a(t) = const_a.
Binomial log-likelihood with k = round(crr*n). tau grid 1-400 weeks (profile); Rinf_a optimised per tau (bounded 0-1).
"""
import csv, math, pathlib, json
from collections import defaultdict
from scipy.optimize import minimize_scalar
P = pathlib.Path(__file__).with_name("arms.tsv")
T0 = 12.0


def ll_binom(k, n, p):
    p = min(max(p, 1e-9), 1 - 1e-9)
    return k * math.log(p) + (n - k) * math.log(1 - p)


def main():
    arms = defaultdict(list)
    for r in csv.DictReader(P.open(), delimiter="\t"):
        n = int(r["n"]); arms[(r["trial"], r["arm"])].append((float(r["week"]), round(float(r["crr"]) * n), n))
    arms = {a: v for a, v in arms.items() if len(v) >= 2}
    def ll_arm_curve(pts, tau):
        f = lambda R: -sum(ll_binom(k, n, R * (1 - math.exp(-(t - T0) / tau))) for t, k, n in pts)
        res = minimize_scalar(f, bounds=(1e-6, 1.0), method="bounded")
        return -res.fun
    def ll_tau(tau):
        return sum(ll_arm_curve(p, tau) for p in arms.values())
    grid = [1 + i for i in range(400)]
    prof = [(tau, ll_tau(tau)) for tau in grid]
    tbest, lbest = max(prof, key=lambda x: x[1])
    ci = [t for t, l in prof if lbest - l <= 1.92]
    ll_const = sum(max(ll_binom(k, n, sum(kk for _, kk, _ in p) / sum(nn for _, _, nn in p)) for _ in [0]) if False else
                   sum(ll_binom(k, n, sum(kk for _, kk, _ in p) / sum(nn for _, _, nn in p)) for _, k, n in p)
                   for p in arms.values() for _ in [0] for (_, k, n) in [p[0]]) if False else \
        sum(sum(ll_binom(k, n, sum(kk for _, kk, _ in p) / sum(nn for _, _, nn in p)) for _, k, n in p) for p in arms.values())
    npts = sum(len(p) for p in arms.values()); nobs = sum(n for p in arms.values() for _, _, n in p)
    bic_curve = -2 * lbest + (len(arms) + 1) * math.log(nobs)
    bic_const = -2 * ll_const + len(arms) * math.log(nobs)
    out = {"n_arms": len(arms), "n_points": npts, "tau_weeks": tbest, "tau_ci_weeks": [min(ci), max(ci)],
           "tau_days": tbest * 7, "tau_ci_days": [min(ci) * 7, max(ci) * 7], "bic_curve": bic_curve, "bic_const": bic_const,
           "curve_favoured": bic_curve < bic_const, "ci_at_grid_edge": max(ci) >= grid[-1]}
    pathlib.Path(__file__).with_name("bq5_fit.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
