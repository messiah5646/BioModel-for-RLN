"""Round 297 (model only, before the CAC harvest): how the control share and the drug-minus-control gap at week 52 depend on SOC strength s_inf."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq13-late-response")); import model_pred as m
s = m.s; b = m.b
def one(a):
    i, st, typ, si = a; p, y0 = b.typed(st, typ); p["s_inf"] = si
    t52, t104 = m.ratios(p, y0, b.REG["cd19_depletion@80"][0][2]); c52, c104 = m.ratios(p, y0, [])
    return dict(set=i, type=typ, s_inf=si, t52=t52, c52=c52, t104=t104, c104=c104)
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    SI = (0.3, 0.45, 0.6, 0.8, 1.0)
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, [(i, st, t, si) for i, st in enumerate(sets) for t in ("none", "S1") for si in SI], chunksize=4))
    out = {}
    for t in ("none", "S1"):
        for si in SI:
            R = [x for x in rows if x["type"] == t and x["s_inf"] == si]; f = lambda k: round(np.mean([x[k] <= 0.5 for x in R]), 3)
            out[f"{t}|{si}"] = {k: f(k) for k in ("c52", "t52", "c104", "t104")}; o = out[f"{t}|{si}"]; o["gap52"] = round(o["t52"]-o["c52"], 3); o["gap104"] = round(o["t104"]-o["c104"], 3)
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "sens_sinf.json").write_text(json.dumps(provenance.stamp({"summary": out}, prereg="experiments/cac-control-arm/PREREG-CAC.md"), indent=1))
    for k, v in out.items(): print(k, v)
