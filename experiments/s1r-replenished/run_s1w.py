"""S1W (round 288): S1 week-52 vs week-104 UPCR response under cd19_depletion@80. Committed with PREREG-S1W.md before any run."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); import run_s1r as s
b = s.b
def ratios(p, y0):
    e = b.eff(b.REG["cd19_depletion@80"][0][2]); p = dict(p); p["u"] = (lambda t, yy, pp, e=e: e)
    y = np.array(y0, float); out = {}
    for t0, t1 in ((0.0, 364.0), (364.0, b.H)):
        y = solve_ivp(b.rhs, (t0, t1), y, args=(p,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]; out[t1] = y.copy()
    u0 = b.upcr(np.array(y0, float), p, 0.0)
    return float(b.upcr(out[364.0], p, 364.0) / u0), float(b.upcr(out[b.H], p, b.H) / u0)
def one(args):
    i, p_set, form = args
    p, y0 = b.typed(p_set, "S1"); base = b.simulate(p, y0, [(0.0, b.H, [])])
    if form == "threshold1x":
        pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        p = dict(p, dmg_form="threshold", dmg_Ac=float(yH[4])); sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None: return {"set": i, "form": form, "calibrated": False}
        p["dmg_scale"] = sc
    r52, r104 = ratios(p, y0)
    chk = b.simulate(p, y0, b.REG["cd19_depletion@80"])["upcr_ratio_52w"]
    return {"set": i, "form": form, "calibrated": True, "r52": r52, "r104": r104, "chk52": chk}
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, [(i, st, f) for i, st in enumerate(sets) for f in b.FORMS], chunksize=4))
    summ = {}
    for f in b.FORMS:
        R = [x for x in rows if x["form"] == f and x["calibrated"]]
        nr52 = [x for x in R if x["r52"] > 0.5]; late = [x for x in nr52 if x["r104"] <= 0.5]
        summ[f] = dict(n=len(R), resp52=sum(x["r52"] <= 0.5 for x in R), nonresp52=len(nr52), resp104_among_nr52=len(late),
                       frac=round(len(late)/len(nr52), 3) if nr52 else None, max_chk_diff=max(abs(x["r52"]-x["chk52"]) for x in R))
    fr = [summ[f]["frac"] for f in b.FORMS]
    v = "SLOW" if all(x is not None and x >= 0.8 for x in fr) else ("REFRACTORY" if all(x is not None and x <= 0.2 for x in fr) else "MIXED")
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "s1w_result.json").write_text(json.dumps(provenance.stamp({"summary": summ, "verdict": v, "rows": rows}, prereg="experiments/s1r-replenished/PREREG-S1W.md"), indent=1))
    print(summ, v)
