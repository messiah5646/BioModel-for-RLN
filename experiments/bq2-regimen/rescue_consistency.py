"""Round 264 post-hoc consistency check (NOT pre-registered: the observed value was read in r261).
LUMEN refractory mixture + CD19 depletion (rituximab-like) predicted 52-week responder rate (UPCR ratio <= 0.5)
vs the 2026 systematic review of rituximab rescue (PMID 42806593, n 445): ORR 12 mo 0.70 (95% CI 0.51-0.86)."""
import json, pathlib, sys
D = json.loads((pathlib.Path(__file__).with_name("bq2_result.json")).read_text())
def fr(form, typ, reg):
    R = [r for r in D["rows"] if r["calibrated"] and r["form"] == form and r["type"] == typ]
    return sum(r["reg"][reg]["upcr_ratio_52w"] <= 0.5 for r in R) / len(R)
out = {}
for form in ("linear", "threshold1x"):
    f = {t: fr(form, t, "cd19_depletion@80") for t in ("S1", "S4", "S5")}
    for s2 in (0.0, 0.14, 0.23, 0.36, 0.67):
        for a in (0.0, 0.25):
            act = 1 - s2
            out[f"{form}|S2={s2}|S4frac={a}"] = round(act*(a*f["S4"] + (1-a)/2*(f["S1"] + f["S5"])), 3)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2])); from lumen import provenance
pathlib.Path(__file__).with_name("rescue_consistency.json").write_text(json.dumps(provenance.stamp({"predicted_responder_rate": out, "observed_ORR_12mo": [0.70, 0.51, 0.86], "source": "PMID 42806593"}), indent=1))
for k, v in out.items(): print(k, v)
