"""r286 post hoc sensitivity (declared deviation): scale f_l by m together with d_Pl, so the Pl steady state is unchanged
(pure turnover change). Same sets, S1, linear + threshold1x, cd19_depletion@80 vs plasma_targeting@80."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); import run_s1r as s
b = s.b
def one(args):
    i, p_set, form, m = args
    orig = b.typed
    def typed2(ps, t):
        p, y0 = orig(ps, t); p["f_l"] = p["f_l"] * m; return p, y0
    b.typed = typed2
    try: return s.one((i, p_set, form, m))
    finally: b.typed = orig
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, st, f, m) for i, st in enumerate(sets) for f in b.FORMS for m in (1, 3, 10, 30)]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(one, jobs, chunksize=4))
    out = {}
    for f in b.FORMS:
        for m in (1, 3, 10, 30):
            R = [x for x in rows if x["form"] == f and x["m"] == m and x["calibrated"]]
            out[f"{f}|m={m}"] = {r: float(np.mean([x["resp"][r] for x in R])) for r in s.REGS} | {"n": len(R)}
    (HERE / "sens_fl.json").write_text(json.dumps(out, indent=1)); [print(k, v) for k, v in out.items()]
