"""C9 (rule 9b, round 211): power / count pre-check for the one refractoriness test open data could run. SIMULATION ONLY.

No patient-level or new outcome data are read. Inputs are numbers already committed in round 88
(experiments/rln-evidence/RESULT-r88.md): refractory-LN anti-CD20 cohorts k 5 / 94 patients, pooled CR 0.23;
between-cohort heterogeneity tau^2 0.58 on the logit scale (switch cohorts); one plasma-cell cohort (bortezomib, n 12).
Committed BEFORE its first run; result written once to experiments/c9-refractory/power_c9_result.json.

Question. Structure S1 ("refractoriness = a CD19-negative long-lived plasma-cell reservoir", already expressible in the
six-state core as a high Pl share) predicts that in refractory LN a plasma-cell-directed class reaches a higher
complete-response (CR) rate than anti-CD20. The null S5 ("refractory = the severe tail; no separate state") predicts no
class difference beyond heterogeneity. Can open single-arm cohort data tell them apart, and with how many
plasma-cell-directed cohorts?

Model per simulated meta-analysis:
  anti-CD20 cohorts: k_A = 5, n = 19 each (94 / 5), true class logit mu_A = logit(0.23)
  plasma-cell cohorts: k_P in {1, 2, 3, 5, 8, 12, 20}, n = 12 each (the one existing cohort)
  mu_P = mu_A + log(R), R (true CR odds ratio, plasma-cell vs anti-CD20) in {1, 2, 3, 5}
  cohort true logit = mu_class + N(0, tau^2), tau^2 in {0.58 (primary), 0.30}
  events ~ Binomial(n, expit(logit)); logit and variance with 0.5 continuity correction
Analysis (as round 88 pooled: random effects on logit CR):
  DerSimonian-Laird tau^2 from a common-tau meta-regression with a class indicator; Wald z test of the indicator,
  two-sided alpha 0.05 ("power_wald"); and the Hartung-Knapp-Sidik-Jonkman t test with k - 2 df ("power_hksj",
  primary, because k is small). Power = P(reject AND estimate > 0). R = 1 gives the type-I rate.
Monte Carlo: 4000 simulations per cell, seed 20261207.
Pre-stated reading: the test is runnable only if power_hksj >= 0.80 at R = 3 for a k_P that open data plausibly hold
(Count from a PubMed title search, stated in the round doc). Otherwise C9 is parked with this pre-check (POW1 lesson).
"""
from __future__ import annotations
import json, math, pathlib, sys
import numpy as np
from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lumen import provenance

OUT = pathlib.Path(__file__).with_name("power_c9_result.json")
SEED, NSIM = 20261207, 4000
K_A, N_A, P_A = 5, 19, 0.23
N_P = 12
KP = (1, 2, 3, 5, 8, 12, 20)
RS = (1.0, 2.0, 3.0, 5.0)
TAUS = (0.58, 0.30)


def logit(p):
    return math.log(p / (1 - p))


def meta_reg(y, v, x):
    """Random-effects meta-regression y ~ 1 + x, DL tau^2; returns (beta1, se_wald, se_hksj, df)."""
    k = len(y)
    X = np.column_stack([np.ones(k), x])
    w = 1 / v
    W = np.diag(w)
    XtWX = X.T @ W @ X
    b = np.linalg.solve(XtWX, X.T @ W @ y)
    res = y - X @ b
    Q = float(np.sum(w * res ** 2))
    P = W - W @ X @ np.linalg.solve(XtWX, X.T @ W)
    tr = float(np.trace(P))
    tau2 = max(0.0, (Q - (k - 2)) / tr) if tr > 0 else 0.0
    ws = 1 / (v + tau2)
    Ws = np.diag(ws)
    A = X.T @ Ws @ X
    bs = np.linalg.solve(A, X.T @ Ws @ y)
    cov = np.linalg.inv(A)
    se_w = math.sqrt(cov[1, 1])
    r = y - X @ bs
    q_hk = float(np.sum(ws * r ** 2)) / (k - 2)
    se_h = math.sqrt(max(q_hk, 1e-12) * cov[1, 1])
    return float(bs[1]), se_w, se_h, k - 2


def one_cell(rng, kp, R, tau2):
    muA = logit(P_A)
    muP = muA + math.log(R)
    rw = rh = 0
    for _ in range(NSIM):
        th = np.concatenate([muA + rng.normal(0, math.sqrt(tau2), K_A), muP + rng.normal(0, math.sqrt(tau2), kp)])
        n = np.array([N_A] * K_A + [N_P] * kp)
        e = rng.binomial(n, 1 / (1 + np.exp(-th)))
        y = np.log((e + 0.5) / (n - e + 0.5))
        v = 1 / (e + 0.5) + 1 / (n - e + 0.5)
        x = np.array([0] * K_A + [1] * kp, float)
        b, sw, sh, df = meta_reg(y, v, x)
        rw += (abs(b / sw) > 1.959964) and b > 0
        rh += (abs(b / sh) > stats.t.ppf(0.975, df)) and b > 0
    return rw / NSIM, rh / NSIM


def main():
    rng = np.random.default_rng(SEED)
    cells = []
    for tau2 in TAUS:
        for kp in KP:
            for R in RS:
                pw, ph = one_cell(rng, kp, R, tau2)
                cells.append({"tau2": tau2, "k_P": kp, "R": R, "power_wald": pw, "power_hksj": ph})
                print(f"tau2 {tau2} k_P {kp:2d} R {R}: wald {pw:.3f} hksj {ph:.3f}", flush=True)
    min_kp = {}
    for tau2 in TAUS:
        for R in (2.0, 3.0, 5.0):
            ok = [c["k_P"] for c in cells if c["tau2"] == tau2 and c["R"] == R and c["power_hksj"] >= 0.80]
            min_kp[f"tau2={tau2},R={R}"] = min(ok) if ok else None
    rep = {"what": "C9 power pre-check: plasma-cell-directed vs anti-CD20 CR in refractory LN cohorts (simulation only)",
           "inputs": {"k_A": K_A, "n_A": N_A, "p_A": P_A, "n_P": N_P, "source": "experiments/rln-evidence/RESULT-r88.md"},
           "nsim": NSIM, "seed": SEED, "cells": cells, "min_k_P_for_power_0.80_hksj": min_kp,
           "label": "Procedural (simulation); no outcome data read"}
    provenance.write_once(OUT, provenance.stamp(rep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
