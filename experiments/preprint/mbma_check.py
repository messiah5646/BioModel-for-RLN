"""Round 179 (F2), descriptive only, post hoc, no pass rule: pooled LN control-arm complete renal response
at weeks 44-56 from the committed resp_table.csv (one control arm per trial), to set beside the published
pooled placebo + standard-of-care CRR (~27% at 48-52 weeks; J Rheumatol 52 Suppl 1:154, 2025).
The two sources likely share trials, so agreement is a consistency check, not independent validation."""
import csv, json, os, statistics
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows = list(csv.DictReader(open(os.path.join(ROOT, "experiments/lumen-bench/resp_table.csv"))))
by = {}
for r in rows:
    if 44 <= int(r["week"]) <= 56:
        by.setdefault(r["trial"], (int(r["r_ctrl"]), int(r["n_ctrl"]), int(r["week"])))
R = sum(v[0] for v in by.values()); N = sum(v[1] for v in by.values())
print(json.dumps({"n_trials": len(by), "responders": R, "patients": N, "pooled_crr": round(R / N, 3),
                  "median_trial_crr": round(statistics.median(v[0] / v[1] for v in by.values()), 3),
                  "range": [round(min(v[0] / v[1] for v in by.values()), 3), round(max(v[0] / v[1] for v in by.values()), 3)],
                  "trials": sorted(by), "published_comparator": "~27% (J Rheumatol 52 Suppl 1:154)"}, indent=1))
