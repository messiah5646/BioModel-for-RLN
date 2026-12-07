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
    OUT.write_text(json.dumps(provenance.stamp(rep), indent=1, default=float) + "\n")
    print(iv.text(rep))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
