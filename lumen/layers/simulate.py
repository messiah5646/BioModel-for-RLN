"""Trial simulator `lumen simulate` (F1, round 178): fast-forward a planned two-arm trial on the binary endpoint.

What it does, per simulated trial:
  1. true relative effect theta ~ N(M1, sd^2), the shipped drug_effect pooled predictive (Supported, n 50 trials);
  2. true control rate p0 drawn from the EMPIRICAL historical per-trial control rates of the chosen table
     (control rate is not modelled: O2, round 154, FAIL, n 50 trials);
  3. drug rate p1 = expit(logit(p0) + theta); responders ~ Binomial(n, p1) and Binomial(n, p0);
  4. observed log OR with a 0.5 correction, its se, and significance z > 1.96 (one-sided, favourable direction),
     the same event E2 that PREREG-CAL1(b) and AMENDMENT-W3-assurance score.
It prints the observed-OR distribution, assurance (share of simulated trials significant), power at fixed effects
(conditional on a user-supplied effect), and the historical success rate H2 (the strongest trivial baseline).

Assurance status: NOT validated. Retrospective CAL1(b) calibration-in-the-large -0.005, CI -0.105 to 0.085, does
not meet the +-0.10 CI rule (INCONCLUSIVE, n 50 trials, 12b-timed). The only decision is prospective
(AMENDMENT-W3-assurance.md, look at n 50 / 100 scored trials). Synthetic checks only: tests/test_simulate.py.
Research and simulation only. Not clinical or drug-development guidance.
"""
from __future__ import annotations
import math
import numpy as np
from . import drug_effect
from .. import registry

SCORED_K = 0          # prospectively scored W3+W1 trials (0 of 38 frozen have reported as of 2026-11-28, round 175/177)
LOOK_N = 50
ASSURANCE_LABEL = ("not validated: retrospective calibration-in-the-large -0.005 (CI +-0.10 not met, n 50, CAL1(b), "
                   "12b-timed, INCONCLUSIVE); prospective check pending (%d of %d scored, AMENDMENT-W3-assurance)")


def se2_ant(n_a: float, p0: float, m: float) -> float:
    """Anticipated variance of the log OR; identical to experiments/lumen-v3/freeze_rec1.se_ant2 (tested)."""
    p1 = 1 / (1 + math.exp(-(math.log(p0 / (1 - p0)) + m)))
    return 1 / (n_a * p1) + 1 / (n_a * (1 - p1)) + 1 / (n_a * p0) + 1 / (n_a * (1 - p0))


def _trials(theta, p0, n, rng):
    p1 = 1 / (1 + np.exp(-(np.log(p0 / (1 - p0)) + theta)))
    rd = rng.binomial(n, p1); rc = rng.binomial(n, p0)
    a, b, c, d = rd + .5, n - rd + .5, rc + .5, n - rc + .5
    lor = np.log(a * d / (b * c)); se = np.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return lor, lor / se > 1.96


def power(effect: float, n_per_arm: int, p0: float, n_sims: int = 20000, seed: int = 20261128) -> float:
    """P(significant) at a FIXED true log OR and control rate."""
    rng = np.random.default_rng(seed)
    _, sig = _trials(np.full(n_sims, float(effect)), np.full(n_sims, float(p0)), n_per_arm, rng)
    return float(sig.mean())


def simulate_arms(m: float, sd: float, n_per_arm: int, p0_pool, n_sims: int = 20000, seed: int = 20261128) -> dict:
    """Assurance and observed-OR distribution with theta ~ N(m, sd^2) and p0 resampled from p0_pool."""
    rng = np.random.default_rng(seed)
    theta = rng.normal(m, sd, n_sims) if sd > 0 else np.full(n_sims, float(m))
    p0 = rng.choice(np.asarray(p0_pool, float), n_sims)
    lor, sig = _trials(theta, p0, n_per_arm, rng)
    q = np.quantile(np.exp(lor), [0.025, 0.25, 0.5, 0.75, 0.975])
    return {"assurance": round(float(sig.mean()), 4),
            "observed_OR_quantiles": dict(zip(("2.5%", "25%", "50%", "75%", "97.5%"), [round(float(x), 2) for x in q])),
            "share_observed_OR_gt_1": round(float((lor > 0).mean()), 4)}


def _late_arms(R):
    return R[R.week <= 104].sort_values("week").groupby(["trial", "arm"]).tail(1)   # the arms the core pools (CAL1)


def run(molecule: str, target: str, n_per_arm: int, table_name: str = "ln", effects=None,
        n_sims: int = 20000, seed: int = 20261128) -> dict:
    pr = drug_effect.prior(molecule, target, table_name)
    m, sd = pr["prior_logOR"], pr["prior_sd"]
    P = _late_arms(drug_effect.table(table_name))
    p0_pool = (P.r_ctrl / P.n_ctrl).groupby(P.trial).mean().clip(0.01, 0.99).values
    p0_med = float(np.median(p0_pool))
    s = simulate_arms(m, sd, n_per_arm, p0_pool, n_sims, seed)
    se_a = math.sqrt(se2_ant(n_per_arm, p0_med, m))
    from scipy.stats import norm
    analytic = float(norm.cdf((m - 1.96 * se_a) / math.sqrt(sd ** 2 + se_a ** 2)))
    effects = list(effects) if effects else [0.0, 0.25, 0.5, 0.75, 1.0]
    cp = [{"true_logOR": e, "true_OR": round(math.exp(e), 2),
           "power": round(power(e, n_per_arm, p0_med, n_sims, seed + i + 1), 4)} for i, e in enumerate(effects)]
    return {
        "design": {"molecule": molecule, "target": target, "table": table_name, "n_per_arm": n_per_arm,
                   "n_sims": n_sims, "seed": seed, "test": "one-sided z > 1.96 on log OR (0.5 correction)"},
        "effect_predictive": {"logOR_mean": m, "logOR_sd": sd, "source": "drug_effect pooled prior (M1)"},
        "control_rate": {"draw": "empirical per-trial historical control rates (not modelled; O2 FAIL, round 154)",
                         "n_trials": int(len(p0_pool)), "median": round(p0_med, 3)},
        "assurance": {"value": s["assurance"], "label": ASSURANCE_LABEL % (SCORED_K, LOOK_N),
                      "frozen_formula_at_median_p0": round(analytic, 4),
                      "note": "the frozen W3/W1 assurance uses the analytic formula at the table-median control rate; "
                              "the simulated value integrates over historical control rates"},
        "observed_OR": {"quantiles": s["observed_OR_quantiles"], "share_gt_1": s["share_observed_OR_gt_1"]},
        "conditional_power": cp,
        "historical_success_rate_H2": {"value": round(float((P.lor / P.se > 1.96).mean()), 3), "n_arms": int(len(P)),
                                       "n_trials": int(P.trial.nunique()),
                                       "label": "share of past arms significant (strongest trivial baseline, AMENDMENT-W3-assurance)"},
        "layer": {"name": "simulate", "status": registry.status_of("simulate"),
                  "evidence": "synthetic checks only (tests/test_simulate.py); assurance not validated, CAL1(b) INCONCLUSIVE n 50 trials"},
        "disclaimer": "Research and simulation only. Not clinical or drug-development guidance."}
