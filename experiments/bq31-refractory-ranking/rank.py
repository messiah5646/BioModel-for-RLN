"""BQ31 test bed: rank SLE / LN drugs by RELATIVE effect, with rank uncertainty.

New value (rule 9c): `lumen forecast` returns the SAME pooled prior for every molecule
(round 116: molecule/target anchoring is 31% worse than the pooled mean), so the shipped
forecaster cannot rank candidates at all. This test bed does not try to fix that. It asks a
different, answerable question: given the frozen open trial corpus, how much of a RANK ORDER
is actually identified, and which drugs are separated from the pooled average by the data
rather than by a prior? No round has produced a rank-order-with-uncertainty over the corpus.

Method (declared before running, PREREG-BQ31.md):
  - effect = Haldane-corrected log OR, drug arm vs its own control arm, same conventions as
    experiments/lumen-bench/lumen_forecast.py (load()).
  - one row per (trial, arm): the latest week <= 104.
  - per molecule: random-effects (DerSimonian-Laird tau^2) inverse-variance pooled log OR.
  - empirical-Bayes shrinkage of each molecule to the corpus mean, with the corpus tau^2 as the
    between-molecule prior variance. This is what stops a 1-arm molecule from topping the table.
  - rank uncertainty: 10,000 parametric bootstrap draws from each molecule's shrunk posterior;
    report the median rank and a 95% rank interval.
  - RELATIVE ONLY. No arm rates, no absolute effects, no trial sizes (ledger R-20261209-1).

Endpoint families are NOT pooled with each other: renal response (LN), SRI-4 (SLE) and BICLA
(SLE) are ranked separately. Cross-endpoint comparison is not identified by this corpus.

Research and simulation only. Not clinical guidance.
"""
import json
import math
import sys

import numpy as np
import pandas as pd

TABLES = {
    "ln_plus_pub": "experiments/lumen-bench/resp_table_plus_pub.csv",
    "sri4": "experiments/lumen-bench/sle/sri4_table.csv",
    "bicla": "experiments/lumen-bench/sle/bicla_table.csv",
}
RNG = np.random.default_rng(20261231)


def load(path):
    R = pd.read_csv(path)
    a = R.r_drug + 0.5
    b = R.n_drug - R.r_drug + 0.5
    c = R.r_ctrl + 0.5
    d = R.n_ctrl - R.r_ctrl + 0.5
    R["lor"] = np.log(a * d / (b * c))
    R["se"] = np.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return R


def iv(x, se):
    w = 1 / np.asarray(se) ** 2
    m = float((w * np.asarray(x)).sum() / w.sum())
    return m, float(1 / math.sqrt(w.sum()))


def dl_tau2(x, se):
    x = np.asarray(x, dtype=float)
    se = np.asarray(se, dtype=float)
    if len(x) < 2:
        return 0.0
    w = 1 / se ** 2
    m = (w * x).sum() / w.sum()
    Q = (w * (x - m) ** 2).sum()
    denom = w.sum() - (w ** 2).sum() / w.sum()
    if denom <= 0:
        return 0.0
    return max(0.0, float((Q - (len(x) - 1)) / denom))


def latest_per_arm(R):
    return R[R.week <= 104].sort_values("week").groupby(["trial", "arm"]).tail(1)


def rank_table(name, path, n_boot=10000):
    R = load(path)
    P = latest_per_arm(R)
    corpus_mu, corpus_se = iv(P.lor, P.se)
    corpus_tau2 = dl_tau2(P.lor.values, P.se.values)

    rows = []
    for mol, g in P.groupby("molecule"):
        m_raw, se_raw = iv(g.lor, g.se)
        tau2_within = dl_tau2(g.lor.values, g.se.values)
        # random-effects within molecule: inflate each arm's variance by tau2_within
        w = 1 / (g.se.values ** 2 + tau2_within)
        m_re = float((w * g.lor.values).sum() / w.sum())
        se_re = float(1 / math.sqrt(w.sum()))
        # empirical-Bayes shrinkage to the corpus mean
        shrink = corpus_tau2 / (corpus_tau2 + se_re ** 2) if (corpus_tau2 + se_re ** 2) > 0 else 0.0
        m_eb = corpus_mu + shrink * (m_re - corpus_mu)
        se_eb = math.sqrt(max(corpus_tau2 * (1 - shrink), 1e-9))
        rows.append(
            dict(
                molecule=mol,
                target=sorted(set(g.target))[0],
                n_arms=int(len(g)),
                n_trials=int(g.trial.nunique()),
                logOR_re=round(m_re, 3),
                se_re=round(se_re, 3),
                logOR_shrunk=round(m_eb, 3),
                se_shrunk=round(se_eb, 3),
                shrink_weight=round(float(shrink), 3),
            )
        )
    D = pd.DataFrame(rows)

    # rank uncertainty by parametric bootstrap on the shrunk posteriors
    draws = RNG.normal(
        D.logOR_shrunk.values[None, :], D.se_shrunk.values[None, :], size=(n_boot, len(D))
    )
    # rank 1 = largest effect
    order = (-draws).argsort(axis=1).argsort(axis=1) + 1
    D["rank_median"] = np.median(order, axis=0).astype(int)
    D["rank_lo"] = np.percentile(order, 2.5, axis=0).astype(int)
    D["rank_hi"] = np.percentile(order, 97.5, axis=0).astype(int)
    # is the molecule separated from the corpus mean by its own data (pre-shrinkage)?
    z = (D.logOR_re - corpus_mu) / D.se_re
    D["separated_from_corpus"] = np.abs(z) > 1.96
    D["z_vs_corpus"] = z.round(2)
    D = D.sort_values("logOR_shrunk", ascending=False).reset_index(drop=True)

    meta = dict(
        table=name,
        n_arms=int(len(P)),
        n_trials=int(P.trial.nunique()),
        n_molecules=int(len(D)),
        corpus_mean_logOR=round(corpus_mu, 3),
        corpus_tau2=round(corpus_tau2, 4),
        n_separated=int(D.separated_from_corpus.sum()),
        # how much rank information is there at all? share of molecule pairs whose
        # 95% rank intervals do not overlap
        distinguishable_pairs=None,
    )
    k = len(D)
    nonoverlap = sum(
        1
        for i in range(k)
        for j in range(i + 1, k)
        if D.rank_hi[i] < D.rank_lo[j] or D.rank_hi[j] < D.rank_lo[i]
    )
    meta["distinguishable_pairs"] = f"{nonoverlap}/{k * (k - 1) // 2}"
    return D, meta


def main():
    out = {}
    for name, path in TABLES.items():
        D, meta = rank_table(name, path)
        D.to_csv(f"experiments/bq31-refractory-ranking/rank_{name}.csv", index=False)
        out[name] = meta
        print(f"\n=== {name}: {meta['n_trials']} trials, {meta['n_arms']} arms, "
              f"{meta['n_molecules']} molecules; corpus mean logOR {meta['corpus_mean_logOR']}, "
              f"tau2 {meta['corpus_tau2']}")
        print(f"    separated from corpus mean (|z|>1.96): {meta['n_separated']}/{meta['n_molecules']}; "
              f"rank-distinguishable pairs: {meta['distinguishable_pairs']}")
        print(D[["molecule", "target", "n_trials", "n_arms", "logOR_re", "se_re",
                 "logOR_shrunk", "rank_median", "rank_lo", "rank_hi",
                 "separated_from_corpus"]].to_string(index=False))
    with open("experiments/bq31-refractory-ranking/rank_result.json", "w") as f:
        json.dump(out, f, indent=1)
    print("\nRELATIVE EFFECTS ONLY. No absolute rates. Research and simulation only.")


if __name__ == "__main__":
    main()
