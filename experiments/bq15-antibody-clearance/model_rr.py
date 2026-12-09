"""BQ15 model side (round 312, before harvest): LUMEN's predicted week-52 responder RR for antibody_clearance@80 vs SOC, by type."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq13-late-response")); import model_pred as m
s, b = m.s, m.b
def one(a):
    i, st, typ = a; p, y0 = b.typed(st, typ)
    t52, _ = m.ratios(p, y0, b.REG["antibody_clearance@80"][0][2]); c52, _ = m.ratios(p, y0, [])
    return typ, t52 <= 0.5, c52 <= 0.5
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, [(i, st, t) for i, st in enumerate(sets) for t in ("none", "S1", "S4", "S5")]))
    out = {}
    for t in ("none", "S1", "S4", "S5"):
        R = [r for r in rows if r[0] == t]; tr = np.mean([r[1] for r in R]); cr = np.mean([r[2] for r in R])
        out[t] = {"treated": round(float(tr), 3), "soc": round(float(cr), 3), "RR": round(float(tr/cr), 2) if cr > 0 else None}
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "model_rr.json").write_text(json.dumps(provenance.stamp(out, prereg="experiments/bq15-antibody-clearance/PREREG-BQ15.md"), indent=1)); print(json.dumps(out))
