"""G5 (round 213): parameter robustness of the round-208 controllability statements. SIMULATION ONLY.
Pre-registered in PREREG-G5.md (same commit). Run >= 1 h after that push (rule 12b). Result write-once.
"""
from __future__ import annotations
import pathlib, sys, math
import numpy as np
from scipy import stats
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lumen.layers import intervention as iv, core_rln
from lumen import provenance

OUT = pathlib.Path(__file__).with_name("g5_result.json")
SEED, NSETS = 20261207, 64
LOGU = ("d_B", "d_Ps", "d_Pl", "d_Ab", "k_clear", "k_dam", "k_tox", "tau_s")
FS = (0.2, 0.5, 0.8, 1.0, 1.5, 3.0)


def draw(rng, ref=False):
    b = core_rln.make_params()
    v = {k: b[k] for k in LOGU}
    share, s_inf = 0.6, b["s_inf"]
    if not ref:
        for k in LOGU:
            v[k] = b[k] * math.exp(rng.uniform(math.log(0.5), math.log(2.0)))
        share, s_inf = rng.uniform(0.3, 0.9), rng.uniform(0.15, 0.5)
    p = dict(v)
    p.update(s_B=v["d_B"], f_s=v["d_Ps"], f_l=v["d_Pl"], g_s=(1 - share) * v["d_Ab"], g_l=share * v["d_Ab"],
             k_a=v["k_clear"], s_inf=s_inf)
    return p, {**v, "long_lived_share": share, "s_inf": s_inf}


def evaluate(p):
    base = iv.untreated(params=p)
    d0 = base["damage_104w"]
    r1 = {m: iv.reach(m, 0.1, params=p, n_grid=8, iters=14) for m in ("cd19_depletion", "plasma_targeting")}
    c, pl = r1["cd19_depletion"], r1["plasma_targeting"]
    if pl["reachable"] and not c["reachable"]:
        ratio = float("inf")
    elif pl["reachable"] and c["reachable"]:
        ratio = c["min_strength"] / pl["min_strength"]
    else:
        ratio = 0.0
    losses = {}
    for m, mod in iv.MODALITIES.items():
        early = 1 - iv.run(m, mod.max_strength, params=p)["damage_104w"] / d0
        late = 1 - iv.run(m, mod.max_strength, params=p, start=364.0)["damage_104w"] / d0
        losses[m] = 1 - late / early if early > 0 else float("nan")
    cont = iv.run("cd19_depletion", 0.2, params=p)
    floor = base["activity_end"]
    gates = []
    for f in FS:
        g = iv.run("cd19_depletion", 0.2, params=p, gate={"threshold": f * floor, "delay": 0.0})
        gates.append({"f": f, "exposure_ratio": g["exposure"] / cont["exposure"],
                      "damage_ratio": g["damage_104w"] / cont["damage_104w"]})
    r4_counter = [x for x in gates if x["damage_ratio"] <= 1.25 and x["exposure_ratio"] <= 0.90]
    return {"R1_ratio": ratio, "R1_holds": ratio > 1, "R1_several_fold": ratio >= 2,
            "R3_losses": losses, "R3_holds": all(l >= 1 / 3 for l in losses.values()),
            "R4_gates": gates, "R4_holds": not r4_counter,
            "R4_best_excess": min(x["damage_ratio"] for x in gates if x["exposure_ratio"] <= 0.90)
            if any(x["exposure_ratio"] <= 0.90 for x in gates) else None,
            "untreated_damage": d0, "untreated_activity_end": floor}


def main():
    rng = np.random.default_rng(SEED)
    sets = []
    for i in range(NSETS):
        p, v = draw(rng, ref=(i == 0))
        try:
            e = evaluate(p)
            e["ok"] = True
        except Exception as ex:   # counts as "does not hold" (PREREG s7)
            e = {"ok": False, "error": str(ex)[:200], "R1_holds": False, "R1_several_fold": False,
                 "R3_holds": False, "R4_holds": False}
        sets.append({"set": i, "params": v, **e})
        print(i, e.get("R1_ratio"), e["R1_holds"], e["R3_holds"], e["R4_holds"], flush=True)
    ctrl = sets[0]
    valid = ctrl["ok"] and abs(ctrl["R1_ratio"] - 5.73) <= 0.1 and ctrl["R3_holds"] and ctrl["R4_holds"]
    share = {k: sum(s[k] for s in sets) / NSETS for k in ("R1_holds", "R1_several_fold", "R3_holds", "R4_holds")}

    def verdict(x):
        return "robust" if x >= 0.90 else ("holds in %.0f%% of sets" % (100 * x) if x >= 0.50 else "operating-point only")
    sep = {}
    ok = [s for s in sets if s["ok"]]
    for k in list(LOGU) + ["long_lived_share", "s_inf"]:
        for stmt in ("R1_holds", "R3_holds", "R4_holds"):
            y = [float(s[stmt]) for s in ok]
            if len(set(y)) > 1:
                sep[f"{stmt}~{k}"] = float(stats.spearmanr([s["params"][k] for s in ok], y)[0])
    rep = {"what": "G5: parameter robustness of round-208 statements (simulation only)", "prereg": "PREREG-G5.md",
           "positive_control_valid": bool(valid), "n_sets": NSETS, "share_holding": share,
           "verdicts": {k: verdict(v) for k, v in share.items()} if valid else "INVALID (positive control failed)",
           "separation_spearman": sep, "sets": sets, "label": "Hypothetical (simulation); Count: sets"}
    provenance.write_once(OUT, provenance.stamp(rep, prereg="experiments/g5-robust/PREREG-G5.md"))
    print(share, rep["verdicts"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
