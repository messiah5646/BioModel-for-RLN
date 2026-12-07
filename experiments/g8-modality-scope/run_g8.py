"""G8: does the G6 un-park hold beyond CD19 depletion? (round 221). Simulation only. Pre-registered in PREREG-G8.md.

Same 64 G5 sets (run_g5.draw, seed 20261207) and the G6 calibration (run_g6.calibrate, unchanged). R4 is computed exactly
as in run_g5.evaluate, but for a given effector class and strength.
Run: python experiments/g8-modality-scope/run_g8.py   (writes g8_result.json once; refuses to overwrite)
"""
from __future__ import annotations
import os, pathlib, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "g5-robust"))
sys.path.insert(0, str(HERE.parent / "g6-damage-form"))
import run_g5 as g5                                     # noqa: E402
import run_g6 as g6                                     # noqa: E402
from lumen.layers import intervention as iv            # noqa: E402
from lumen import provenance                            # noqa: E402

OUT = HERE / "g8_result.json"
FORMS = (("linear", None), ("threshold_1x", 1.0), ("threshold_2x", 2.0))
CLASSES = {"cd19_depletion": 0.2, "plasma_targeting": 0.2, "activation_block": 0.4, "antibody_clearance": 0.2}  # 40% of max


def r4(q, name, strength, floor):
    """R4 exactly as run_g5.evaluate, for any effector class (gate thresholds f x untreated activity_end, delay 0)."""
    cont = iv.run(name, strength, params=q)
    gates = []
    for f in g5.FS:
        g = iv.run(name, strength, params=q, gate={"threshold": f * floor, "delay": 0.0})
        gates.append({"f": f, "exposure_ratio": g["exposure"] / cont["exposure"],
                      "damage_ratio": g["damage_104w"] / cont["damage_104w"]})
    counter = [x for x in gates if x["damage_ratio"] <= 1.25 and x["exposure_ratio"] <= 0.90]
    return {"R4_holds": not counter, "R4_gates": gates,
            "best": min(counter, key=lambda x: x["exposure_ratio"]) if counter else None}


def one_set(args):
    i, p, v = args
    row = {"set": i, "params": v, "forms": {}}
    base = iv.untreated(params=p)
    d0, floor = base["damage_104w"], base["activity_end"]
    for fname, mult in FORMS:
        if mult is None:
            q = dict(p)
        else:
            q = dict(p, dmg_form="threshold", dmg_Ac=mult * floor)
            sc = g6.calibrate(q, d0)
            if sc is None:
                row["forms"][fname] = {"calibrated": False}
                continue
            q["dmg_scale"] = sc
        res = {"calibrated": True, "dmg_scale": q.get("dmg_scale", 1.0)}
        for name, s in CLASSES.items():
            try:
                res[name] = r4(q, name, s, floor)
            except Exception as ex:     # counts as R4 not holding (PREREG s6)
                res[name] = {"R4_holds": False, "error": str(ex)[:200]}
        row["forms"][fname] = res
        print(i, fname, {n: res[n]["R4_holds"] for n in CLASSES}, flush=True)
    return row


def main():
    rng = np.random.default_rng(g5.SEED)
    jobs = []
    for i in range(g5.NSETS):
        p, v = g5.draw(rng, ref=(i == 0))
        jobs.append((i, p, v))
    with ProcessPoolExecutor(int(os.environ.get("G8_WORKERS", "4"))) as ex:
        sets = sorted(ex.map(one_set, jobs), key=lambda r: r["set"])
    share = {}
    for fname, _ in FORMS:
        cal = [s["forms"][fname] for s in sets if s["forms"][fname].get("calibrated")]
        share[fname] = {"n_calibrated": len(cal),
                        **{n: (sum(c[n]["R4_holds"] for c in cal) / len(cal) if cal else None) for n in CLASSES}}
    # Positive control (PREREG s5): cd19 reproduces G6 (64/64 linear, 22/64 threshold_1x, 6/64 threshold_2x).
    pc = (share["linear"]["cd19_depletion"] == 1.0 and abs(share["threshold_1x"]["cd19_depletion"] - 22 / 64) < 1e-9
          and abs(share["threshold_2x"]["cd19_depletion"] - 6 / 64) < 1e-9)
    others = ("plasma_targeting", "activation_block", "antibody_clearance")
    thr = ("threshold_1x", "threshold_2x")
    fails = {n: [f for f in thr if share[f][n] is not None and share[f][n] < 0.90] for n in others}
    if not pc:
        decision = "INVALID (positive control failed: cd19 did not reproduce G6)"
    elif all(not fails[n] for n in others):
        decision = "NARROW: un-park holds for CD19-directed gated delivery only"
    elif all(fails[n] for n in others):
        decision = "GENERAL: un-park holds for every effector class (wording 'gated delivery' stays)"
    else:
        decision = "NAMED: un-park holds for cd19_depletion + " + ", ".join(n for n in others if fails[n])
    rep = {"what": "G8: effector-class scope of the G6 un-park (simulation only)", "prereg": "PREREG-G8.md",
           "positive_control_valid": bool(pc), "n_sets": g5.NSETS, "strengths": CLASSES, "share_R4_holds": share,
           "fails_under_threshold": fails, "decision": decision, "sets": sets,
           "label": "Hypothetical (simulation; damage forms declared, not fitted); Count: sets"}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g8-modality-scope/PREREG-G8.md"))
    print(share, decision)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
