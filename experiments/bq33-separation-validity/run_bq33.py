"""BQ33 test bed: does separation from the corpus mean predict later development outcome,
where pairwise rank order does not?

Pre-registered in PREREG-BQ33.md. Inputs: BQ31 rank tables (frozen), outcomes.tsv (coded from
the 2026-12-31 active-trial sweep plus approvals, every row sourced).

Relative effects only. Research and simulation only. Not clinical guidance.
"""
import json

import pandas as pd
from scipy import stats

BASE = "experiments/bq33-separation-validity"
RANK = "experiments/bq31-refractory-ranking"
TABLES = ["sri4", "bicla", "ln_plus_pub"]
BLIND = ["acazicolcept", "lulizumab", "efavaleukin", "vobarilizumab",
         "PF-04236921", "ALXN2050", "deucravacitinib"]


def molecule_view():
    """One row per molecule: did it separate anywhere, and with which sign."""
    frames = []
    for t in TABLES:
        D = pd.read_csv(f"{RANK}/rank_{t}.csv")
        D["table"] = t
        frames.append(D)
    A = pd.concat(frames)
    rows = []
    for mol, g in A.groupby("molecule"):
        sep = g[g.separated_from_corpus]
        if len(sep):
            signs = set((sep.logOR_re > 0).tolist())
            rows.append(dict(molecule=mol, separated=True,
                             sign="pos" if signs == {True} else ("neg" if signs == {False} else "mixed"),
                             tables=";".join(sep.table)))
        else:
            # negative control uses the sign of the raw pooled log OR
            w = 1 / g.se_re ** 2
            m = float((w * g.logOR_re).sum() / w.sum())
            rows.append(dict(molecule=mol, separated=False,
                             sign="pos" if m > 0 else "neg", tables=";".join(g.table)))
    return pd.DataFrame(rows)


def concordance(D, label):
    """positive sign -> ADVANCED, negative sign -> STOPPED. PENDING excluded."""
    E = D[(D.outcome != "PENDING") & (D.sign != "mixed")].copy()
    E["concordant"] = ((E.sign == "pos") & (E.outcome == "ADVANCED")) | \
                      ((E.sign == "neg") & (E.outcome == "STOPPED"))
    k, n = int(E.concordant.sum()), int(len(E))
    p = stats.binomtest(k, n, 0.5).pvalue if n else None
    print(f"\n{label}: concordance {k}/{n} = {k / n:.3f} (binomial p vs 0.5 = {p:.4f})" if n
          else f"\n{label}: no scorable molecules")
    if n:
        bad = E[~E.concordant]
        if len(bad):
            print("  discordant:", ", ".join(f"{r.molecule} ({r.sign} -> {r.outcome})"
                                             for r in bad.itertuples()))
    return dict(k=k, n=n, concordance=round(k / n, 3) if n else None,
                binomial_p=round(float(p), 4) if n else None,
                discordant=sorted(E[~E.concordant].molecule.tolist()))


def main():
    M = molecule_view()
    O = pd.read_csv(f"{BASE}/outcomes.tsv", sep="\t")
    D = M.merge(O, on="molecule", how="left")
    missing = D[D.outcome.isna()]
    if len(missing):
        print("WARNING - unscored molecules:", list(missing.molecule))
    D = D.dropna(subset=["outcome"])
    D.to_csv(f"{BASE}/coded.csv", index=False)
    print(f"molecules: {len(D)}; separated: {int(D.separated.sum())}; "
          f"outcomes ADVANCED {int((D.outcome=='ADVANCED').sum())}, "
          f"STOPPED {int((D.outcome=='STOPPED').sum())}, "
          f"PENDING {int((D.outcome=='PENDING').sum())}")

    res = {}
    res["primary_separated"] = concordance(D[D.separated], "PRIMARY (separated molecules)")
    res["negative_control_nonseparated"] = concordance(
        D[~D.separated], "NEGATIVE CONTROL (non-separated, sign of raw pooled log OR)")
    res["blind_only"] = concordance(
        D[D.separated & D.molecule.isin(BLIND)], "SENSITIVITY 1 (blind-only separated)")
    res["excl_obinutuzumab"] = concordance(
        D[D.separated & (D.molecule != "obinutuzumab")], "SENSITIVITY 2 (separated, obinutuzumab excluded)")

    # base-rate context: positive separation as a screen for ADVANCED
    sep_pos = D[D.separated & (D.sign == "pos")]
    adv_rate_all = (D.outcome == "ADVANCED").mean()
    prec = (sep_pos.outcome == "ADVANCED").mean() if len(sep_pos) else None
    tab = [[int((sep_pos.outcome == "ADVANCED").sum()), int((sep_pos.outcome != "ADVANCED").sum())],
           [int(((~(D.separated & (D.sign == "pos"))) & (D.outcome == "ADVANCED")).sum()),
            int(((~(D.separated & (D.sign == "pos"))) & (D.outcome != "ADVANCED")).sum())]]
    fisher_p = stats.fisher_exact(tab, alternative="greater").pvalue
    res["positive_separation_as_screen"] = dict(
        n_positively_separated=int(len(sep_pos)),
        precision_for_ADVANCED=round(float(prec), 3) if prec is not None else None,
        base_rate_ADVANCED_in_corpus=round(float(adv_rate_all), 3),
        table_2x2=tab, fisher_p_one_sided=round(float(fisher_p), 4))
    print(f"\nPOSITIVE SEPARATION AS A SCREEN FOR 'ADVANCED':")
    print(f"  precision {prec:.3f} (n {len(sep_pos)}) vs corpus base rate {adv_rate_all:.3f}; "
          f"Fisher one-sided p {fisher_p:.4f}")
    print(f"  positively separated: {', '.join(sep_pos.molecule)}")

    with open(f"{BASE}/result_bq33.json", "w") as f:
        json.dump(res, f, indent=1)

    print("\n--- PRE-REGISTERED CONCLUSION RULE ---")
    pr, nc, bl = (res["primary_separated"], res["negative_control_nonseparated"], res["blind_only"])
    supported = (pr["concordance"] >= 0.75 and pr["binomial_p"] < 0.05
                 and nc["concordance"] < pr["concordance"]
                 and bl["concordance"] is not None and bl["concordance"] >= 0.6)
    refuted = pr["concordance"] < 0.6 or (nc["concordance"] or 0) >= pr["concordance"]
    print("SUPPORTED (Emerging)" if supported else ("REFUTED" if refuted else "INCONCLUSIVE"))
    print("\nRelative effects only. Research and simulation only. Not clinical guidance.")


if __name__ == "__main__":
    main()
