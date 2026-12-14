"""S1R (round 284): S1 responder rates under shortened long-lived plasma-cell lifespan (d_Pl x m). Simulation only.
Committed with PREREG-S1R.md before any run."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "bq2-regimen")); sys.path.insert(0, str(ROOT / "experiments" / "g5-robust"))
import run_bq2 as b                                            # noqa: E402
import run_g5 as g5                                            # noqa: E402
MS = (1, 3, 10, 30); REGS = ("cd19_depletion@80", "plasma_targeting@80")
def one(args):
    i, p_set, form, m = args
    p, y0 = b.typed(p_set, "S1"); p["d_Pl"] = p["d_Pl"] * m
    base = b.simulate(p, y0, [(0.0, b.H, [])])
    if form == "threshold1x":
        from scipy.integrate import solve_ivp
        pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        p = dict(p, dmg_form="threshold", dmg_Ac=float(yH[4]))
        sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None: return {"set": i, "form": form, "m": m, "calibrated": False}
        p["dmg_scale"] = sc
    return {"set": i, "form": form, "m": m, "calibrated": True,
            "resp": {r: b.simulate(p, y0, b.REG[r])["upcr_ratio_52w"] <= 0.5 for r in REGS}}
def main():
    rng = np.random.default_rng(g5.SEED); sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, f, m) for i, s in enumerate(sets) for f in b.FORMS for m in MS]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, jobs, chunksize=4))
    D = json.loads((ROOT / "experiments/bq2-regimen/bq2_result.json").read_text())
    s5 = {f: {r: float(np.mean([x["reg"][r]["upcr_ratio_52w"] <= 0.5 for x in D["rows"] if x["type"] == "S5" and x["form"] == f and x["calibrated"]])) for r in REGS} for f in b.FORMS}
    u, fr = 0.15, 0.26; summ = {}
    for f in b.FORMS:
        for m in MS:
            R = [x for x in rows if x["form"] == f and x["m"] == m and x["calibrated"]]
            r1 = {r: float(np.mean([x["resp"][r] for x in R])) for r in REGS}
            gap = (1-u) * (fr*(r1[REGS[1]] - r1[REGS[0]]) + (1-fr)*(s5[f][REGS[1]] - s5[f][REGS[0]]))
            summ[f"{f}|m={m}"] = dict(n=len(R), S1=r1, gap=round(gap, 3))
    ok = {f: [m for m in MS if m <= 10 and summ[f"{f}|m={m}"]["gap"] <= 0.12] for f in b.FORMS}
    v = "RECONCILES" if all(ok[f] for f in b.FORMS) else ("PARTIAL" if any(ok[f] for f in b.FORMS) else "DOES NOT RECONCILE")
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "s1r_result.json").write_text(json.dumps(provenance.stamp({"S5": s5, "summary": summ, "reconciling_m": ok, "verdict": v}, prereg="experiments/s1r-replenished/PREREG-S1R.md"), indent=1))
    for k, x in summ.items(): print(k, x)
    print("S5", s5, "verdict", v)
if __name__ == "__main__":
    main()
