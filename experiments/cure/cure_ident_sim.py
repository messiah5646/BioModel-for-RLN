"""RT-20261128-1 (round 173): CURE identifiability pre-check. SIMULATION ONLY - no CURE1 outcome, follow-up or
remission value is read; only the catalogue's structure (n 11 earlier Erlangen + 12 or 9 held-out cCAR patients,
one current-status observation per patient, follow-up up to ~2.5 y / ~46 mo) is used.

Committed before its first run (reviewer route). Result written write-once to cure_ident_result.json.

Design (fixed here, before any run):
  Data per patient: last-visit time t_i and d_i = 1 if relapsed (lost remission) by t_i, else 0 (current status).
  Follow-up (months) ~ Uniform(6, 30) for the 11 earlier patients, Uniform(6, 46) for the held-out patients
  (catalogue ranges; sensitivity: everyone followed to the maximum, 30 / 46 mo = optimistic).
  Ascertainment is perfect and re-remission is ignored -> the result is an UPPER BOUND on what open data allow.
  Truths:
    CURE(pi):    S(t) = pi + (1 - pi) exp(-lam t), non-cured median m in {6, 12, 24} mo (primary m = 12), pi in 0.3/0.5/0.7
    WEIB(pi):    S(t) = exp(-(t/s)^k), k in {0.3, 0.5, 0.7} (primary k = 0.5), s matched so S(24) equals CURE(pi, m)'s S(24)
  Models (current-status likelihood, ML):
    M0  exponential (constant hazard)
    M00 'nobody relapses' carry-forward, smoothed: P(relapse by t) = 0.5 / (n_train + 1) for every t
    M1  mixture cure (pi, lam)
    M2  Weibull (k, s)
  Planned CURE2 rule, operationalised ('cure-consistent' = BOTH):
    (a) pi lower 95% profile bound > 0  <=>  2 (LL_M1 - LL_M0) > 3.84, fitted on all patients
    (b) fitted on the 11 earlier patients, held-out NLL(M1) <= 0.90 * held-out NLL(X) for each X in {M0, M00, M2}
  Decision (from the queue line): if power (P cure-consistent | CURE) < 0.5 for pi <= 0.5 OR false-positive
  (P cure-consistent | WEIB) > 0.10, under the PRIMARY scenario (m 12, k 0.5, uniform follow-up, held-out 12)
  -> REF1/CURE2/CURE3 parked, reset_therapy prints 'cure not identifiable from open data (n 23, current-status)'.
  Otherwise REF1 -> CURE2 -> CURE3 as queued. Sensitivity grid is reported, not used for the decision.
"""
import json, math, pathlib, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lumen.provenance import stamp, write_once  # noqa: E402

NSIM = 500   # SE <= 0.022 per probability
SEED = 20261128
EPS = 1e-9


def S_cure(t, pi, lam):
    return pi + (1 - pi) * np.exp(-lam * t)


def S_weib(t, k, s):
    return np.exp(-(t / s) ** k)


def nll(S, d):
    S = np.clip(S, EPS, 1 - EPS)
    return -np.sum(np.where(d == 1, np.log(1 - S), np.log(S)))


def fit(model, t, d):
    """Return (nll_min, params)."""
    if model == "M0":
        f = lambda p: nll(np.exp(-np.exp(p[0]) * t), d)
        starts = [[math.log(x)] for x in (0.005, 0.03, 0.2)]
    elif model == "M1":
        f = lambda p: nll(S_cure(t, 1 / (1 + np.exp(-p[0])), np.exp(p[1])), d)
        starts = [[a, math.log(b)] for a in (-2, 0, 2) for b in (0.01, 0.06, 0.3)]
    elif model == "M2":
        f = lambda p: nll(S_weib(t, np.exp(p[0]), np.exp(p[1])), d)
        starts = [[math.log(k), math.log(s)] for k in (0.3, 0.7, 1.5) for s in (10, 40, 200)]
    best = None
    for x0 in starts:
        r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 2000})
        if best is None or r.fun < best.fun:
            best = r
    return best.fun, best.x


def predS(model, p, t):
    if model == "M0":
        return np.exp(-np.exp(p[0]) * t)
    if model == "M1":
        return S_cure(t, 1 / (1 + np.exp(-p[0])), np.exp(p[1]))
    return S_weib(t, np.exp(p[0]), np.exp(p[1]))


def cure_consistent(t_tr, d_tr, t_ho, d_ho):
    t_all, d_all = np.r_[t_tr, t_ho], np.r_[d_tr, d_ho]
    # (a) profile bound on pi > 0 (M0 is M1 with pi = 0)
    a = 2 * (fit("M0", t_all, d_all)[0] - fit("M1", t_all, d_all)[0]) > 3.84
    # (b) held-out NLL, fitted on the earlier patients
    ho = {}
    for m in ("M0", "M1", "M2"):
        _, p = fit(m, t_tr, d_tr)
        ho[m] = nll(predS(m, p, t_ho), d_ho)
    q = 0.5 / (len(t_tr) + 1)
    ho["M00"] = nll(np.full(len(t_ho), 1 - q), d_ho)
    b = all(ho["M1"] <= 0.90 * ho[x] for x in ("M0", "M00", "M2"))
    return bool(a and b), bool(a), bool(b)


def simulate(truth, rng, n_tr, n_ho, fu):
    t_tr = np.full(n_tr, 30.0) if fu == "max" else rng.uniform(6, 30, n_tr)
    t_ho = np.full(n_ho, 46.0) if fu == "max" else rng.uniform(6, 46, n_ho)
    t = np.r_[t_tr, t_ho]
    kind, a, b = truth
    S = S_cure(t, a, b) if kind == "CURE" else S_weib(t, a, b)
    d = (rng.uniform(size=len(t)) > S).astype(int)
    return t_tr, d[:n_tr], t_ho, d[n_tr:]


def scenario(truth, n_ho=12, fu="uniform", nsim=NSIM, seed=SEED):
    rng = np.random.default_rng(seed)
    res = np.array([cure_consistent(*simulate(truth, rng, 11, n_ho, fu)) for _ in range(nsim)])
    return {"p_cure_consistent": float(res[:, 0].mean()), "p_a_pi_bound": float(res[:, 1].mean()),
            "p_b_heldout": float(res[:, 2].mean())}


def weib_matched(pi, m, k):
    lam = math.log(2) / m
    s24 = pi + (1 - pi) * math.exp(-lam * 24)
    s = 24 / (-math.log(s24)) ** (1 / k)
    return s, s24


def main():
    out = {"item": "RT-20261128-1", "round": 173, "nsim": NSIM, "seed": SEED,
           "design": __doc__.split("Design (fixed here, before any run):")[1].strip(), "scenarios": []}
    grid = []
    for pi in (0.3, 0.5, 0.7):
        for m in (6, 12, 24):
            for k in (0.3, 0.5, 0.7):
                for n_ho in (12, 9):
                    for fu in ("uniform", "max"):
                        primary = (m == 12 and k == 0.5 and n_ho == 12 and fu == "uniform")
                        if not primary and not (n_ho == 12 and fu == "uniform") and not (m == 12 and k == 0.5):
                            continue  # keep the grid one-factor-at-a-time around the primary
                        grid.append((pi, m, k, n_ho, fu, primary))
    jobs = {}
    for pi, m, k, n_ho, fu, primary in grid:
        jobs[("C", pi, m, n_ho, fu)] = (("CURE", pi, math.log(2) / m), n_ho, fu, NSIM, SEED)
        jobs[("W", pi, m, k, n_ho, fu)] = (("WEIB", k, weib_matched(pi, m, k)[0]), n_ho, fu, NSIM, SEED + 1)
    keys = list(jobs)
    with Pool(2) as pool:
        vals = pool.starmap(scenario, [jobs[x] for x in keys])
    cache = dict(zip(keys, vals))
    for pi, m, k, n_ho, fu, primary in grid:
        key_c = ("C", pi, m, n_ho, fu)
        s, s24 = weib_matched(pi, m, k)
        w = cache[("W", pi, m, k, n_ho, fu)]
        row = {"pi": pi, "noncured_median_mo": m, "weibull_k": k, "weibull_scale_mo": round(s, 2),
               "S24_matched": round(s24, 4), "n_heldout": n_ho, "followup": fu, "primary": primary,
               "power_CURE": cache[key_c], "falsepos_WEIB": w}
        out["scenarios"].append(row)
        print(pi, m, k, n_ho, fu, "P" if primary else " ", round(cache[key_c]["p_cure_consistent"], 3),
              round(w["p_cure_consistent"], 3), flush=True)
    prim = [r for r in out["scenarios"] if r["primary"]]
    pw = {r["pi"]: r["power_CURE"]["p_cure_consistent"] for r in prim}
    fp = max(r["falsepos_WEIB"]["p_cure_consistent"] for r in prim)
    park = (min(pw[0.3], pw[0.5]) < 0.5) or (fp > 0.10)
    out["primary_summary"] = {"power_by_pi": pw, "max_falsepos": fp,
                              "decision": "PARK REF1/CURE2/CURE3: cure not identifiable from open current-status data"
                              if park else "PROCEED REF1 -> CURE2 -> CURE3"}
    print(json.dumps(out["primary_summary"], indent=1))
    write_once(HERE / "cure_ident_result.json", stamp(out))


if __name__ == "__main__":
    main()
