"""r287 descriptive-only (post hoc, not a pre-registered test): where between m = 1 and 3 does S1 switch to CD19-responsive?
Fine grid of d_Pl multipliers (f_l unchanged, as in the pre-registered S1R run), same 64 sets, both forms."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import run_s1r as s
MS = (1.0, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0, 2.5)
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, st, f, m) for i, st in enumerate(sets) for f in s.b.FORMS for m in MS]
    with ProcessPoolExecutor() as ex: rows = list(ex.map(s.one, jobs, chunksize=4))
    out = {}
    for f in s.b.FORMS:
        for m in MS:
            R = [x for x in rows if x["form"] == f and x["m"] == m and x["calibrated"]]
            out[f"{f}|m={m}"] = {"half_life_days": round(np.log(2)/(0.0019*m)), "cd19": float(np.mean([x["resp"]["cd19_depletion@80"] for x in R])), "n": len(R)}
    (HERE / "threshold_m.json").write_text(json.dumps(out, indent=1)); [print(k, v) for k, v in out.items()]
