"""Build the CT Open entry table from LUMEN's frozen files (no new forecasting).

Reads only committed, write-once freezes and the registry snapshots fetched at freeze time.
P(significant win) = the frozen `assurance` (freeze_w3.py: Phi((M1 - 1.96 se_ant)/sqrt(sd^2+se_ant^2))).
P(significant loss) is DERIVED on 2026-12-08 from the same frozen M1/sd/se_ant with the mirror formula
Phi((-M1 - 1.96 se_ant)/sqrt(sd^2+se_ant^2)); it is used only for CT Open 3-way questions and is labelled derived.
Run from repo root:  python docs/submission/ct_open/build_ctopen_table.py
"""
import csv, json, math, os, sys
from statistics import NormalDist

PHI = NormalDist().cdf
W3 = "experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json"
G1 = "experiments/g1-reasoning/frozen_G1_2026-12-04.json"
SRC = ["experiments/lumen-bench/prospective/w3/sources", "experiments/lumen-bench/prospective/rec1/sources"]
OUT = "docs/submission/ct_open/lumen_ctopen_forecasts.csv"


def registry(nct):
    for d in SRC:
        p = os.path.join(d, nct + ".json")
        if os.path.exists(p):
            j = json.load(open(p))
            ps = j["protocolSection"]
            st, de = ps.get("statusModule", {}), ps.get("designModule", {})
            ivs = ps.get("armsInterventionsModule", {}).get("interventions", [])
            return {
                "status_at_freeze": st.get("overallStatus", ""),
                "primary_completion": st.get("primaryCompletionDateStruct", {}).get("date", ""),
                "primary_completion_type": st.get("primaryCompletionDateStruct", {}).get("type", ""),
                "allocation": de.get("designInfo", {}).get("allocation", ""),
                "intervention_types": ";".join(sorted({i.get("type", "") for i in ivs})),
                "has_results_at_freeze": j.get("hasResults", ""),
                "snapshot": p,
            }
    return {}


def window(pc, status):
    """Earliest CT Open window in which results could plausibly first appear (heuristic, not a CT Open rule)."""
    if not pc:
        return "unknown"
    y, m = int(pc[:4]), int(pc[5:7]) if len(pc) >= 7 else 6
    # results/topline typically 3-12 months after primary completion; already-past completions can report any time
    t = y * 12 + m + 3
    now = 2026 * 12 + 12
    t = max(t, 2027 * 12 + 3)  # first window still open for entry: Spring Open 2027 (Mar-Jun 2027, entry due 2027-02-28)
    yy, mm = divmod(t - 1, 12)
    mm += 1
    name = {3: "Spring", 4: "Spring", 5: "Spring", 6: "Summer", 7: "Summer", 8: "Summer",
            9: "Fall", 10: "Fall", 11: "Fall", 12: "Winter", 1: "Winter", 2: "Winter"}[mm]
    if mm in (1, 2):
        yy -= 1
    return f"{name} Open {yy}" + (" (or later)" if t > now else "")


def main():
    w3 = json.load(open(W3))
    g1 = json.load(open(G1))
    g1p = {}
    for f in g1["forecasts"]:
        if f["forecaster"] == "LP":
            g1p.setdefault(f["nct"], []).append(f["p_positive"])
    rows = []
    items = [(k, v, "W3 batch 1") for k, v in w3.items() if k.startswith("NCT")]
    items += [(k, v, "W1/REC1 (assurance in W3 _meta)") for k, v in w3["_meta"]["assurance_W1_21"]["trials"].items()]
    for nct, v, src in items:
        if "M1_pooled" in v:
            m1, sd = v["M1_pooled"]["prior_logOR"], v["M1_pooled"]["prior_sd"]
        else:
            m1, sd = v["M1"], v["sd"]
        se, a = v["se_ant"], v["assurance"]
        den = math.sqrt(sd * sd + se * se)
        a_chk = PHI((m1 - 1.96 * se) / den)
        assert abs(a_chk - a) < 6e-4, (nct, a, a_chk)  # frozen value reproduces from frozen parameters
        loss = PHI((-m1 - 1.96 * se) / den)
        r = registry(nct)
        endpoint = v.get("endpoint") or {"ln": "CRR", "sri4": "SRI-4", "bicla": "BICLA"}[v["table"]]
        rand = r.get("allocation") == "RANDOMIZED"
        drug = any(t in r.get("intervention_types", "") for t in ("DRUG", "BIOLOGICAL", "COMBINATION_PRODUCT"))
        elig = "likely" if rand and drug else "check: " + ("not randomized " if not rand else "") + ("no drug/biologic intervention" if not drug else "")
        rows.append({
            "nct": nct, "trial": v["trial"], "freeze_source": src, "endpoint": endpoint,
            "primary_week": v.get("primary_week", ""), **{k: r.get(k, "") for k in (
                "status_at_freeze", "primary_completion", "primary_completion_type", "allocation", "intervention_types", "has_results_at_freeze")},
            "ctopen_type_eligible": elig,
            "earliest_ctopen_window_heuristic": window(r.get("primary_completion", ""), r.get("status_at_freeze", "")),
            "M1_logOR": m1, "sd": sd, "se_ant": se,
            "P_sig_win_frozen_assurance": a,
            "P_sig_loss_derived_20261208": round(loss, 4),
            "P_no_sig_diff_derived": round(1 - a - loss, 4),
            "superiority_DECISION": f"({a:.4f}, {1 - a:.4f})",
            "G1_LP_p_positive_mean_NOT_significance": round(sum(g1p[nct]) / len(g1p[nct]), 3) if nct in g1p else "",
        })
    rows.sort(key=lambda x: (x["primary_completion"] or "9999", x["nct"]))
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(f"wrote {OUT}: {len(rows)} trials; type-eligible likely: {sum(r['ctopen_type_eligible']=='likely' for r in rows)}")
    for r in rows:
        print(r["nct"], r["trial"][:30].ljust(30), r["status_at_freeze"][:12].ljust(12), r["primary_completion"].ljust(10),
              r["allocation"][:10].ljust(10), r["ctopen_type_eligible"][:28].ljust(28), r["earliest_ctopen_window_heuristic"], r["P_sig_win_frozen_assurance"])


if __name__ == "__main__":
    main()
