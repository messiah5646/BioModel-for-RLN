"""BQ17 (round 321): does plasma-cell targeting lead at delivered strengths? SIMULATION ONLY (Hypothetical).
Pre-registered in PREREG-BQ17.md; committed with it before any run. BQ2/BQ16 machinery unchanged."""
from __future__ import annotations
import json, math, pathlib, statistics, subprocess, sys, datetime
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("experiments/bq2-regimen", "experiments/g5-robust", "experiments/bq16-clearance-delivery", ""):
    sys.path.insert(0, str(ROOT / p))
import run_bq2 as b, run_g5 as g5, run_bq16 as q16   # noqa: E402
COURSE = 182.0

def ab_at(p, y0, s, t=180.0):
    pp = dict(p); e = b.eff([("plasma_targeting", s)] if s > 0 else [])
    pp["u"] = (lambda tt, yy, q, e=e: e)
    return float(solve_ivp(b.rhs, (0.0, t), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[3, -1])

def strength_for(p, y0, frac):
    """strength s with Ab(180) under s = frac x Ab(180) under SOC; bisection on log s in [1e-5, 5]."""
    ref = ab_at(p, y0, 0.0); lo, hi = math.log(1e-5), math.log(5.0)
    if ab_at(p, y0, math.exp(hi)) > frac * ref:
        return None
    for _ in range(40):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if ab_at(p, y0, math.exp(m)) > frac * ref else (lo, m)
    return math.exp(hi)

def one(args):
    i, p_set, typ, form = args
    p, y0 = b.typed(p_set, typ)
    base = b.simulate(p, y0, [(0.0, b.H, [])])
    if form == "threshold1x":
        pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        Ac = yH[4] + (b.LOOP["w"] * yH[6] if p["loop"] else 0.0)
        p = dict(p, dmg_form="threshold", dmg_Ac=float(Ac))
        sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None:
            return {"set": i, "type": typ, "form": form, "calibrated": False}
        p["dmg_scale"] = sc
    s50, s25 = strength_for(p, y0, 0.50), strength_for(p, y0, 0.25)
    R = {"soc": [(0.0, b.H, [])]}
    if s50 is not None:
        R["pt6m_50"] = [(0.0, COURSE, [("plasma_targeting", s50)])]
    if s25 is not None:
        R["pt6m_25"] = [(0.0, COURSE, [("plasma_targeting", s25)])]
    R16 = q16.regs(p["d_Ab"])
    for k in ("fcrn60", "fcrn75", "plasma40", "cd19_80"):
        R[k] = R16[k]
    return {"set": i, "type": typ, "form": form, "calibrated": True, "s50": s50, "s25": s25,
            "reg": {k: b.simulate(p, y0, v) for k, v in R.items()}}

def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, t, f) for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    cells, miss = {}, 0
    for t in b.TYPES:
        for f in b.FORMS:
            rs = [r for r in rows if r["type"] == t and r["form"] == f and r["calibrated"]]
            ok = [r for r in rs if "pt6m_50" in r["reg"] and "pt6m_25" in r["reg"]]; miss += len(rs) - len(ok)
            cell = {"n": len(ok), "s50_med": statistics.median(r["s50"] for r in ok), "s25_med": statistics.median(r["s25"] for r in ok)}
            for k in ok[0]["reg"]:
                if k == "soc":
                    continue
                cell[k] = {"med_dmg_ratio": statistics.median(r["reg"][k]["damage_104w"] / r["reg"]["soc"]["damage_104w"] for r in ok),
                           "resp52": sum(r["reg"][k]["upcr_ratio_52w"] <= 0.5 for r in ok) / len(ok)}
            cells[f"{t}|{f}"] = cell
    le = lambda k: sum(c[k]["med_dmg_ratio"] <= c["fcrn60"]["med_dmg_ratio"] for c in cells.values())
    r50, r25 = le("pt6m_50"), le("pt6m_25")
    verdict = "PLASMA-HOLDS" if r50 >= 4 else ("PLASMA-NEEDS-DEEP" if r25 >= 4 else "FCRN-LEADS")
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    out = {"label": "Hypothetical (simulation; Count: parameter sets)", "cells": cells, "sets_without_strength": miss,
           "pt6m_50_le_fcrn60_cells": r50, "pt6m_25_le_fcrn60_cells": r25, "verdict": verdict,
           "run_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "git_head": head}
    (HERE / "bq17_result.json").write_text(json.dumps(out, indent=1))
    print(verdict, r50, r25, miss, flush=True)

if __name__ == "__main__":
    main()
