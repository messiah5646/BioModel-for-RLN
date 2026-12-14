"""G9: is activation-block gating under LINEAR damage robust, or a near-cutoff artefact? (round 223). Simulation only.
Pre-registered in PREREG-G9.md. Same 64 G5 sets (run_g5.draw, seed 20261207); core damage form unchanged (linear).
Run: python experiments/g9-actblock-linear/run_g9.py   (writes g9_result.json once; refuses to overwrite)
"""
from __future__ import annotations
import os, pathlib, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "g5-robust"))
import run_g5 as g5                                     # noqa: E402
from lumen.layers import intervention as iv            # noqa: E402
from lumen import provenance                            # noqa: E402

OUT = HERE / "g9_result.json"
NAME = "activation_block"
STRENGTHS = (0.2, 0.4, 0.6, 0.8)     # 20/40/60/80% of max 1.0
CUTOFFS = (1.25, 1.10)


def one_set(args):
    i, p, v = args
    floor = iv.untreated(params=p)["activity_end"]
    row = {"set": i, "params": v, "strengths": {}}
    for s in STRENGTHS:
        try:
            cont = iv.run(NAME, s, params=p)
            gates = []
            for f in g5.FS:
                g = iv.run(NAME, s, params=p, gate={"threshold": f * floor, "delay": 0.0})
                gates.append({"f": f, "exposure_ratio": g["exposure"] / cont["exposure"],
                              "damage_ratio": g["damage_104w"] / cont["damage_104w"]})
            r = {"gates": gates}
            for c in CUTOFFS:
                r[f"R4_holds_{c}"] = not [x for x in gates if x["damage_ratio"] <= c and x["exposure_ratio"] <= 0.90]
        except Exception as ex:     # counts as R4 holding = True (gating NOT shown to pay; PREREG s5)
            r = {"error": str(ex)[:200], **{f"R4_holds_{c}": True for c in CUTOFFS}}
        row["strengths"][str(s)] = r
    print(i, {s: (row["strengths"][str(s)]["R4_holds_1.25"], row["strengths"][str(s)]["R4_holds_1.1"]) for s in STRENGTHS},
          flush=True)
    return row


def main():
    rng = np.random.default_rng(g5.SEED)
    jobs = []
    for i in range(g5.NSETS):
        p, v = g5.draw(rng, ref=(i == 0))
        jobs.append((i, p, v))
    with ProcessPoolExecutor(int(os.environ.get("G9_WORKERS", "4"))) as ex:
        sets = sorted(ex.map(one_set, jobs), key=lambda r: r["set"])
    fail_share = {str(s): {str(c): sum(not x["strengths"][str(s)][f"R4_holds_{c}"] for x in sets) / g5.NSETS
                           for c in CUTOFFS} for s in STRENGTHS}
    # Positive control (PREREG s4): strength 0.4, cutoff 1.25 reproduces G8 (R4 fails 64/64).
    pc = fail_share["0.4"]["1.25"] == 1.0
    n125 = sum(fail_share[str(s)]["1.25"] >= 0.90 for s in STRENGTHS)
    n110 = sum(fail_share[str(s)]["1.1"] >= 0.90 for s in STRENGTHS)
    if not pc:
        decision = "INVALID (positive control failed: 0.4 / 1.25x did not reproduce G8)"
    elif n125 >= 3 and n110 >= 2:
        decision = "ROBUST: activation-block gating pays under linear damage across strengths and a stricter cutoff"
    else:
        decision = "SPECIFIC: activation-block linear-damage pass is strength/cutoff-specific; gating stays damage-form-dependent"
    rep = {"what": "G9: activation-block gating under linear damage (simulation only)", "prereg": "PREREG-G9.md",
           "positive_control_valid": bool(pc), "n_sets": g5.NSETS, "R4_fail_share": fail_share,
           "n_strengths_fail_ge90": {"1.25": n125, "1.1": n110}, "decision": decision, "sets": sets,
           "label": "Hypothetical (simulation); Count: sets"}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g9-actblock-linear/PREREG-G9.md"))
    print(fail_share, decision)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
