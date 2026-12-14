"""CAC model side (round 296): untreated UPCR responder share at weeks 24/52/104 by type."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/s1r-replenished")); import run_s1r as s
b = s.b; T = (168.0, 364.0, 728.0)
def one(args):
    i, p_set, typ = args; p, y0 = b.typed(p_set, typ); e = b.eff([]); p = dict(p); p["u"] = (lambda t, yy, pp, e=e: e)
    sol = solve_ivp(b.rhs, (0, 728.0), np.array(y0, float), args=(p,), method="LSODA", rtol=1e-8, atol=1e-10, t_eval=T)
    u0 = b.upcr(np.array(y0, float), p, 0.0)
    return {"set": i, "type": typ, **{f"r{int(t)}": float(b.upcr(sol.y[:, k], p, t)/u0) for k, t in enumerate(T)}}
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, [(i, st, t) for i, st in enumerate(sets) for t in ("none", "S1", "S4", "S5")]))
    sh = {t: {k: round(np.mean([x[k] <= 0.5 for x in rows if x["type"] == t]), 3) for k in ("r168", "r364", "r728")} for t in ("none", "S1", "S4", "S5")}
    W = {"none": .70, "S1": .15, "S4": .075, "S5": .075}; mix = {k: round(sum(W[t]*sh[t][k] for t in W), 3) for k in ("r168", "r364", "r728")}
    out = {"by_type": sh, "mix": mix}
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "model_ctrl.json").write_text(json.dumps(provenance.stamp({**out, "rows": rows}, prereg="experiments/cac-control-arm/PREREG-CAC.md"), indent=1)); print(json.dumps(out))
