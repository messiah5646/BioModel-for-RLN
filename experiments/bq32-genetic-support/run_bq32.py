"""BQ32 / H-12 test bed: does human genetic support for the target predict relative drug effect
*within* the SLE/LN trial corpus?

Pre-registered in PREREG-BQ32.md. Inputs frozen before analysis:
  - experiments/bq31-refractory-ranking/rank_{sri4,bicla,ln_plus_pub}.csv  (relative effects)
  - experiments/bq32-genetic-support/targets.tsv        (target -> gene map, frozen first)
  - experiments/bq32-genetic-support/ot_genetic_scores.tsv  (Open Targets MONDO_0007915,
        datatypeScores id 'genetic_association'; 'clinical' and 'literature' EXCLUDED)

Relative effects only. Research and simulation only. Not clinical guidance.
"""
import json
import math

import numpy as np
import pandas as pd
from scipy import stats

BASE = "experiments/bq32-genetic-support"
RANK = "experiments/bq31-refractory-ranking"
TABLES = ["sri4", "bicla", "ln_plus_pub"]
LEAK = ["TLR7/8", "TYK2"]  # pre-registered sensitivity: seen before pre-registration
RNG = np.random.default_rng(20261231)


def target_scores():
    T = pd.read_csv(f"{BASE}/targets.tsv", sep="\t")
    G = pd.read_csv(f"{BASE}/ot_genetic_scores.tsv", sep="\t").set_index("gene")
    out = {}
    for _, r in T.iterrows():
        if r.genes == "EXCLUDE":
            continue
        genes = [g.strip() for g in r.genes.split(",")]
        # pre-declared rule: max over the target's genes
        out[r.target] = max(float(G.loc[g, "genetic_association"]) for g in genes)
    return out


def target_level(table, scores):
    D = pd.read_csv(f"{RANK}/rank_{table}.csv")
    rows = []
    for tgt, g in D.groupby("target"):
        if tgt not in scores:
            continue
        # inverse-variance average of the molecules on this target (pre-shrinkage estimates,
        # so the genetics test is not reading the corpus prior back out of the shrinkage)
        w = 1 / g.se_re.values ** 2
        rows.append(
            dict(
                target=tgt,
                genetic=scores[tgt],
                logOR=float((w * g.logOR_re.values).sum() / w.sum()),
                se=float(1 / math.sqrt(w.sum())),
                n_molecules=int(len(g)),
                molecules=";".join(sorted(g.molecule)),
            )
        )
    return pd.DataFrame(rows).sort_values("genetic", ascending=False).reset_index(drop=True)


def spearman_boot(x, y, n=10000):
    rho = stats.spearmanr(x, y).statistic
    p = stats.spearmanr(x, y).pvalue
    k = len(x)
    draws = []
    for _ in range(n):
        idx = RNG.integers(0, k, k)
        if len(set(x[idx])) < 2 or len(set(y[idx])) < 2:
            continue
        draws.append(stats.spearmanr(x[idx], y[idx]).statistic)
    lo, hi = np.percentile(draws, [2.5, 97.5])
    return round(float(rho), 3), round(float(p), 4), [round(float(lo), 3), round(float(hi), 3)]


def main():
    scores = target_scores()
    res = {"n_targets_mapped": len(scores),
           "n_with_any_genetic_support": sum(1 for v in scores.values() if v > 0),
           "n_with_score_ge_0.5": sum(1 for v in scores.values() if v >= 0.5),
           "tables": {}}
    print(f"Mapped targets: {len(scores)}; with any genetic_association > 0: "
          f"{res['n_with_any_genetic_support']}; with score >= 0.5: {res['n_with_score_ge_0.5']}")

    for t in TABLES:
        D = target_level(t, scores)
        D.to_csv(f"{BASE}/pairs_{t}.csv", index=False)
        x, y = D.genetic.values, D.logOR.values
        rho, p, ci = spearman_boot(x, y)
        # pre-registered sensitivity: drop the two leaked targets
        S = D[~D.target.isin(LEAK)]
        rho_s, p_s, ci_s = spearman_boot(S.genetic.values, S.logOR.values)
        # secondary binary contrast
        sup = D[D.genetic >= 0.5].logOR.values
        uns = D[D.genetic < 0.5].logOR.values
        mw = stats.mannwhitneyu(sup, uns, alternative="two-sided") if len(sup) and len(uns) else None
        entry = dict(
            n_targets=int(len(D)),
            spearman_rho=rho, p=p, boot_ci=ci,
            spearman_rho_no_leak=rho_s, p_no_leak=p_s, boot_ci_no_leak=ci_s,
            n_supported=int(len(sup)), n_unsupported=int(len(uns)),
            median_logOR_supported=round(float(np.median(sup)), 3) if len(sup) else None,
            median_logOR_unsupported=round(float(np.median(uns)), 3) if len(uns) else None,
            mannwhitney_p=round(float(mw.pvalue), 4) if mw else None,
        )
        res["tables"][t] = entry
        print(f"\n=== {t}: {len(D)} targets")
        print(f"  Spearman rho = {rho} (p {p}, boot 95% CI {ci})")
        print(f"  without TLR7/8 and TYK2: rho = {rho_s} (p {p_s}, CI {ci_s})")
        print(f"  binary: supported (>=0.5) n={len(sup)} median logOR "
              f"{entry['median_logOR_supported']} vs unsupported n={len(uns)} median "
              f"{entry['median_logOR_unsupported']}; Mann-Whitney p {entry['mannwhitney_p']}")
        print(D[["target", "genetic", "logOR", "se", "molecules"]].to_string(index=False))

    with open(f"{BASE}/result_bq32.json", "w") as f:
        json.dump(res, f, indent=1)

    # pre-registered conclusion rule
    s, b = res["tables"]["sri4"], res["tables"]["bicla"]
    print("\n--- PRE-REGISTERED CONCLUSION RULE ---")
    supported = (s["spearman_rho"] > 0.3 and s["boot_ci"][0] > 0
                 and math.copysign(1, b["spearman_rho"]) == math.copysign(1, s["spearman_rho"])
                 and s["spearman_rho_no_leak"] > 0)
    refuted = s["boot_ci"][1] < 0.3 and b["boot_ci"][1] < 0.3
    print("SUPPORTED" if supported else ("REFUTED" if refuted else "INCONCLUSIVE"))
    print("Relative effects only. Research and simulation only. Not clinical guidance.")


if __name__ == "__main__":
    main()
