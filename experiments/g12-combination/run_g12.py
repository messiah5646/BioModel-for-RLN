"""G12 (round 236): Bliss synergy / antagonism of effector-class pairs on the six-state core. SIMULATION ONLY.
Pre-registered in PREREG-G12.md (54a0c39, 05:54:40 UTC); run >= 1 h later (rule 12b). Result write-once.
"""
from __future__ import annotations
import pathlib, sys, itertools
from concurrent.futures import ProcessPoolExecutor
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "experiments" / "g5-robust"))
from lumen.layers import intervention as iv, core_rln   # noqa: E402
from lumen import provenance                           # noqa: E402
import run_g5 as g5                                     # noqa: E402

OUT = pathlib.Path(__file__).with_name("g12_result.json")
STR = {"cd19_depletion": 0.2, "plasma_targeting": 0.2, "activation_block": 0.4, "antibody_clearance": 0.2}
PAIRS = list(itertools.combinations(STR, 2))
MARGIN, MAJ = 0.02, 48
READS = ("damage_104w", "autoantibody_104w", "activity_auc")


def combo_eff(parts):
    """parts: [(name, strength)]. kill_b, kill_pl and clear add; block multiplies."""
    kb, kp, bl, cl = 0.0, 0.0, 1.0, 0.0
    for n, s in parts:
        a, b, c, d = iv._effector(n, s)
        kb += a; kp += b; bl *= c; cl += d
    return (kb, kp, bl, cl)


def run_combo(parts, params):
    """Continuous, ungated, from day 0: the same stepping as intervention.run."""
    tg = np.asarray(iv.DEFAULT_GRID, float)
    p = iv._params(0.0, params)
    e = combo_eff(parts)
    Y = np.empty((len(tg), 6)); Y[0] = core_rln.Y0
    for i in range(len(tg) - 1):
        p["u"] = (lambda t, y, p, e=e: e)
        Y[i + 1] = core_rln.simulate(p, np.array([tg[i], tg[i + 1]]), rtol=1e-9, atol=1e-11, y0=Y[i])[-1]
    dt = np.diff(tg); A = Y[:, 4]
    k = int(np.searchsorted(tg, iv.HORIZON, side="right") - 1)
    return {"damage_104w": float(Y[k, 5]), "autoantibody_104w": float(Y[k, 3]), "activity_auc": float((A[:-1] * dt).sum())}


def eff(x, x0):
    return {r: 1.0 - x[r] / x0[r] for r in READS}


def one_set(args):
    i, p, form = args
    q = dict(p)
    if form == "threshold1x":
        base = iv.untreated(params=p)
        q = dict(p, dmg_form="threshold", dmg_Ac=1.0 * base["activity_end"])
        sc = iv._calibrate(q, base["damage_104w"])
        if sc is None:
            return {"set": i, "calibrated": False}
        q["dmg_scale"] = sc
    x0 = run_combo([], q)
    single = {m: eff(run_combo([(m, s)], q), x0) for m, s in STR.items()}
    out = {"set": i, "calibrated": True, "pairs": {}}
    for a, b in PAIRS:
        ea, eb = single[a], single[b]
        eab = eff(run_combo([(a, STR[a]), (b, STR[b])], q), x0)
        rec = {}
        for r in READS:
            bliss = ea[r] + eb[r] - ea[r] * eb[r]
            cls = "syn" if eab[r] > bliss + MARGIN else ("ant" if eab[r] < bliss - MARGIN else "add")
            rec[r] = {"E_a": ea[r], "E_b": eb[r], "E_ab": eab[r], "bliss": bliss, "class": cls,
                      "beats_best_single": eab[r] > max(ea[r], eb[r])}
        out["pairs"][f"{a}+{b}"] = rec
    return out


def controls(p0):
    single = iv.run("cd19_depletion", 0.2, params=p0)["damage_104w"]
    neg = run_combo([("cd19_depletion", 0.2), ("plasma_targeting", 0.0)], p0)["damage_104w"]
    two = run_combo([("cd19_depletion", 0.1), ("cd19_depletion", 0.1)], p0)["damage_104w"]
    return {"negative_abs_diff": abs(neg - single), "combinator_abs_diff": abs(two - single),
            "valid": abs(neg - single) <= 1e-9 and abs(two - single) <= 1e-9}


def summarise(rows):
    ok = [r for r in rows if r["calibrated"]]
    s = {"n_sets": len(ok)}
    for a, b in PAIRS:
        k = f"{a}+{b}"; d = {}
        for r in READS:
            cl = [x["pairs"][k][r]["class"] for x in ok]
            n = {c: cl.count(c) for c in ("syn", "add", "ant")}
            verdict = "synergistic" if n["syn"] >= MAJ else ("antagonistic" if n["ant"] >= MAJ else "additive or mixed")
            ex = np.array([x["pairs"][k][r]["E_ab"] - x["pairs"][k][r]["bliss"] for x in ok])
            d[r] = {"counts": n, "verdict": verdict, "median_excess_over_bliss": float(np.median(ex)),
                    "beats_best_single": int(sum(x["pairs"][k][r]["beats_best_single"] for x in ok))}
        s[k] = d
    return s


def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(g5.NSETS)]
    ctl = controls(sets[0])
    rep = {"what": "G12 combination synergy (Bliss, margin 0.02, verdict at >= 48/64 sets)", "strengths": STR,
           "controls": ctl, "label": "Hypothetical (simulation; damage forms declared, not fitted)"}
    if ctl["valid"]:
        for form in ("linear", "threshold1x"):
            with ProcessPoolExecutor(4) as ex:
                rows = list(ex.map(one_set, [(i, p, form) for i, p in enumerate(sets)]))
            rep[form] = {"summary": summarise(rows), "per_set": rows}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g12-combination/PREREG-G12.md"))
    print(OUT)


if __name__ == "__main__":
    main()
