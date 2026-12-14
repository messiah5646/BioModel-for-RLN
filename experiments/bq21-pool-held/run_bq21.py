"""BQ21 (round 341): BQ20 and the S1R key cell re-run with the plasma-cell pool size held (d_Pl x m AND f_l x m).
SIMULATION ONLY (Hypothetical). Pre-registered in PREREG-BQ21.md; committed with it before any run."""
from __future__ import annotations
import json, pathlib, statistics, subprocess, sys, datetime
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("experiments/bq20-class-plasma-life", "experiments/bq19-matched-class", "experiments/bq2-regimen",
          "experiments/g5-robust", ""):
    sys.path.insert(0, str(ROOT / p))
import run_bq20 as z, run_bq19 as q, run_bq2 as b, run_g5 as g5   # noqa: E402
MS = (1, 3, 10)
_typed = b.typed

def typed_held(m):
    def f(ps, t):
        p, y0 = _typed(ps, t); p["d_Pl"] = p["d_Pl"] * m; p["f_l"] = p["f_l"] * m; return p, y0
    return f

def one_a(args):
    i, p_set, typ, form, m = args
    b.typed = typed_held(m)
    try:
        r = q.one((i, p_set, typ, form))
    finally:
        b.typed = _typed
    r["m"] = m
    return r

def one_b(args):
    i, p_set, form, m = args
    p, y0 = typed_held(m)(p_set, "S1")
    if form == "threshold1x":
        from scipy.integrate import solve_ivp
        base = b.simulate(p, y0, [(0.0, b.H, [])])
        pp = dict(p); pp["u"] = (lambda t, yy, qq: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), np.array(y0, float), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        p = dict(p, dmg_form="threshold", dmg_Ac=float(yH[4]))
        sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None:
            return {"form": form, "m": m, "calibrated": False}
        p["dmg_scale"] = sc
    return {"form": form, "m": m, "calibrated": True,
            "soc": b.simulate(p, y0, [(0.0, b.H, [])])["upcr_ratio_52w"] <= 0.5,
            "resp": {r: b.simulate(p, y0, b.REG[r])["upcr_ratio_52w"] <= 0.5 for r in ("cd19_depletion@80", "plasma_targeting@80")}}

def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    with ProcessPoolExecutor() as ex:
        ra = list(ex.map(one_a, [(i, s, t, f, m) for m in MS for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS], chunksize=2))
        rb = list(ex.map(one_b, [(i, s, f, m) for m in MS for i, s in enumerate(sets) for f in b.FORMS], chunksize=4))
    A = {f"m={m}": z.summarise([r for r in ra if r["m"] == m]) for m in MS}
    for m in MS:   # untreated-arm check: median SOC damage per cell
        A[f"m={m}"]["soc_dmg_med"] = {f"{t}|{f}": statistics.median(r["soc"]["damage_104w"] for r in ra
                                      if r["m"] == m and r["type"] == t and r["form"] == f and r["calibrated"])
                                      for t in b.TYPES for f in b.FORMS}
    vs = [A[f"m={m}"]["verdict"] for m in (3, 10)]
    a_overall = "ROBUST-NEUTRAL" if all(v == "CLASS-NEUTRAL" for v in vs) else "CONDITIONAL"
    B = {}
    for m in MS:
        for f in b.FORMS:
            R = [x for x in rb if x["m"] == m and x["form"] == f and x["calibrated"]]
            B[f"m={m}|{f}"] = {"n": len(R), "soc": float(np.mean([x["soc"] for x in R])),
                               **{k: float(np.mean([x["resp"][k] for x in R])) for k in ("cd19_depletion@80", "plasma_targeting@80")}}
    c3 = [B[f"m=3|{f}"]["cd19_depletion@80"] for f in b.FORMS]
    b_verdict = "S1R-CONFIRMED" if min(c3) >= 0.9 else ("S1R-WITHDRAWN" if max(c3) <= 0.6 else "S1R-PARTIAL")
    control = A["m=1"]["best_sustained"]
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    res = {"label": "Hypothetical (simulation; Count: parameter sets)", "partA": A, "partA_overall": a_overall,
           "partB": B, "partB_verdict": b_verdict, "control_m1_best": control,
           "run_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "git_head": head}
    (HERE / "bq21_result.json").write_text(json.dumps(res, indent=1))
    print(a_overall, {m: A[f"m={m}"]["verdict"] for m in MS}, b_verdict, c3, flush=True)

if __name__ == "__main__":
    main()
