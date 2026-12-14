"""BQ13 model side (round 293, written before any BQ13 harvest): LUMEN's predicted week-52 and week-104 response by type,
under cd19_depletion@80 (proxy for B-cell depletion) and untreated control. Maps an observed trial DD onto the S1 share."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/s1r-replenished")); import run_s1r as s
b = s.b
def ratios(p, y0, parts):
    e = b.eff(parts); p = dict(p); p["u"] = (lambda t, yy, pp, e=e: e); y = np.array(y0, float); out = {}
    for t0, t1 in ((0.0, 364.0), (364.0, b.H)):
        y = solve_ivp(b.rhs, (t0, t1), y, args=(p,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]; out[t1] = y.copy()
    u0 = b.upcr(np.array(y0, float), p, 0.0)
    return float(b.upcr(out[364.0], p, 364.0)/u0), float(b.upcr(out[b.H], p, b.H)/u0)
def one(args):
    i, p_set, typ, form = args
    p, y0 = b.typed(p_set, typ)
    if form == "threshold1x":
        base = b.simulate(p, y0, [(0.0, b.H, [])]); pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        p = dict(p, dmg_form="threshold", dmg_Ac=float(yH[4])); sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None: return {"set": i, "type": typ, "form": form, "ok": False}
        p["dmg_scale"] = sc
    t52, t104 = ratios(p, y0, b.REG["cd19_depletion@80"][0][2]); c52, c104 = ratios(p, y0, [])
    return {"set": i, "type": typ, "form": form, "ok": True, "t52": t52, "t104": t104, "c52": c52, "c104": c104}
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, st, t, f) for i, st in enumerate(sets) for t in ("none", "S1", "S4", "S5") for f in b.FORMS]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, jobs, chunksize=4))
    summ = {}
    for t in ("none", "S1", "S4", "S5"):
        for f in b.FORMS:
            R = [x for x in rows if x["type"] == t and x["form"] == f and x["ok"]]; fr = lambda k: round(sum(x[k] <= 0.5 for x in R)/len(R), 3)
            d = {k: fr(k) for k in ("t52", "t104", "c52", "c104")}; d["DD"] = round((d["t104"]-d["c104"])-(d["t52"]-d["c52"]), 3); d["n"] = len(R)
            summ[f"{t}|{f}"] = d
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "model_pred.json").write_text(json.dumps(provenance.stamp({"summary": summ, "rows": rows}, prereg="experiments/bq13-late-response/PREREG-BQ13.md"), indent=1))
    print(json.dumps(summ, indent=0))
