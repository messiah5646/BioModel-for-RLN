"""BQ2 parts A-C (round 242): regimen search per refractory type + trial size. SIMULATION ONLY (Hypothetical).
Pre-registered in PREREG-BQ2.md (f7b1084, 08:45:52 UTC); this script committed before any regimen is run (rule 12b).

Model: six-state core (lumen.layers.core_rln.rhs for B, Ps, Pl, Ab, A) + the C13 kidney-local state L (S4 only).
Damage: core expression with activity A replaced by the kidney drive (A + w*L); identical to the core when L is absent.
Effector u(t) piecewise constant (switch at day 90 for sequences), solved in segments with solve_ivp (LSODA).

Operational choices fixed here, before any output (PREREG left them open):
- Types on top of each G5 set: S1 g_s=0.1*d_Ab, g_l=0.9*d_Ab; S5 s_B=2*d_B and start at 2x steady state; S4 loop on, L0 = high
  root of the loop at A=1 (C13 LOOP).
- threshold1x: dmg_Ac = untreated kidney drive at day 728; dmg_scale calibrated (bisection) so untreated damage_104w equals the
  linear form's, per set and type (G6 rule). Sets that do not calibrate are dropped and counted.
- "Non-dominated" ranking: a regimen is eligible for a type x form if it is non-dominated (damage, exposure) in >= 32/64 sets;
  eligible regimens are ranked by median damage ratio. Exposure = sum of strength x days on.
- Robust = top 3 for S1, S4, S5 under both forms, among the 30 regimens common to all types. S4 + local-hit variants reported
  separately (type-specific by construction).
- Part C: responder = UPCR(364)/UPCR(0) <= 0.5. Deviation recorded: the PREREG's absolute arm (<= 0.7 g/g-equivalent) is not
  definable in the core's dimensionless UPCR, so only the relative arm is used.
  Standard care = no effector (background suppression only). n per arm: normal approximation, alpha 0.05 two-sided, power 0.8.
"""
from __future__ import annotations
import itertools, json, math, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "experiments" / "g5-robust"))
from lumen.layers import core_rln as c, intervention as iv   # noqa: E402
import run_g5 as g5                                            # noqa: E402

OUT = pathlib.Path(__file__).with_name("bq2_result.json")
LOOP = dict(k_in=0.01, r=0.06, K=1.0, d_L=0.02, w=1.0)
CLASSES = ("cd19_depletion", "plasma_targeting", "activation_block", "antibody_clearance")
MAXS = {"cd19_depletion": 0.5, "plasma_targeting": 0.5, "activation_block": 1.0, "antibody_clearance": 0.5}
H, SWITCH, HIT_DAYS, HIT = 728.0, 90.0, 90.0, 2.0
TYPES = ("S1", "S4", "S5")
FORMS = ("linear", "threshold1x")


def regimens():
    R = {}
    for m in CLASSES:
        for f in (0.2, 0.4, 0.8):
            R[f"{m}@{int(f*100)}"] = [(0.0, H, [(m, f * MAXS[m])])]
    for a, b in itertools.combinations(CLASSES, 2):
        R[f"{a}+{b}"] = [(0.0, H, [(a, 0.4 * MAXS[a]), (b, 0.4 * MAXS[b])])]
    for a, b in itertools.permutations(CLASSES, 2):
        R[f"{a}>{b}"] = [(0.0, SWITCH, [(a, 0.4 * MAXS[a])]), (SWITCH, H, [(b, 0.4 * MAXS[b])])]
    return R


REG = regimens()


def eff(parts):
    kb, kp, bl, cl = 0.0, 0.0, 1.0, 0.0
    for n, s in parts:
        a, b, cc, d = iv._effector(n, s)
        kb += a; kp += b; bl *= cc; cl += d
    return (kb, kp, bl, cl)


def L_high():
    lp = LOOP
    f = lambda L: lp["k_in"] + lp["r"] * L * L / (lp["K"] ** 2 + L * L) - lp["d_L"] * L
    lo, hi = 2.0, 4.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return 0.5 * (lo + hi)


def typed(p_set, typ):
    p = c.make_params(); p.update(p_set)
    p["loop"] = None; y0 = list(c.Y0) + [0.0]
    if typ == "S1":
        p.update(g_s=0.1 * p["d_Ab"], g_l=0.9 * p["d_Ab"])
    elif typ == "S5":
        p.update(s_B=2.0 * p["d_B"]); y0 = [2.0, 2.0, 2.0, 2.0, 2.0, 0.0, 0.0]
    elif typ == "S4":
        p["loop"] = dict(LOOP); y0[6] = L_high()
    return p, y0


def rhs(t, y, p):
    core = y[:6]; L = y[6]
    d = c.rhs(t, core, p)
    A = core[4]; D = core[5]
    lp = p["loop"]
    drive = A + (lp["w"] * L if lp else 0.0)
    N = 1.0 - min(max(D, 0.0), 0.95)
    form = p.get("dmg_form", "linear")
    g = drive if form == "linear" else max(drive - p["dmg_Ac"], 0.0)
    sc = 1.0 if form == "linear" else p.get("dmg_scale", 1.0)
    d[5] = (sc * (p["k_dam"] * g + p["k_tox"] * p["p0"] * g * N * c._leak(t, p)) + p["k_prog"]) * N
    if lp:
        hit = p.get("local_hit", 0.0) if t <= HIT_DAYS else 0.0
        dL = lp["k_in"] * A + lp["r"] * L * L / (lp["K"] ** 2 + L * L) - lp["d_L"] * (1.0 + hit) * L
    else:
        dL = 0.0
    return list(d) + [dL]


def upcr(y, p, t):
    lp = p["loop"]
    drive = y[4] + (lp["w"] * y[6] if lp else 0.0)
    return p["p0"] * drive * (1.0 - min(max(y[5], 0.0), 0.95)) * c._leak(t, p)


def simulate(p, y0, segs, local_hit=0.0):
    """segs: [(t0, t1, parts)]; returns y at 364 and 728 plus exposure."""
    p = dict(p, local_hit=local_hit)
    y = np.array(y0, float); out = {}; expo = 0.0
    bounds = sorted({0.0, 364.0, H} | {s[0] for s in segs} | {s[1] for s in segs})
    for t0, t1 in zip(bounds[:-1], bounds[1:]):
        parts = next((s[2] for s in segs if s[0] <= t0 < s[1]), [])
        e = eff(parts)
        expo += sum(st for _, st in parts) * (t1 - t0)
        p["u"] = (lambda t, yy, pp, e=e: e)
        if HIT_DAYS > t0 and HIT_DAYS < t1 and local_hit:
            mids = [t0, HIT_DAYS, t1]
        else:
            mids = [t0, t1]
        for a, b in zip(mids[:-1], mids[1:]):
            y = solve_ivp(rhs, (a, b), y, args=(p,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        out[t1] = y.copy()
    return {"damage_104w": float(out[H][5]), "upcr_ratio_52w": float(upcr(out[364.0], p, 364.0) / upcr(np.array(y0), p, 0.0)),
            "ab_104w": float(out[H][3]), "exposure": expo}


def calibrate(p, y0, target):
    def d(sc):
        return simulate(dict(p, dmg_scale=sc), y0, [(0.0, H, [])])["damage_104w"]
    lo, hi = math.log(1e-3), math.log(1e6)
    if d(math.exp(hi)) < target * 0.99 or d(math.exp(lo)) > target * 1.01:
        return None
    for _ in range(60):
        m = 0.5 * (lo + hi); v = d(math.exp(m))
        if abs(v / target - 1) <= 0.01:
            return math.exp(m)
        lo, hi = (m, hi) if v < target else (lo, m)
    return None


def one(args):
    i, p_set, typ, form = args
    p, y0 = typed(p_set, typ)
    base = simulate(p, y0, [(0.0, H, [])])
    if form == "threshold1x":
        # untreated drive at day 728
        pp = dict(p); y = np.array(y0, float); pp["u"] = (lambda t, yy, q: (0.0, 0.0, 1.0, 0.0))
        yH = solve_ivp(rhs, (0, H), y, args=(pp,), method="LSODA", rtol=1e-8, atol=1e-10).y[:, -1]
        Ac = yH[4] + (LOOP["w"] * yH[6] if p["loop"] else 0.0)
        p = dict(p, dmg_form="threshold", dmg_Ac=float(Ac))
        sc = calibrate(p, y0, base["damage_104w"])
        if sc is None:
            return {"set": i, "type": typ, "form": form, "calibrated": False}
        p["dmg_scale"] = sc
        base = simulate(p, y0, [(0.0, H, [])])
    res = {"set": i, "type": typ, "form": form, "calibrated": True, "untreated": base, "reg": {}}
    for name, segs in REG.items():
        res["reg"][name] = simulate(p, y0, segs)
        if typ == "S4":
            res["reg"][name + "|hit"] = simulate(p, y0, segs, local_hit=HIT)
    if typ == "S4":
        res["reg"]["none|hit"] = simulate(p, y0, [(0.0, H, [])], local_hit=HIT)
    return res


def controls():
    """(1) S1/S5-free path: typed 'none' with linear form reproduces core simulate damage within 1e-6 relative.
    (2) zero-strength regimen equals untreated."""
    p, y0 = typed({}, "ref")
    mine = simulate(p, y0, [(0.0, H, [])])["damage_104w"]
    pp = dict(p); pp["u"] = (lambda t, y, q: (0.0, 0.0, 1.0, 0.0))
    ref = float(c.simulate(pp, np.array([0.0, H]), rtol=1e-9, atol=1e-11)[-1][5])
    zero = simulate(p, y0, [(0.0, H, [("cd19_depletion", 0.0)])])["damage_104w"]
    return {"core_match_rel": abs(mine / ref - 1), "zero_match": abs(zero - mine),
            "valid": abs(mine / ref - 1) < 1e-4 and abs(zero - mine) < 1e-12}


def main(n_sets=64, workers=None):
    rng = np.random.default_rng(g5.SEED)                       # the same 64 sets as G5 / G12
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(n_sets)]
    ctl = controls(); print("controls", ctl, flush=True)
    if not ctl["valid"]:
        raise SystemExit("controls failed")
    jobs = [(i, s, t, f) for i, s in enumerate(sets) for t in TYPES for f in FORMS]
    with ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    OUT.write_text(json.dumps({"label": "Hypothetical (simulation; Count: parameter sets, not patients)", "controls": ctl,
                               "n_sets": n_sets, "regimens": list(REG), "rows": rows}))
    print("wrote", OUT, len(rows), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 64)
