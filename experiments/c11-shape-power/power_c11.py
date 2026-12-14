"""C11 (round 228): power to tell threshold from linear kidney damage on graded proteinuria vs eGFR-slope cohort data.

Procedural capability item (rule 9b): no data, no evidence label. Every number below is a DECLARED assumption, not fitted.
Model: patients fall in 4 categories of 12-month proteinuria (midpoints 0.25, 0.75, 2.0, 4.0 g/day; shares 0.45/0.20/0.20/0.15).
Each patient's long-term eGFR slope (ml/min/1.73m2 per year) = true category slope + N(0, SD 4).
  linear truth:    slope = -b * A,                 b set so the top-vs-bottom category gap equals `effect`
  threshold truth: slope = -b * max(A - 0.75, 0),  same gap
Test (alpha 0.05, two-sided): OLS slope ~ 1 + A + max(A - 0.75, 0); reject "linear" if the hinge coefficient's t-test is significant.
Power = P(reject) under threshold truth; size = P(reject) under linear truth.
Run: python experiments/c11-shape-power/power_c11.py   (writes power_c11_result.json once)
"""
from __future__ import annotations
import pathlib
import numpy as np
from scipy import stats

MID = np.array([0.25, 0.75, 2.0, 4.0])
SHARE = np.array([0.45, 0.20, 0.20, 0.15])
AC, SD, ALPHA = 0.75, 4.0, 0.05
OUT = pathlib.Path(__file__).with_name("power_c11_result.json")


def _g(truth):
    return MID if truth == "linear" else np.maximum(MID - AC, 0.0)


def true_slopes(truth: str, effect: float) -> np.ndarray:
    g = _g(truth)
    b = effect / (g[-1] - g[0]) if g[-1] != g[0] else 0.0
    return -b * g + 0.0


def power(n: int, truth: str, effect: float, sims: int = 2000, seed: int = 0) -> float:
    rng = np.random.default_rng(seed)
    mu = true_slopes(truth, effect)
    hits = 0
    for _ in range(sims):
        k = rng.multinomial(n, SHARE)
        A = np.repeat(MID, k)
        y = np.repeat(mu, k) + rng.normal(0.0, SD, n)
        X = np.column_stack([np.ones(n), A, np.maximum(A - AC, 0.0)])
        beta, res, rank, _ = np.linalg.lstsq(X, y, rcond=None)
        if rank < 3:
            continue
        resid = y - X @ beta
        s2 = resid @ resid / (n - 3)
        se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[2, 2])
        p = 2 * stats.t.sf(abs(beta[2] / se), n - 3)
        hits += p < ALPHA
    return hits / sims


def main():
    from lumen import provenance
    ns = (100, 200, 300, 500, 1000, 2000, 4000)
    effects = (2.0, 4.0, 6.0)
    grid = {str(e): {str(n): power(n, "threshold", e, 2000, seed=int(n + 10 * e)) for n in ns} for e in effects}
    size = {str(n): power(n, "linear", 4.0, 2000, seed=n + 7) for n in ns}
    n80 = {e: next((int(n) for n, p in v.items() if p >= 0.80), None) for e, v in grid.items()}
    rep = {"what": "C11: power to tell threshold from linear damage (graded proteinuria vs eGFR slope), simulation only",
           "assumptions": {"categories_g_per_day": MID.tolist(), "shares": SHARE.tolist(), "threshold": AC,
                           "slope_sd_ml_min_yr": SD, "alpha": ALPHA, "effect": "top-vs-bottom category slope gap, ml/min/yr"},
           "power_threshold_truth": grid, "size_linear_truth": size, "n_for_80pct_power": n80,
           "label": "Procedural (declared assumptions, no data)"}
    provenance.write_once(OUT, provenance.stamp(rep))
    print(grid, size, n80)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
