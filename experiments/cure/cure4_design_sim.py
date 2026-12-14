"""CURE4 (round 174): DESIGN GATE for telling a cure fraction from a long remission after an immune-reset therapy
(CD19 / BCMA-CD19 CAR-T, T-cell engagers) in refractory LN / SLE. SIMULATION ONLY - no patient outcome is read.
Labelled Hypothetical. Committed before its first run; result written write-once to cure4_result.json.

Decision this can change: what LUMEN's reset_therapy check tells a user planning a single-arm reset study
('this design can / cannot distinguish cure from long remission', and by which criterion).

Design (fixed here, before any run):
  Study simulated: single-arm, n patients, entry uniform over a 24-month accrual window, analysed when the last
  patient has F years of drug-free follow-up (so follow-up per patient = 12F + U(0, 24) months). Relapse times are
  observed exactly (planned prospective study); right-censored at analysis. Re-remission ignored.
  Grid: n in {25, 50, 100, 200, 400}; F in {3, 5, 10, 15} years.
  Truths (from round 173):
    CURE(pi)     S(t) = pi + (1 - pi) exp(-lam t), non-cured median m = 12 mo (primary), pi in 0.3 / 0.5 / 0.7
    WEIB-match   Weibull k = 0.5 (primary), scale matched so S(24) equals CURE(pi)'s S(24)    [round-173 null]
    WEIB-LF      least-favourable Weibull: (k, s) minimising integral_0^Tmax (S_cure - S_weib)^2 dt, Tmax = 12F + 24
    LOMAX-LF     least-favourable gamma-frailty exponential (Lomax) S(t) = (1 + t/b)^(-a), same criterion.
                 (Lomax = 'everyone relapses eventually, hazard falls because frail patients relapse first'.)
  Models (exact-time likelihood, ML):
    M0  exponential;  M00 smoothed 'nobody relapses' = exponential with rate 0.5 / (train person-months)
    M1  mixture cure, exponential non-cured (pi, lam)
    M2  Weibull (k, s)
    M3  mixture cure, Weibull non-cured (pi, k, s) - nests M2 at pi = 0
  Criteria for 'cure-consistent':
    R1  the planned CURE2 rule (round 173): (a) 2 (NLL_M0 - NLL_M1) > 3.84 on all patients AND (b) fitted on the
        earlier-enrolled half, held-out NLL(M1) <= 0.90 x held-out NLL(X) for X in {M0, M00, M2} on the later half
    R2  direct shape comparison on all patients: (a) AND NLL_M2 - NLL_M1 >= 2 (AIC difference >= 4, both 2 params)
    R3  boundary likelihood-ratio test of a cure fraction ON TOP OF a decreasing-hazard Weibull:
        2 (NLL_M2 - NLL_M3) > 2.706 (chi-bar-squared 0.5 chi2_0 + 0.5 chi2_1, one-sided 5%)
  'Separates' at a design (n, F): power P(cure-consistent | CURE(pi)) >= 0.80 AND false-positive
  P(cure-consistent | WEIB-match) <= 0.10 (round-173 threshold). FP under WEIB-LF and LOMAX-LF is reported for every
  design and flags a criterion whose 'separation' holds only against the matched Weibull.
  PRIMARY: pi = 0.5, m = 12, k = 0.5. Primary output per criterion: the smallest design on the grid that separates
  (smallest n, ties broken by smallest F), and the smallest F that separates at n = 25 / 50 / 100.
  Decision mapping (pre-stated):
    - some criterion separates at a grid design -> reset_therapy ships a design lookup (simulation, Hypothetical):
      for a user's (n, F) it prints which pi (0.3/0.5/0.7) the best such criterion can tell from long remission,
      names that criterion as the only one LUMEN would accept, and adds 'only against Weibull-type long remission'
      whenever LOMAX-LF FP > 0.10 at that design;
    - no criterion separates anywhere on the grid -> reset_therapy prints 'no single-arm design up to n 400 x 15 y
      distinguishes cure from long remission; LUMEN never prints cure, only remission duration'.
    - either way the open-data verdict of round 173 stays: 'cure not identifiable from open data (n 23, current-status)'.
  Sensitivities (descriptive, pi 0.5, n in {50, 100, 400}, F in {5, 10}): non-cured median 6 / 24 mo; Weibull k 0.3 /
  0.7 (matched); current-status data (one visit per patient at U(6, Tmax) months) instead of exact times.
  NSIM = 200 per scenario (SE <= 0.035; at 0.80, SE 0.028). Seeds fixed.
"""
import json, math, pathlib, sys, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lumen.provenance import stamp, write_once  # noqa: E402

NSIM = 200
SEED = 20261174
EPS = 1e-12
NS = (25, 50, 100, 200, 400)
FS = (3, 5, 10, 15)
PIS = (0.3, 0.5, 0.7)


# ---- survival functions -------------------------------------------------------------------------------------
def S_exp(t, lam): return np.exp(-lam * t)
def S_cure(t, pi, lam): return pi + (1 - pi) * np.exp(-lam * t)
def S_weib(t, k, s): return np.exp(-(t / s) ** k)
def S_lomax(t, a, b): return (1 + t / b) ** (-a)


def inv_draw(kind, par, u):
    """Event time T with P(T > t) = S(t) via inverse transform; inf when the patient is cured."""
    if kind == "CURE":
        pi, lam = par
        t = np.full(u.shape, np.inf)
        rel = u > pi                      # S(T) = u has a solution iff u > pi; otherwise cured (T = inf)
        t[rel] = -np.log((u[rel] - pi) / (1 - pi)) / lam
        return t
    if kind == "WEIB":
        k, s = par
        return s * (-np.log(u)) ** (1 / k)
    a, b = par
    return b * (u ** (-1 / a) - 1)


# ---- likelihoods (exact times, right-censored; or current status) --------------------------------------------
def _ll(logf, logS, e):
    return -np.sum(np.where(e == 1, logf, logS))


def nll_model(model, p, t, e, cs=False):
    """Negative log-likelihood. cs=True: current status (e = relapsed by t)."""
    if model == "M0":
        lam = np.exp(p[0]); S = np.exp(-lam * t)
        if cs: return _cs(S, e)
        return _ll(np.log(lam) - lam * t, -lam * t, e)
    if model == "M1":
        pi = 1 / (1 + np.exp(-p[0])); lam = np.exp(p[1])
        Se = np.exp(-lam * t); S = pi + (1 - pi) * Se
        if cs: return _cs(S, e)
        return _ll(np.log(1 - pi + EPS) + np.log(lam) - lam * t, np.log(S + EPS), e)
    if model == "M2":
        k = np.exp(p[0]); s = np.exp(p[1]); z = (t / s) ** k
        if cs: return _cs(np.exp(-z), e)
        return _ll(np.log(k / s) + (k - 1) * np.log(t / s + EPS) - z, -z, e)
    if model == "M3":
        pi = 1 / (1 + np.exp(-p[0])); k = np.exp(p[1]); s = np.exp(p[2]); z = (t / s) ** k
        S = pi + (1 - pi) * np.exp(-z)
        if cs: return _cs(S, e)
        return _ll(np.log(1 - pi + EPS) + np.log(k / s) + (k - 1) * np.log(t / s + EPS) - z, np.log(S + EPS), e)
    raise ValueError(model)


def _cs(S, d):
    S = np.clip(S, 1e-9, 1 - 1e-9)
    return -np.sum(np.where(d == 1, np.log(1 - S), np.log(S)))


def _min(f, starts):
    best = None
    for x0 in starts:
        r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-7, "maxiter": 1500})
        if best is None or r.fun < best.fun:
            best = r
    return best.fun, best.x


def fit(model, t, e, cs=False):
    f = lambda p: nll_model(model, p, t, e, cs)
    ev = max(e.sum(), 0.5)
    lam0 = ev / max(t.sum(), 1e-6) if not cs else max(ev, 0.5) / max(t.sum(), 1e-6)
    l0 = math.log(lam0)
    if model == "M0":
        if not cs:   # closed form
            return f([l0]), np.array([l0])
        return _min(f, [[l0], [l0 + 1.5], [l0 - 1.5]])
    if model == "M1":
        return _min(f, [[-1.0, l0 + 0.5], [1.0, l0 + 1.5], [0.0, l0]])
    if model == "M2":
        return _min(f, [[math.log(0.5), -l0 + 1.0], [0.0, -l0], [math.log(0.3), -l0 + 2.5]])
    if model == "M3":
        n2, p2 = fit("M2", t, e, cs)
        n1, p1 = fit("M1", t, e, cs)
        return _min(f, [[-5.0, p2[0], p2[1]], [p1[0], 0.0, -p1[1]], [0.0, math.log(0.7), -l0]])
    raise ValueError(model)


def criteria(t, e, early, cs=False):
    """Return (R1, R2, R3) booleans. early = boolean mask of the earlier-enrolled half (R1 training set)."""
    n0, _ = fit("M0", t, e, cs)
    n1, _ = fit("M1", t, e, cs)
    n2, _ = fit("M2", t, e, cs)
    n3, _ = fit("M3", t, e, cs)
    n3 = min(n3, n2)                          # M3 nests M2
    a = 2 * (n0 - n1) > 3.84
    # R1 (b): held-out
    tt, et, th, eh = t[early], e[early], t[~early], e[~early]
    ho = {}
    for m in ("M0", "M1", "M2"):
        _, p = fit(m, tt, et, cs)
        ho[m] = nll_model(m, p, th, eh, cs)
    lam00 = 0.5 / max(tt.sum(), 1e-6)
    ho["M00"] = nll_model("M0", [math.log(lam00)], th, eh, cs)
    b = all(ho["M1"] <= 0.90 * ho[x] for x in ("M0", "M00", "M2"))
    r1 = bool(a and b)
    r2 = bool(a and (n2 - n1) >= 2.0)
    r3 = bool(2 * (n2 - n3) > 2.706)
    return r1, r2, r3


def simulate(truth, n, F, rng, cs=False):
    entry = rng.uniform(0, 24, n)                     # months from first enrolment
    tmax = 12 * F + 24
    fu = tmax - entry                                 # follow-up at analysis
    kind, par = truth
    T = inv_draw(kind, par, rng.uniform(size=n))
    early = entry <= np.median(entry)
    if cs:
        v = rng.uniform(6, tmax, n)       # one visit per patient
        v = np.minimum(v, fu)
        return v, (T <= v).astype(int), early
    t = np.minimum(T, fu)
    e = (T <= fu).astype(int)
    t = np.maximum(t, 1e-3)
    return t, e, early


def scenario(truth, n, F, cs, nsim, seed):
    rng = np.random.default_rng(seed)
    res = np.array([criteria(*simulate(truth, n, F, rng, cs), cs=cs) for _ in range(nsim)])
    return [float(x) for x in res.mean(axis=0)]


# ---- truths -------------------------------------------------------------------------------------------------
def weib_matched(pi, m, k):
    lam = math.log(2) / m
    s24 = pi + (1 - pi) * math.exp(-lam * 24)
    return k, 24 / (-math.log(s24)) ** (1 / k)


def least_favourable(kind, pi, m, tmax):
    lam = math.log(2) / m
    tg = np.linspace(0, tmax, 400)
    target = S_cure(tg, pi, lam)
    if kind == "WEIB":
        f = lambda p: np.mean((S_weib(tg, math.exp(p[0]), math.exp(p[1])) - target) ** 2)
        starts = [[math.log(k), math.log(s)] for k in (0.1, 0.3, 0.6) for s in (20, 200, 5000)]
    else:
        f = lambda p: np.mean((S_lomax(tg, math.exp(p[0]), math.exp(p[1])) - target) ** 2)
        starts = [[math.log(a), math.log(b)] for a in (0.05, 0.3, 1.0) for b in (1, 10, 100)]
    _, p = _min(f, starts)
    par = (math.exp(p[0]), math.exp(p[1]))
    gap = float(np.max(np.abs((S_weib if kind == "WEIB" else S_lomax)(tg, *par) - target)))
    return par, gap


def main():
    t0 = time.time()
    jobs, meta = [], []
    seed = SEED
    # primary + LF grid
    for pi in PIS:
        lam = math.log(2) / 12
        for F in FS:
            tmax = 12 * F + 24
            wlf, wgap = least_favourable("WEIB", pi, 12, tmax)
            llf, lgap = least_favourable("LOMAX", pi, 12, tmax)
            for n in NS:
                for name, truth in (("CURE", ("CURE", (pi, lam))), ("WEIB-match", ("WEIB", weib_matched(pi, 12, 0.5))),
                                    ("WEIB-LF", ("WEIB", wlf)), ("LOMAX-LF", ("LOMAX", llf))):
                    seed += 1
                    jobs.append((truth, n, F, False, NSIM, seed))
                    meta.append({"block": "grid", "pi": pi, "m": 12, "k": 0.5, "F_years": F, "n": n, "truth": name,
                                 "truth_par": [round(x, 5) for x in truth[1]], "data": "exact",
                                 "lf_max_abs_S_gap": round(wgap if name == "WEIB-LF" else lgap, 4)
                                 if name.endswith("LF") else None})
    # sensitivities
    pi = 0.5
    for n in (50, 100, 400):
        for F in (5, 10):
            for lab, m, k, cs in (("m6", 6, 0.5, False), ("m24", 24, 0.5, False), ("k0.3", 12, 0.3, False),
                                  ("k0.7", 12, 0.7, False), ("current-status", 12, 0.5, True)):
                lam = math.log(2) / m
                for name, truth in (("CURE", ("CURE", (pi, lam))), ("WEIB-match", ("WEIB", weib_matched(pi, m, k)))):
                    seed += 1
                    jobs.append((truth, n, F, cs, NSIM, seed))
                    meta.append({"block": "sens:" + lab, "pi": pi, "m": m, "k": k, "F_years": F, "n": n,
                                 "truth": name, "truth_par": [round(x, 5) for x in truth[1]],
                                 "data": "current-status" if cs else "exact"})
    print(len(jobs), "scenarios", flush=True)
    with Pool(2) as pool:
        vals = pool.starmap(scenario, jobs, chunksize=1)
    rows = []
    for mt, v in zip(meta, vals):
        rows.append({**mt, "P_R1": v[0], "P_R2": v[1], "P_R3": v[2]})

    def get(block, pi, F, n, truth, **kw):
        for r in rows:
            if r["block"] == block and r["pi"] == pi and r["F_years"] == F and r["n"] == n and r["truth"] == truth \
                    and all(r[a] == b for a, b in kw.items()):
                return r
    designs = {}
    for crit in ("R1", "R2", "R3"):
        designs[crit] = {}
        for p in PIS:
            ok = []
            for n in NS:
                for F in FS:
                    c, w = get("grid", p, F, n, "CURE"), get("grid", p, F, n, "WEIB-match")
                    lf_w, lf_l = get("grid", p, F, n, "WEIB-LF"), get("grid", p, F, n, "LOMAX-LF")
                    sep = c["P_" + crit] >= 0.80 and w["P_" + crit] <= 0.10
                    designs[crit].setdefault(str(p), {})[f"n{n}_F{F}"] = {
                        "power": c["P_" + crit], "fp_match": w["P_" + crit], "fp_weib_lf": lf_w["P_" + crit],
                        "fp_lomax_lf": lf_l["P_" + crit], "separates": bool(sep),
                        "lomax_caveat": bool(sep and lf_l["P_" + crit] > 0.10)}
                    if sep:
                        ok.append((n, F))
            smallest = min(ok) if ok else None
            minF = {}
            for n0 in (25, 50, 100):
                fs = [F for (n, F) in ok if n == n0]
                minF[str(n0)] = min(fs) if fs else None
            designs[crit][str(p)]["_smallest_design"] = list(smallest) if smallest else None
            designs[crit][str(p)]["_min_F_years_at_n"] = minF
    prim = {c: designs[c]["0.5"]["_smallest_design"] for c in designs}
    any_sep = any(designs[c][str(p)]["_smallest_design"] for c in designs for p in PIS)
    decision = ("SHIP design lookup in reset_therapy (simulation, Hypothetical)" if any_sep else
                "NO DESIGN SEPARATES: reset_therapy prints 'no single-arm design up to n 400 x 15 y distinguishes "
                "cure from long remission; LUMEN never prints cure'")
    out = {"item": "CURE4", "round": 174, "nsim": NSIM, "seed": SEED, "label": "Hypothetical (simulation)",
           "design": __doc__.split("Design (fixed here, before any run):")[1].strip(),
           "primary_smallest_design_pi0.5": prim, "decision": decision, "designs": designs, "rows": rows}
    print(json.dumps({"primary_smallest_design_pi0.5": prim, "decision": decision}, indent=1))
    print("runtime_s", round(time.time() - t0, 1))
    write_once(HERE / "cure4_result.json", stamp(out))


if __name__ == "__main__":
    main()
