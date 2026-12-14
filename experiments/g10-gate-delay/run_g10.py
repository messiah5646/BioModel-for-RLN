"""G10: does the G6/G8 un-park survive a realistic monitoring delay? (round 226). Simulation only. Pre-registered in PREREG-G10.md.
Same 64 G5 sets and the G6 calibration (unchanged). R4 as in G5/G8, with the gate reading activity `delay` days earlier.
Run: python experiments/g10-gate-delay/run_g10.py   (writes g10_result.json once; refuses to overwrite)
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

OUT = HERE / "g10_result.json"
FORMS = (("threshold_1x", 1.0), ("threshold_2x", 2.0))
CLASSES = {"cd19_depletion": 0.2, "plasma_targeting": 0.2}
DELAYS = (0.0, 28.0, 91.0)


def r4(q, name, strength, floor, delay):
    cont = iv.run(name, strength, params=q)
    gates = []
    for f in g5.FS:
        g = iv.run(name, strength, params=q, gate={"threshold": f * floor, "delay": delay})
        gates.append({"f": f, "exposure_ratio": g["exposure"] / cont["exposure"],
                      "damage_ratio": g["damage_104w"] / cont["damage_104w"]})
    counter = [x for x in gates if x["damage_ratio"] <= 1.25 and x["exposure_ratio"] <= 0.90]
    return {"R4_holds": not counter, "gates": gates}


def one_set(args):
    i, p, v = args
    base = iv.untreated(params=p)
    d0, floor = base["damage_104w"], base["activity_end"]
    row = {"set": i, "params": v, "forms": {}}
    for fname, mult in FORMS:
        q = dict(p, dmg_form="threshold", dmg_Ac=mult * floor)
        sc = g6.calibrate(q, d0)
        if sc is None:
            row["forms"][fname] = {"calibrated": False}
            continue
        q["dmg_scale"] = sc
        res = {"calibrated": True, "dmg_scale": sc}
        for name, s in CLASSES.items():
            for d in DELAYS:
                key = f"{name}@{int(d)}"
                try:
                    res[key] = r4(q, name, s, floor, d)
                except Exception as ex:   # counts as R4 holding (gating not shown to pay; PREREG s5)
                    res[key] = {"R4_holds": True, "error": str(ex)[:200]}
        row["forms"][fname] = res
        print(i, fname, {k: v["R4_holds"] for k, v in res.items() if "@" in k}, flush=True)
    return row


def main():
    rng = np.random.default_rng(g5.SEED)
    jobs = []
    for i in range(g5.NSETS):
        p, v = g5.draw(rng, ref=(i == 0))
        jobs.append((i, p, v))
    with ProcessPoolExecutor(int(os.environ.get("G10_WORKERS", "4"))) as ex:
        sets = sorted(ex.map(one_set, jobs), key=lambda r: r["set"])
    share = {}
    for fname, _ in FORMS:
        cal = [s["forms"][fname] for s in sets if s["forms"][fname].get("calibrated")]
        share[fname] = {"n_calibrated": len(cal)}
        for name in CLASSES:
            for d in DELAYS:
                key = f"{name}@{int(d)}"
                share[fname][key] = sum(c[key]["R4_holds"] for c in cal) / len(cal) if cal else None
    # Positive control (PREREG s4): delay 0 reproduces G8 (cd19 22/64, 6/64; plasma 34/64, 7/64).
    exp = {("threshold_1x", "cd19_depletion"): 22, ("threshold_2x", "cd19_depletion"): 6,
           ("threshold_1x", "plasma_targeting"): 34, ("threshold_2x", "plasma_targeting"): 7}
    pc = all(abs(share[f][f"{n}@0"] - k / 64) < 1e-9 for (f, n), k in exp.items())
    verdict = {}
    for name in CLASSES:
        pays = [d for d in DELAYS if any(share[f][f"{name}@{int(d)}"] < 0.90 for f, _ in FORMS)]
        md = max(pays) if pays else None
        verdict[name] = ("quarterly-visit readout (91 d) suffices" if md == 91.0 else
                         "needs about monthly readout (<= 28 d)" if md == 28.0 else
                         "needs real-time readout (0 d)" if md == 0.0 else "gating not shown to pay")
    decision = verdict if pc else "INVALID (positive control failed: delay 0 did not reproduce G8)"
    rep = {"what": "G10: gate readout delay under threshold damage (simulation only)", "prereg": "PREREG-G10.md",
           "positive_control_valid": bool(pc), "n_sets": g5.NSETS, "share_R4_holds": share, "decision": decision,
           "sets": sets, "label": "Hypothetical (simulation; damage forms declared, not fitted); Count: sets"}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g10-gate-delay/PREREG-G10.md"))
    print(share, decision)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
