"""C2 (rule 9b kind e, round 201): G1 detectability check (positive control). SIMULATION ONLY.

No outcome of any G1 trial is read: none has posted results. Inputs are the frozen forecasts only:
  - experiments/g1-reasoning/frozen_G1_2026-12-04.json  (p_positive per active arm, L and LP; 36 trials, 60 arms each)
  - P1 and B per trial from the source freezes (REC1 for 21 trials, W3 batch 1 REC1_style for 15 of 17 trials)
Committed BEFORE its first run; result written once to experiments/g1-reasoning/power_g1_result.json.

Question: at the G1 looks (n 20 first decision look, n 36 all frozen, n 50 final look), how often does each PREREG-G1
s8 rule fire when the forecaster's true Brier advantage is known?

Truth families (per active arm, true P(observed log OR > 0) = q):
  F-B  (primary):  logit q = logit B + lam * (logit p_X - logit B)   lam = 0 -> B is the truth; lam = 1 -> X is the truth
  F-P1 (sensitivity): same with P1 in place of B (the shipped pooled predictive is the anchor)
  lam > 1 = X points the right way but is under-confident. lam < 0 = X points the wrong way.
  For each forecaster X in {L, LP} and family, lam is solved (bisection on [-3, 6]) so that the EXPECTED ratio
  E[Brier_X] / E[Brier_B] over all 36 trials (trial = unit, within-trial mean over arms;
  E[(p - e)^2] = (p - q)^2 + q (1 - q)) equals each target R in {0.70, 0.80, 0.90, 1.00, 1.10}. Targets outside the
  reachable range are reported as unreachable. Also reported: lam = 1 ('X is exactly right') and its ratio.

Looks:
  n 20: 20 of the 36 trials drawn without replacement each simulation (which trials report first is unknown)
  n 36: all 36 trials
  n 50: all 36 + 14 drawn with replacement from the 36 (assumes later G1 batches resemble batch 1)
Per simulation: e ~ Bernoulli(q) per arm independently; trial Brier for X, P1, B, C05 = 0.5.
Rules exactly as PREREG-G1 s8:
  best = lower realised Brier of P1 and B at the look
  ADD  = Brier_X <= 0.90 * Brier_best AND upper bound of the paired trial-level percentile bootstrap 95% CI of
         mean(Brier_X - Brier_best) < 0
  FAIL = Brier_X >= 1.10 * min(Brier_B, Brier_C05)
Monte Carlo: 4000 simulations per cell, 2000 bootstrap resamples (PREREG uses 10 000 for the real look; 2000 is a
Monte Carlo approximation for the simulation only; same resample index matrix reused across simulations of a cell).
Seed 20261204.

Output: P(ADD), P(FAIL), P(KEEP-OPEN) per forecaster x family x target ratio x n; Procedural/Count only.
No slot, label or PREREG change follows from this script by itself.
"""
import json, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))
from lumen.provenance import stamp, write_once  # noqa: E402

SEED = 20261204
N_SIM = 4000
N_BOOT = 2000
TARGETS = [0.70, 0.80, 0.90, 1.00, 1.10]
LOOKS = [20, 36, 50]


def load():
    g1 = json.loads((HERE / "frozen_G1_2026-12-04.json").read_text())
    rec1 = json.loads((REPO / "experiments/lumen-bench/prospective/rec1/frozen_REC1_2026-11-28.json").read_text())
    w3 = json.loads((REPO / "experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json").read_text())
    base = {}
    for k, v in rec1.items():
        if k.startswith("NCT"):
            base[k] = (v["P1"], v["B"])
    for k, v in w3.items():
        if k.startswith("NCT") and k not in base:
            r = v["REC1_style"]
            base[k] = (r["P1"], r["B"])
    trials = sorted({r["nct"] for r in g1["forecasts"]})
    missing = [t for t in trials if t not in base]
    assert not missing, missing
    p = {"L": {}, "LP": {}}
    for r in g1["forecasts"]:
        p[r["forecaster"]].setdefault(r["nct"], {})[r["arm_index"]] = r["p_positive"]
    out = []
    for t in trials:
        assert sorted(p["L"][t]) == sorted(p["LP"][t])
        arms = sorted(p["L"][t])
        out.append(dict(nct=t, P1=base[t][0], B=base[t][1],
                        L=np.array([p["L"][t][a] for a in arms], float),
                        LP=np.array([p["LP"][t][a] for a in arms], float)))
    return out


def logit(x):
    x = np.clip(x, 1e-4, 1 - 1e-4)
    return np.log(x / (1 - x))


def truth(tr, X, anchor, lam):
    return [1 / (1 + np.exp(-(logit(t[anchor]) + lam * (logit(t[X]) - logit(t[anchor]))))) for t in tr]


def exp_brier(p, q):
    return float(np.mean((p - q) ** 2 + q * (1 - q)))


def exp_ratio(tr, X, anchor, lam, ref="B"):
    qs = truth(tr, X, anchor, lam)
    bx = np.mean([exp_brier(t[X], q) for t, q in zip(tr, qs)])
    br = np.mean([exp_brier(np.full_like(q, t[ref]), q) for t, q in zip(tr, qs)])
    return bx / br


def solve_lam(tr, X, anchor, target):
    grid = np.linspace(-3, 6, 901)
    r = np.array([exp_ratio(tr, X, anchor, g) for g in grid])
    # use the branch lam >= 0 for targets < ratio at lam 0 ... search the whole grid for the closest root with lam >= -3
    best = None
    for i in range(len(grid) - 1):
        if (r[i] - target) * (r[i + 1] - target) <= 0:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(60):
                mid = (lo + hi) / 2
                if (exp_ratio(tr, X, anchor, lo) - target) * (exp_ratio(tr, X, anchor, mid) - target) <= 0:
                    hi = mid
                else:
                    lo = mid
            cand = (lo + hi) / 2
            # prefer the root closest to lam = 1 (X informative, right direction)
            if best is None or abs(cand - 1) < abs(best - 1):
                best = cand
    return best, float(r.min()), float(r.max())


def simulate(tr, X, qs, n, rng):
    T = len(tr)
    res_add = np.zeros(N_SIM, bool)
    res_fail = np.zeros(N_SIM, bool)
    boot_idx = rng.integers(0, n, size=(N_BOOT, n))
    W = np.zeros((N_BOOT, n))
    for b in range(N_BOOT):
        W[b] = np.bincount(boot_idx[b], minlength=n)
    W /= n
    # per simulation: pick trials, draw outcomes
    BX = np.zeros((N_SIM, n)); BP1 = np.zeros((N_SIM, n)); BB = np.zeros((N_SIM, n)); BC = np.zeros((N_SIM, n))
    for s in range(N_SIM):
        if n <= T:
            idx = rng.choice(T, size=n, replace=False)
        else:
            idx = np.concatenate([np.arange(T), rng.integers(0, T, size=n - T)])
        for j, i in enumerate(idx):
            t, q = tr[i], qs[i]
            e = (rng.random(q.shape) < q).astype(float)
            BX[s, j] = np.mean((t[X] - e) ** 2)
            BP1[s, j] = np.mean((t["P1"] - e) ** 2)
            BB[s, j] = np.mean((t["B"] - e) ** 2)
            BC[s, j] = np.mean((0.5 - e) ** 2)
    mX, mP1, mB, mC = BX.mean(1), BP1.mean(1), BB.mean(1), BC.mean(1)
    use_p1 = mP1 < mB
    Bbest = np.where(use_p1[:, None], BP1, BB)
    mbest = np.where(use_p1, mP1, mB)
    D = BX - Bbest                      # N_SIM x n
    boots = D @ W.T                     # N_SIM x N_BOOT bootstrap means
    upper = np.quantile(boots, 0.975, axis=1)
    res_add = (mX <= 0.90 * mbest) & (upper < 0)
    res_fail = mX >= 1.10 * np.minimum(mB, mC)
    return dict(P_ADD=round(float(res_add.mean()), 4), P_FAIL=round(float(res_fail.mean()), 4),
                P_KEEP_OPEN=round(float((~res_add & ~res_fail).mean()), 4),
                P_point_margin_only=round(float((mX <= 0.90 * mbest).mean()), 4),
                share_best_is_P1=round(float(use_p1.mean()), 4))


def main():
    tr = load()
    rng = np.random.default_rng(SEED)
    out = dict(item="C2 (rule 9b kind e)", round=201, what="G1 detectability: P(ADD)/P(FAIL) by true Brier ratio",
               n_trials=len(tr), n_arms={X: int(sum(len(t[X]) for t in tr)) for X in ("L", "LP")},
               n_sim=N_SIM, n_boot=N_BOOT, seed=SEED, looks=LOOKS,
               spread={X: dict(min=float(min(t[X].min() for t in tr)), max=float(max(t[X].max() for t in tr)),
                               mean_abs_dev_from_B=round(float(np.mean(np.concatenate(
                                   [np.abs(t[X] - t["B"]) for t in tr]))), 4)) for X in ("L", "LP")},
               cells=[])
    for fam, anchor in (("F-B", "B"), ("F-P1", "P1")):
        for X in ("L", "LP"):
            r_lam1 = exp_ratio(tr, X, anchor, 1.0)
            for target in TARGETS + ["lam=1"]:
                if target == "lam=1":
                    lam, rmin, rmax = 1.0, None, None
                else:
                    lam, rmin, rmax = solve_lam(tr, X, anchor, target)
                cell = dict(family=fam, forecaster=X, target_ratio_vs_B=target,
                            ratio_vs_B_at_lam1=round(r_lam1, 4))
                if lam is None:
                    cell.update({"reachable": False, "ratio_range_lam_-3_to_6": [round(rmin, 4), round(rmax, 4)]})
                    out["cells"].append(cell)
                    continue
                qs = truth(tr, X, anchor, lam)
                cell.update(reachable=True, lam=round(lam, 4),
                            exp_ratio_vs_B=round(exp_ratio(tr, X, anchor, lam, "B"), 4),
                            exp_ratio_vs_P1=round(exp_ratio(tr, X, anchor, lam, "P1"), 4),
                            looks={})
                for n in LOOKS:
                    cell["looks"][str(n)] = simulate(tr, X, qs, n, rng)
                out["cells"].append(cell)
                print(fam, X, target, cell.get("lam"), cell.get("exp_ratio_vs_P1"),
                      {k: (v["P_ADD"], v["P_FAIL"]) for k, v in cell["looks"].items()}, flush=True)
    write_once(HERE / "power_g1_result.json", stamp(out, prereg="experiments/g1-reasoning/power_g1.py"))


if __name__ == "__main__":
    main()
