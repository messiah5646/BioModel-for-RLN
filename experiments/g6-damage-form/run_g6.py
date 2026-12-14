"""G6: damage-form sensitivity of the gated-delivery verdict (RT-20261207-1, round 217). Simulation only.

Pre-registered in PREREG-G6.md (committed with this script, before any run). Re-uses the 64 G5 parameter sets
(same draw, same seed) and the G5 evaluate() unchanged; only the damage form in the core changes.
Run: python experiments/g6-damage-form/run_g6.py   (writes g6_result.json once; refuses to overwrite)
"""
from __future__ import annotations
import pathlib, sys, math
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "g5-robust"))
import run_g5 as g5                                     # noqa: E402  draw(), evaluate(), SEED, NSETS
from lumen.layers import intervention as iv            # noqa: E402
from lumen import provenance                            # noqa: E402

OUT = HERE / "g6_result.json"
FORMS = (("linear", None), ("threshold_0.5x", 0.5), ("threshold_1x", 1.0), ("threshold_2x", 2.0), ("convex", None))
CAL_TOL, CAL_LO, CAL_HI, CAL_IT = 0.01, 1e-3, 1e6, 60


def calibrate(p, d_target):
    """dmg_scale so untreated damage_104w matches the linear form's (PREREG s3). None if not reachable."""
    def d(scale):
        return iv.untreated(params=dict(p, dmg_scale=scale))["damage_104w"]
    lo, hi = math.log(CAL_LO), math.log(CAL_HI)
    if d(math.exp(hi)) < d_target * (1 - CAL_TOL) or d(math.exp(lo)) > d_target * (1 + CAL_TOL):
        return None
    for _ in range(CAL_IT):
        mid = 0.5 * (lo + hi)
        v = d(math.exp(mid))
        if abs(v / d_target - 1) <= CAL_TOL:
            return math.exp(mid)
        lo, hi = (mid, hi) if v < d_target else (lo, mid)
    return None


def one_set(args):
    """All forms for one set. Per-set logic unchanged from the PREREG commit (f62f06d); only moved into a function."""
    i, p, v = args
    row = {"set": i, "params": v, "forms": {}}
    base = iv.untreated(params=p)
    d0, floor = base["damage_104w"], base["activity_end"]
    for name, mult in FORMS:
        try:
            if name == "linear":
                q = dict(p)
            else:
                q = dict(p, dmg_form="threshold" if mult else "convex")
                if mult:
                    q["dmg_Ac"] = mult * floor
                sc = calibrate(q, d0)
                if sc is None:
                    row["forms"][name] = {"calibrated": False}
                    print(i, name, "uncalibratable", flush=True)
                    continue
                q["dmg_scale"] = sc
            e = g5.evaluate(q)
            e.update(ok=True, calibrated=True, dmg_scale=q.get("dmg_scale", 1.0), dmg_Ac=q.get("dmg_Ac"))
        except Exception as ex:     # counts as "R4 does not hold" (PREREG s6)
            e = {"ok": False, "calibrated": True, "error": str(ex)[:200], "R1_holds": False, "R3_holds": False,
                 "R4_holds": False}
        row["forms"][name] = e
        print(i, name, e.get("R4_holds"), e.get("R4_best_excess"), flush=True)
    return row


def main():
    # Execution-only change after PREREG, before any run: draw all sets serially first (same rng stream as G5),
    # then evaluate sets in a process pool (G6_WORKERS, default 4). Results are sorted by set index.
    rng = np.random.default_rng(g5.SEED)
    jobs = []
    for i in range(g5.NSETS):
        p, v = g5.draw(rng, ref=(i == 0))
        jobs.append((i, p, v))
    import os
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(int(os.environ.get("G6_WORKERS", "4"))) as ex:
        sets = sorted(ex.map(one_set, jobs), key=lambda r: r["set"])

    ctrl = [s["forms"]["linear"] for s in sets]
    valid = all(c.get("ok") and c["R4_holds"] for c in ctrl)        # PREREG s5: linear must reproduce G5 (64/64)
    summary = {}
    for name, _ in FORMS:
        cal = [s["forms"][name] for s in sets if s["forms"][name].get("calibrated")]
        n_cal = len(cal)
        summary[name] = {"n_calibrated": n_cal, "n_uncalibratable": g5.NSETS - n_cal,
                         "testable": n_cal >= 0.9 * g5.NSETS,
                         "R4_share": sum(c["R4_holds"] for c in cal) / n_cal if n_cal else None,
                         "R1_share": sum(c["R1_holds"] for c in cal) / n_cal if n_cal else None,
                         "R3_share": sum(c["R3_holds"] for c in cal) / n_cal if n_cal else None}
    thr = [k for k in summary if k.startswith("threshold")]
    if not valid:
        decision = "INVALID (positive control failed: linear form did not reproduce G5 R4 64/64)"
    elif any(summary[k]["testable"] and summary[k]["R4_share"] < 0.90 for k in thr):
        decision = ("UN-PARK: gated delivery worth it only if LN damage accrues above an activity threshold; "
                    "next item = power/count pre-check of open LN cohorts (threshold vs linear)")
    elif all(summary[k]["testable"] and summary[k]["R4_share"] >= 0.90 for k in summary):
        decision = "ROBUST: gated-delivery parking holds under every declared damage form"
    else:
        decision = "MIXED: no threshold form fails, but a form is untestable or convex < 90% (report; no un-park)"
    rep = {"what": "G6: damage-form sensitivity of the gated-delivery verdict (simulation only)",
           "prereg": "PREREG-G6.md", "positive_control_valid": bool(valid), "n_sets": g5.NSETS,
           "summary": summary, "decision": decision, "sets": sets,
           "label": "Hypothetical (simulation; damage forms declared, not fitted); Count: sets"}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g6-damage-form/PREREG-G6.md"))
    print(summary, decision)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
