"""BQ4 part A rule (PREREG-BQ4, fixed): a marker SEPARATES if in >= 2 independent studies (n >= 20) it has AUC >= 0.80 for active
LN (or r_AI >= 0.5) AND |r_CI| < 0.3 (or chronicity reported as not associated). Input: partA_records.tsv written by hand from
the fixed queries' full texts/abstracts (columns: marker, pmid, n, auc_active, r_ai, r_ci, ci_not_associated[yes/no/NR]).
Committed before any part-A record is written (rule 12b). NR values never satisfy a criterion.
"""
import csv, pathlib, collections
P = pathlib.Path(__file__).with_name("partA_records.tsv")


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def main():
    ok = collections.defaultdict(set); seen = collections.defaultdict(set)
    for r in csv.DictReader(P.open(), delimiter="\t"):
        n = num(r["n"]) or 0
        if n < 20:
            continue
        seen[r["marker"]].add(r["pmid"])
        auc, rai, rci = num(r["auc_active"]), num(r["r_ai"]), num(r["r_ci"])
        act = (auc is not None and auc >= 0.80) or (rai is not None and rai >= 0.5)
        chron = (rci is not None and abs(rci) < 0.3) or r["ci_not_associated"].strip().lower() == "yes"
        if act and chron:
            ok[r["marker"]].add(r["pmid"])
    for m in sorted(seen):
        k = len(ok[m])
        verdict = "SEPARATES" if k >= 2 else ("CANDIDATE" if k == 1 or seen[m] else "NONE")
        print(f"{m}\tstudies {len(seen[m])}\tmeeting both {k}\t{verdict}")


if __name__ == "__main__":
    main()
