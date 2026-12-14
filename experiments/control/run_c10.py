"""C10 (round 212): exposure and harm side by side for the round-208 gate study and the reach table.

Simulation only, no patient data, no network. Harm is a declared assumption (lumen/layers/harm.py), not fitted.
Labels: Hypothetical / Procedural. No combined benefit-harm score is computed.
Committed before its first run; result written once to experiments/control/c10_result.json.
"""
from __future__ import annotations
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lumen.layers import intervention as iv, harm
from lumen import provenance

OUT = pathlib.Path(__file__).with_name("c10_result.json")
THR = (0.02, 0.05, 0.08, 0.10, 0.15, 0.30)


def main():
    rep = {"what": "C10: exposure, harm and damage side by side (no combined score)", "label": harm.LABEL,
           "assumption": harm.ASSUMPTION, "sources": harm.SOURCES}
    for form in harm.FORMS:
        rep[f"gate_{form}_cd19"] = harm.gate_study("cd19_depletion", 0.2, form, thresholds=THR, delays=(0.0, 28.0))
        rep[f"gate_{form}_plasma"] = harm.gate_study("plasma_targeting", 0.2, form, thresholds=THR, delays=(0.0, 28.0))
    rep["reach_cumulative"] = harm.annotate(iv.report(), "cumulative")["modalities"]
    # tau_rec sensitivity for the reversible form at the best round-208 threshold (0.02, no delay)
    rep["tau_rec_sensitivity"] = {str(t): harm.gate_study("cd19_depletion", 0.2, "reversible", thresholds=(0.02,),
                                                          delays=(0.0,), tau_rec=t)["gated"][0]
                                  for t in (30.0, 90.0, 180.0, 365.0)}
    provenance.write_once(OUT, provenance.stamp(rep))
    for form in harm.FORMS:
        g = rep[f"gate_{form}_cd19"]
        print(form, "continuous", g["continuous"])
        for r in g["gated"]:
            print("  ", r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
