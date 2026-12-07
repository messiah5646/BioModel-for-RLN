"""C8 (round 208): run the intervention/controllability study and write a stamped result.

Simulation only, no patient data, no network. Labels: Hypothetical / Procedural (rule 3).
"""
from __future__ import annotations
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lumen.layers import intervention as iv
from lumen import provenance

OUT = pathlib.Path(__file__).with_name("c8_result.json")

def main():
    rep = iv.report()
    rep["timing_cost"] = {m: iv.timing_cost(m, iv.MODALITIES[m].max_strength) for m in iv.MODALITIES}
    rep["gate_study"] = iv.gate_study("cd19_depletion", 0.2)
    rep["gate_study_plasma"] = iv.gate_study("plasma_targeting", 0.2)
    # Where must the gate threshold sit? The untreated arm's activity floor is ~0.10, so thresholds above it fire
    # only during the early peak. Sweep across and below the floor.
    rep["gate_threshold_sweep"] = iv.gate_study(
        "cd19_depletion", 0.2, thresholds=(0.02, 0.05, 0.08, 0.10, 0.15, 0.30), delays=(0.0, 28.0))
    OUT.write_text(json.dumps(provenance.stamp(rep), indent=1, default=float) + "\n")
    print(iv.text(rep))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
