"""C13 (round 237, rule 9b + Part 0.13 s12 'build mathematical representation'): a standalone sketch of registry H-04
(kidney-local inflammatory loop, C9 S4) beside the six-state core, used ONLY to derive which observable pattern would tell
S4 apart from S1 (plasma-cell reservoir) and S5 (severity tail). Not added to lumen/ (round-79 stop rule: no new terms
in pursuit of prediction). Procedural / Hypothetical: declared parameters, nothing fitted, no patient data.

Extra state L (local kidney inflammation, dimensionless): dL/dt = k_in*A + r*L^2/(K^2+L^2) - d_L*L  (bistable for r > 2*d_L*K).
Damage drive and proteinuria use (A + w*L); serology (Ab) is untouched by L.
"""
from __future__ import annotations
import json, pathlib, sys
import numpy as np
from scipy.integrate import solve_ivp
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lumen.layers import core_rln as c   # noqa: E402

LOOP = dict(k_in=0.01, r=0.06, K=1.0, d_L=0.02, w=1.0)


def rhs(t, y, p):
    *core, L = y
    kill_b, kill_pl = p.get("eff", (0.0, 0.0))
    p2 = dict(p, u=lambda t, yy, pp: (kill_b, kill_pl, 1.0, 0.0))
    d = c.rhs(t, core, p2)
    A, D = core[4], core[5]
    N = 1.0 - min(max(D, 0.0), 0.95)
    lp = p["loop"]
    if lp is not None:
        drive = A + lp["w"] * L
        d[5] = (p["k_dam"] * drive + p["k_tox"] * p["p0"] * drive * N) * N   # linear damage form, loop-augmented
        hit = p.get("local_hit", 0.0) if t <= p.get("hit_days", 90.0) else 0.0
        dL = lp["k_in"] * A + lp["r"] * L * L / (lp["K"] ** 2 + L * L) - lp["d_L"] * (1.0 + hit) * L
    else:
        dL = 0.0
    return list(d) + [dL]


def upcr(y, p):
    A, D, L = y[4], y[5], y[6]
    N = 1.0 - np.clip(D, 0.0, 0.95)
    w = p["loop"]["w"] if p["loop"] is not None else 0.0
    return p["p0"] * (A + w * L) * N


def scenario(name):
    p = c.make_params()
    p["loop"] = None
    L0 = 0.0
    if name == "S1_reservoir":          # most antibody from long-lived CD19- plasma cells
        p.update(g_s=0.1 * p["d_Ab"], g_l=0.9 * p["d_Ab"])
    elif name == "S5_severity":         # same structure, twice the B-cell drive: every state at 2x (still a steady state)
        p.update(s_B=2.0 * p["d_B"])
    elif name == "S4_local_loop":       # loop on its high branch at baseline
        p["loop"] = dict(LOOP); L0 = 2.5
    return p, L0


def run(name, eff, days=364.0, local_hit=0.0):
    p, L0 = scenario(name)
    p["eff"] = eff
    p["local_hit"] = local_hit
    base = list(c.Y0)
    if name == "S5_severity":
        base = [2.0, 2.0, 2.0, 2.0, 2.0, 0.0]
    y0 = base + [L0]
    tg = np.array([0.0, days])
    sol = solve_ivp(rhs, (0, days), y0, args=(p,), t_eval=tg, method="LSODA", rtol=1e-8, atol=1e-10)
    y_0, y_1 = sol.y[:, 0], sol.y[:, -1]
    return {"ab_ratio": float(y_1[3] / y_0[3]), "upcr_ratio": float(upcr(y_1, p) / upcr(y_0, p)),
            "L_end": float(y_1[6]), "damage_52w": float(y_1[5])}


def main():
    effs = {"none": (0.0, 0.0), "cd19_depletion_max": (0.5, 0.0), "plasma_targeting_max": (0.5, 0.5)}
    out = {"label": "Procedural / Hypothetical: declared parameters, nothing fitted; signatures only", "loop": LOOP,
           "results": {s: {e: run(s, v) for e, v in effs.items()} for s in ("S1_reservoir", "S4_local_loop", "S5_severity")}}
    for s, d in out["results"].items():
        for e, r in d.items():
            r["discordance"] = r["upcr_ratio"] - r["ab_ratio"]   # > 0: proteinuria falls less than serology
    # Alternative stable states (s9): a transient (90-day) kidney-local hit, alone or after plasma targeting, at rising strength.
    out["local_hit_90d"] = {f"{h:g}": {"alone": run("S4_local_loop", (0.0, 0.0), local_hit=h),
                                        "with_plasma_targeting": run("S4_local_loop", (0.5, 0.5), local_hit=h)}
                            for h in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0)}
    pathlib.Path(__file__).with_name("c13_signatures.json").write_text(json.dumps(out, indent=1))
    for s, d in out["results"].items():
        print(s, {e: (round(r["ab_ratio"], 2), round(r["upcr_ratio"], 2), round(r["L_end"], 2)) for e, r in d.items()})
    for h, d in out["local_hit_90d"].items():
        print("hit", h, {k: (round(v["L_end"], 2), round(v["upcr_ratio"], 2)) for k, v in d.items()})


if __name__ == "__main__":
    main()
