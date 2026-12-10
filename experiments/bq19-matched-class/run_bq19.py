"""BQ19 (round 331): at a matched antibody fall, does the drug class matter, or only duration? SIMULATION ONLY (Hypothetical).
Pre-registered in PREREG-BQ19.md; committed with it before any run. BQ2/BQ17 machinery unchanged."""
from __future__ import annotations
import json, math, pathlib, statistics, subprocess, sys, datetime
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("experiments/bq2-regimen", "experiments/g5-robust", ""):
    sys.path.insert(0, str(ROOT / p))
import run_bq2 as b, run_g5 as g5   # noqa: E402
CLASSES = ("cd19_depletion", "plasma_targeting", "antibody_clearance", "activation_block")
COURSE, FRAC = 182.0, 0.50

def ab_at(p, y0, cls, s, t=180.0):
    pp = dict(p); e = b.eff([(cls, s)] if s > 0 else [])
    pp["u"] = (lambda tt, yy, q, e=e: e)
    return float(solve_ivp(b.rhs, (0.0, t), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[3, -1])

def strength_for(p, y0, cls):
    ref = ab_at(p, y0, cls, 0.0); top = 1.0 if cls == "activation_block" else 5.0
    lo, hi = math.log(1e-6), math.log(top)
    if ab_at(p, y0, cls, top) > FRAC * ref:
        return None
    for _ in range(40):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if ab_at(p, y0, cls, math.exp(m)) > FRAC * ref else (lo, m)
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
    soc = b.simulate(p, y0, [(0.0, b.H, [])])
    out = {"set": i, "type": typ, "form": form, "calibrated": True, "soc": soc, "s": {}, "reg": {}}
    for c in CLASSES:
        s = strength_for(p, y0, c); out["s"][c] = s
        if s is None:
            continue
        out["reg"][c + "|sus"] = b.simulate(p, y0, [(0.0, b.H, [(c, s)])])
        out["reg"][c + "|6m"] = b.simulate(p, y0, [(0.0, COURSE, [(c, s)])])
    return out

def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, t, f) for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    cells = {}; reached = {c: 0 for c in CLASSES}; total = 0
    for r in rows:
        if r["calibrated"]:
            total += 1
            for c in CLASSES:
                reached[c] += r["s"][c] is not None
    for t in b.TYPES:
        for f in b.FORMS:
            rs = [r for r in rows if r["type"] == t and r["form"] == f and r["calibrated"]]
            cell = {}
            for k in [c + "|" + d for c in CLASSES for d in ("sus", "6m")]:
                v = [r["reg"][k]["damage_104w"] / r["soc"]["damage_104w"] for r in rs if k in r["reg"]]
                if len(v) >= 32:
                    cell[k] = {"n": len(v), "med_dmg_ratio": statistics.median(v),
                               "resp52": sum(r["reg"][k]["upcr_ratio_52w"] <= 0.5 for r in rs if k in r["reg"]) / len(v)}
            cells[f"{t}|{f}"] = cell
    best, margin = {}, 0
    for name, cell in cells.items():
        sus = sorted((v["med_dmg_ratio"], k.split("|")[0]) for k, v in cell.items() if k.endswith("|sus"))
        best[name] = sus[0][1]
        if len(sus) > 1 and sus[0][0] <= 0.9 * sus[1][0]:
            margin += 1
    top = max(set(best.values()), key=list(best.values()).count)
    nbest = list(best.values()).count(top)
    verdict = f"CLASS-MATTERS ({top})" if nbest >= 5 and margin >= 4 else "CLASS-NEUTRAL"
    dur = {c: sum(cell[c + "|sus"]["med_dmg_ratio"] < cell[c + "|6m"]["med_dmg_ratio"] for cell in cells.values()
                  if c + "|sus" in cell and c + "|6m" in cell) for c in CLASSES}
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    res = {"label": "Hypothetical (simulation; Count: parameter sets)", "cells": cells, "best_sustained": best,
           "best_count": nbest, "margin_cells": margin, "verdict": verdict, "reached_target": reached, "calibrated_rows": total,
           "sustained_beats_course_cells": dur,
           "run_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "git_head": head}
    (HERE / "bq19_result.json").write_text(json.dumps(res, indent=1))
    print(verdict, best, margin, reached, flush=True)

if __name__ == "__main__":
    main()
