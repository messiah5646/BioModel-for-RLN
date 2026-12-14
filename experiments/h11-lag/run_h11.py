"""H-11 pre-check (PREREG-H11, fc6a98c): proteinuria repair lag -> BQ2 trial n. Committed before running; run >= 1 h after.
Reuses run_bq2 model pieces; adds lagged proteinuria Q: dQ/dt = (UPCR_instant - Q)/tau. Hypothetical (simulation).
"""
import json, math, pathlib, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.integrate import solve_ivp
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "bq2-regimen"))
import run_bq2 as b   # noqa: E402

BEST = {"linear": "plasma_targeting+antibody_clearance", "threshold1x": "antibody_clearance@80"}
TAUS = (0.0, 30.0, 90.0, 180.0)


def q_ratio(p, y0, segs, tau, local_hit=0.0):
    """Q(364)/Q(0) for UPCR lagged by tau (tau 0 = instantaneous, as BQ2)."""
    p = dict(p, local_hit=local_hit)
    u0 = b.upcr(np.array(y0), p, 0.0)
    y = list(y0) + [u0]
    bounds = sorted({0.0, 364.0} | {s[0] for s in segs if s[0] < 364} | ({b.HIT_DAYS} if local_hit else set()))
    bounds = [t for t in bounds if t <= 364.0] + ([364.0] if 364.0 not in bounds else [])
    bounds = sorted(set(bounds))

    def rhs(t, z, pp):
        d = b.rhs(t, z[:7], pp)
        dq = 0.0 if tau == 0 else (b.upcr(np.array(z[:7]), pp, t) - z[7]) / tau
        return d + [dq]
    for t0, t1 in zip(bounds[:-1], bounds[1:]):
        parts = next((s[2] for s in segs if s[0] <= t0 < s[1]), [])
        e = b.eff(parts)
        p["u"] = (lambda t, yy, pp, e=e: e)
        y = solve_ivp(rhs, (t0, t1), y, args=(p,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
    q = b.upcr(np.array(y[:7]), p, 364.0) if tau == 0 else y[7]
    return float(q / u0)


def one(args):
    i, p_set, typ, form = args
    p, y0 = b.typed(p_set, typ)
    if form == "threshold1x":
        base = b.simulate(p, y0, [(0.0, b.H, [])])
        pp = dict(p); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(b.rhs, (0, b.H), list(y0), args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        p = dict(p, dmg_form="threshold", dmg_Ac=float(yH[4] + (b.LOOP["w"] * yH[6] if p["loop"] else 0.0)))
        sc = b.calibrate(p, y0, base["damage_104w"])
        if sc is None:
            return None
        p["dmg_scale"] = sc
    reg = b.REG[BEST[form]]
    out = {"set": i, "type": typ, "form": form}
    for tau in TAUS:
        out[f"soc|{tau:g}"] = q_ratio(p, y0, [(0.0, b.H, [])], tau)
        out[f"reg|{tau:g}"] = q_ratio(p, y0, reg, tau)
        out[f"hit|{tau:g}"] = q_ratio(p, y0, reg, tau, local_hit=b.HIT if typ == "S4" else 0.0)
    return out


def n_arm(p1, p0):
    if abs(p1 - p0) < 1e-9:
        return None
    return math.ceil((1.959964 + 0.841621) ** 2 * (p1 * (1 - p1) + p0 * (1 - p0)) / (p1 - p0) ** 2)


def main():
    rng = np.random.default_rng(b.g5.SEED)
    sets = [b.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, t, f) for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS]
    with ProcessPoolExecutor() as ex:
        rows = [r for r in ex.map(one, jobs, chunksize=2) if r]
    # control: tau 0 must equal BQ2 responder counts
    bq2 = json.loads((ROOT / "experiments/bq2-regimen/bq2_result.json").read_text())
    ctl = {}
    for form in b.FORMS:
        for typ in b.TYPES:
            ref = sum(r["reg"][BEST[form]]["upcr_ratio_52w"] <= 0.5 for r in bq2["rows"] if r["calibrated"] and r["form"] == form and r["type"] == typ)
            mine = sum(r[f"reg|0"] <= 0.5 for r in rows if r["form"] == form and r["type"] == typ)
            ctl[f"{form}|{typ}"] = (ref, mine)
    summ = {}
    for form in b.FORMS:
        for tau in TAUS:
            R = [r for r in rows if r["form"] == form]
            fr = lambda k, types: sum(r[f"{k}|{tau:g}"] <= 0.5 for r in R if r["type"] in types) / sum(r["type"] in types for r in R)
            mix = ("S1", "S4", "S5")
            p1, p0 = fr("reg", mix), fr("soc", mix)
            h1, h0 = fr("hit", ("S4",)), fr("soc", ("S4",))
            summ[f"{form}|tau{tau:g}"] = {"mixed": {"arm": round(p1, 3), "soc": round(p0, 3), "n": n_arm(p1, p0)},
                                          "S4_hit": {"arm": round(h1, 3), "soc": round(h0, 3), "n": n_arm(h1, h0)},
                                          "per_type_arm": {t: round(fr("reg", (t,)), 3) for t in mix}}
    out = {"label": "Hypothetical (simulation)", "control_tau0_vs_bq2": ctl,
           "control_ok": all(a == c for a, c in ctl.values()), "summary": summ}
    pathlib.Path(__file__).with_name("h11_result.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
