"""BQ16 (round 316): does the antibody-clearance top rank survive real-world delivery? SIMULATION ONLY (Hypothetical).
Pre-registered in PREREG-BQ16.md; committed with it, before any run. Reuses BQ2 machinery unchanged (same 64 G5 sets,
types S1/S4/S5, forms linear/threshold1x, threshold calibration)."""
from __future__ import annotations
import json, pathlib, statistics, subprocess, sys, datetime
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "bq2-regimen")); sys.path.insert(0, str(ROOT / "experiments" / "g5-robust"))
sys.path.insert(0, str(ROOT))
import run_bq2 as b, run_g5 as g5   # noqa: E402

def regs(d_ab):
    plex = [("antibody_clearance", 0.15)]
    fc = lambda f: [("antibody_clearance", d_ab * (1.0 / (1.0 - f) - 1.0))]
    return {
        "soc": [(0.0, b.H, [])],
        "plex_once": [(0.0, 14.0, plex)],
        "plex_q3m": [(91.0 * k, 91.0 * k + 14.0, plex) for k in range(8)],
        "fcrn60": [(0.0, b.H, fc(0.60))],
        "fcrn75": [(0.0, b.H, fc(0.75))],
        "clear80_ref": b.REG["antibody_clearance@80"],
        "plasma40": b.REG["plasma_targeting@40"],
        "cd19_80": b.REG["cd19_depletion@80"],
    }

def one(args):
    i, p_set, typ, form = args
    p, y0 = b.typed(p_set, typ)
    base = b.simulate(p, y0, [(0.0, b.H, [])])
    if form == "threshold1x":
        from scipy.integrate import solve_ivp
        pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        Ac = yH[4] + (b.LOOP["w"] * yH[6] if p["loop"] else 0.0)
        p = dict(p, dmg_form="threshold", dmg_Ac=float(Ac))
        sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None:
            return {"set": i, "type": typ, "form": form, "calibrated": False}
        p["dmg_scale"] = sc
    return {"set": i, "type": typ, "form": form, "calibrated": True,
            "reg": {k: b.simulate(p, y0, s) for k, s in regs(p["d_Ab"]).items()}}

def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, t, f) for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    cells = {}
    for t in b.TYPES:
        for f in b.FORMS:
            rs = [r for r in rows if r["type"] == t and r["form"] == f and r["calibrated"]]
            cell = {"n": len(rs)}
            for k in rs[0]["reg"]:
                if k == "soc":
                    continue
                dr = [r["reg"][k]["damage_104w"] / r["reg"]["soc"]["damage_104w"] for r in rs]
                cell[k] = {"med_dmg_ratio": statistics.median(dr),
                           "resp52": sum(r["reg"][k]["upcr_ratio_52w"] <= 0.5 for r in rs) / len(rs)}
            cell["soc_resp52"] = sum(r["reg"]["soc"]["upcr_ratio_52w"] <= 0.5 for r in rs) / len(rs)
            cells[f"{t}|{f}"] = cell
    worse = lambda k: sum(c[k]["med_dmg_ratio"] > c["plasma40"]["med_dmg_ratio"] for c in cells.values())
    r1, r2 = worse("plex_once"), worse("fcrn60")
    verdict = ("IMPLAUSIBLE-STRENGTH" if r1 >= 4 and r2 >= 4 else
               "SUSTAINED-ONLY" if r1 >= 4 else "APHERESIS-HOLDS")
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    out = {"label": "Hypothetical (simulation; Count: parameter sets)", "cells": cells,
           "plex_once_worse_cells": r1, "fcrn60_worse_cells": r2, "fcrn75_worse_cells": worse("fcrn75"),
           "plex_q3m_worse_cells": worse("plex_q3m"), "verdict": verdict,
           "run_utc": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), "git_head": head}
    (HERE / "bq16_result.json").write_text(json.dumps(out, indent=1))
    print(verdict, r1, r2, flush=True)

if __name__ == "__main__":
    main()
