"""Intervention / controllability layer (C8, round 208): what an intervention can and cannot reach.

The question this layer answers is NOT "how will this patient respond" - slot `mechanistic` is FAILED, the core
loses to a 0-1 parameter rule out of sample (rounds 50, 53, 61, 78, 82, 83, 85). It is the structural question the
core can answer: given where an effector acts, which immune states can be driven to a target and held there, which
cannot be at any strength, and what the irreversible-damage cost of the timing is.

Effector classes (each is WHERE in the six-state core an intervention acts, not a named product):
  cd19_depletion      removal of CD19+ B cells and short-lived plasma cells; the CD19-negative long-lived pool is
                      structurally out of reach (rounds 47, 49: that pool dominates what remains after depletion)
  plasma_targeting    removal that also reaches the long-lived pool (e.g. a BCMA-directed effector)
  activation_block    a multiplier on autoreactive B-cell activation (co-stimulation / type-I-IFN-axis class)
  antibody_clearance  faster removal of circulating autoantibody, with production untouched

Delivery can be CONTINUOUS (effector on from `start`) or GATED: the effector is on only while a measured proxy of
activity is above a threshold, with an actuation delay. A gate is how a conditionally-activated effector is
modelled - a cell therapy with an AND gate, a light- or small-molecule-switched construct, or simply a
treat-to-target clinical rule. The layer models the GATE's control properties (exposure, delay tolerance), not any
photophysics or construct chemistry: strength is a rate, not a dose.

Every number here is simulation at one operating point, with no patient data, so the layer's label is
Hypothetical and it may never headline (registry slot `intervention`, gated). Trivial baselines are reported
beside every result: `untreated` and `continuous_max`.

Research and simulation only. Not clinical or drug-development guidance.
"""
from __future__ import annotations
from dataclasses import dataclass

import numpy as np

from . import core_rln
from .. import registry

HORIZON = 728.0                     # 104 weeks, the horizon the trial layers use
DEFAULT_GRID = np.arange(0.0, HORIZON + 7.0, 7.0)
WINDOW = (364.0, 728.0)             # "reached and held": weeks 52-104
LABEL = ("Hypothetical (simulation, C8 round 208; six-state core, one operating point, no patient data; the core's "
         "predictive slot is FAILED - these are reachability and timing statements, not forecasts)")
CAVEAT = ("Structural statements only: they follow from where an effector acts in the core, and from the core's two "
          "load-bearing commitments (the CD19-negative pool is not depletable; damage is monotone). A statement "
          "changes if those commitments are wrong, not if a parameter moves a little. Strengths are rates in the "
          "model, never doses; simulation at one operating point.")


@dataclass(frozen=True)
class Modality:
    name: str
    acts_on: str
    max_strength: float
    unit: str
    note: str


MODALITIES = {
    "cd19_depletion": Modality("cd19_depletion", "B, Ps (CD19+)", 0.5, "per day",
                               "cannot reach the CD19-negative long-lived pool (structural)"),
    "plasma_targeting": Modality("plasma_targeting", "B, Ps, Pl", 0.5, "per day",
                                 "reaches the long-lived pool as well"),
    "activation_block": Modality("activation_block", "B-cell activation (s_B)", 1.0, "fraction blocked",
                                 "production-side block; leaves existing plasma cells and antibody in place"),
    "antibody_clearance": Modality("antibody_clearance", "autoantibody removal (d_Ab)", 0.5, "per day",
                                   "removes the product, not the producer"),
}


def _effector(name: str, strength: float):
    """(kill_b, kill_pl, block, clear) for a modality at a strength. Exact identities at strength 0."""
    if name == "cd19_depletion":
        return (strength, 0.0, 1.0, 0.0)
    if name == "plasma_targeting":
        return (strength, strength, 1.0, 0.0)
    if name == "activation_block":
        return (0.0, 0.0, 1.0 - min(1.0, strength), 0.0)
    if name == "antibody_clearance":
        return (0.0, 0.0, 1.0, strength)
    raise KeyError(name)


def _params(phi: float = 0.0, params: dict | None = None) -> dict:
    p = core_rln.make_params(phi=phi)
    if params:
        p.update(params)
    return p


def run(name: str, strength: float, tgrid=None, gate: dict | None = None, start: float = 0.0,
        phi: float = 0.0, params: dict | None = None) -> dict:
    """Simulate one intervention. Discrete-time controller: the effector is held constant over each grid step.

    `gate`: {"threshold": a, "delay": d} - effector on over a step only if the activity measured `d` days before
    the step's start exceeded `a`. No gate = continuous from `start`. Deterministic; no random draws.
    """
    if name not in MODALITIES:
        raise KeyError(name)
    tg = np.asarray(DEFAULT_GRID if tgrid is None else tgrid, float)
    p = _params(phi, params)
    thr = None if gate is None else float(gate.get("threshold", 0.0))
    delay = 0.0 if gate is None else float(gate.get("delay", 0.0))
    Y = np.empty((len(tg), 6))
    Y[0] = core_rln.Y0
    on = np.zeros(len(tg))
    for i in range(len(tg) - 1):
        s = 0.0 if tg[i] + 1e-12 < start else float(strength)
        if thr is not None and s > 0.0:
            j = int(np.searchsorted(tg, tg[i] - delay, side="right") - 1)
            if Y[max(j, 0), 4] <= thr:
                s = 0.0
        on[i] = s
        p["u"] = (lambda t, y, p, e=_effector(name, s): e)
        step = core_rln.simulate(p, np.array([tg[i], tg[i + 1]]), rtol=1e-9, atol=1e-11, y0=Y[i])
        Y[i + 1] = step[-1]
    dt = np.diff(tg)
    A = Y[:, 4]
    k = int(np.searchsorted(tg, HORIZON, side="right") - 1)
    return {
        "modality": name, "strength": float(strength), "start_day": float(start),
        "gate": None if gate is None else {"threshold": thr, "delay": delay},
        "tgrid": tg, "states": Y, "on": on,
        "activity_min": float(A.min()), "activity_end": float(A[-1]),
        "activity_auc": float((A[:-1] * dt).sum()),
        "damage_104w": float(Y[k, 5]),
        "autoantibody_104w": float(Y[k, 3]),
        "exposure": float((on[:-1] * dt).sum()),      # effector-time: integral of the applied rate
    }


def untreated(tgrid=None, phi: float = 0.0, params: dict | None = None) -> dict:
    out = run("cd19_depletion", 0.0, tgrid=tgrid, phi=phi, params=params)
    out["modality"] = "untreated"
    return out


def activity_max_in(res: dict, window=WINDOW) -> float:
    tg, A = res["tgrid"], res["states"][:, 4]
    m = (tg >= window[0] - 1e-9) & (tg <= window[1] + 1e-9)
    return float(A[m].max()) if m.any() else float("inf")


def reach(name: str, target: float, window=WINDOW, tgrid=None, n_grid: int = 12, iters: int = 20,
          phi: float = 0.0, params: dict | None = None, mode: str = "relative") -> dict:
    """Smallest strength that holds activity at or below `target` across `window`; None if out of reach.

    `target` is a FRACTION OF THE UNTREATED ARM's activity in the same window (mode "relative", the default), so
    the trivial baseline is built into the question: the untreated arm of this core already falls to about a third
    of the drug-free steady state through background immunosuppression, and a target above that is met by doing
    nothing. mode "absolute" reads `target` on the A* = 1.0 scale instead.
    Monotone in strength (tested), so a grid screen followed by bisection is exact to the stated tolerance.
    """
    mx = MODALITIES[name].max_strength
    a_untreated = activity_max_in(untreated(tgrid=tgrid, phi=phi, params=params), window)
    target_abs = target * a_untreated if mode == "relative" else target
    top = run(name, mx, tgrid=tgrid, phi=phi, params=params)
    a_top = activity_max_in(top, window)
    meta = {"target_mode": mode, "untreated_activity_in_window": round(a_untreated, 4),
            "target_absolute": round(target_abs, 5)}
    if a_top > target_abs:
        return {"modality": name, "target": target, **meta, "window": list(window), "reachable": False,
                "min_strength": None, "activity_max_in_window": round(a_top, 4),
                "best_possible_activity": round(a_top, 4), "max_strength": mx,
                "damage_104w_at_max": round(top["damage_104w"], 5),
                "why": f"at the maximum modelled strength ({mx} {MODALITIES[name].unit}) activity stays at "
                       f"{a_top:.3f} (needed {target_abs:.3f}) across the window; {MODALITIES[name].note}"}
    lo, hi = 0.0, mx
    grid = np.linspace(0.0, mx, n_grid)
    for s in grid:                                     # screen, then bisect the bracket
        r = run(name, float(s), tgrid=tgrid, phi=phi, params=params)
        if activity_max_in(r, window) <= target_abs:
            hi = float(s)
            break
        lo = float(s)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        r = run(name, mid, tgrid=tgrid, phi=phi, params=params)
        if activity_max_in(r, window) <= target_abs:
            hi = mid
        else:
            lo = mid
    best = run(name, hi, tgrid=tgrid, phi=phi, params=params)
    return {"modality": name, "target": target, **meta, "window": list(window), "reachable": True,
            "min_strength": round(hi, 5), "tolerance": round(0.5 * (hi - lo), 6),
            "activity_max_in_window": round(activity_max_in(best, window), 4),
            "damage_104w": round(best["damage_104w"], 5), "exposure": round(best["exposure"], 3),
            "max_strength": mx, "unit": MODALITIES[name].unit}


def timing_cost(name: str, strength: float, starts=(0.0, 91.0, 182.0, 364.0), tgrid=None) -> list:
    """Irreversible damage at 104 weeks as a function of when the same effector starts (damage is monotone)."""
    out = []
    base = untreated(tgrid=tgrid)["damage_104w"]
    for s0 in starts:
        r = run(name, strength, tgrid=tgrid, start=float(s0))
        out.append({"start_day": float(s0), "damage_104w": round(r["damage_104w"], 5),
                    "share_of_untreated_damage": round(r["damage_104w"] / base, 4),
                    "exposure": round(r["exposure"], 2)})
    return out


def gate_study(name: str, strength: float, thresholds=(0.3, 0.5, 0.7), delays=(0.0, 14.0, 28.0, 56.0),
               tgrid=None) -> dict:
    """Gated delivery against the continuous run: exposure saved, damage paid, and tolerance to actuation delay."""
    cont = run(name, strength, tgrid=tgrid)
    rows = []
    for thr in thresholds:
        for d in delays:
            g = run(name, strength, tgrid=tgrid, gate={"threshold": thr, "delay": d})
            rows.append({"threshold": thr, "delay_days": d,
                         "exposure_vs_continuous": round(g["exposure"] / cont["exposure"], 4) if cont["exposure"] else None,
                         "damage_104w": round(g["damage_104w"], 5),
                         "excess_damage_vs_continuous": round(g["damage_104w"] - cont["damage_104w"], 5),
                         "activity_end": round(g["activity_end"], 4)})
    return {"continuous": {"exposure": round(cont["exposure"], 3), "damage_104w": round(cont["damage_104w"], 5),
                           "activity_end": round(cont["activity_end"], 4)},
            "gated": rows}


def report(modalities=tuple(MODALITIES), targets=(0.5, 0.3, 0.1), n_grid: int = 12, tgrid=None) -> dict:
    """The layer's whole output: reachability per modality and target, timing cost, gate study, baselines."""
    base = untreated(tgrid=tgrid)
    mods = {}
    for name in modalities:
        mx = MODALITIES[name].max_strength
        full = run(name, mx, tgrid=tgrid)
        mods[name] = {
            "acts_on": MODALITIES[name].acts_on, "note": MODALITIES[name].note,
            "max_strength": mx, "unit": MODALITIES[name].unit,
            "at_max_strength": {"activity_min": round(full["activity_min"], 4),
                                "activity_end": round(full["activity_end"], 4),
                                "autoantibody_104w": round(full["autoantibody_104w"], 4),
                                "damage_104w": round(full["damage_104w"], 5)},
            "reach": [reach(name, t, tgrid=tgrid, n_grid=n_grid) for t in targets],
        }
    return {
        "layer": {"name": "intervention", "status": registry.status_of("intervention"),
                  "evidence": "Procedural: synthetic checks in tests/test_intervention.py; no patient data"},
        "label": LABEL, "caveat": CAVEAT,
        "horizon_days": HORIZON, "hold_window_days": list(WINDOW),
        "activity_scale": ("targets are fractions of the UNTREATED arm's activity in the hold window (that arm "
                           "already carries background immunosuppression); A* = 1.0 is the drug-free steady state"),
        "modalities": mods,
        "baselines": {
            "untreated": {"activity_end": round(base["activity_end"], 4),
                          "damage_104w": round(base["damage_104w"], 5), "exposure": 0.0},
            "continuous_max": {name: {"damage_104w": round(run(name, MODALITIES[name].max_strength, tgrid=tgrid)["damage_104w"], 5)}
                               for name in modalities},
        },
        "disclaimer": "Research and simulation only. Not clinical or drug-development guidance.",
    }


def text(rep: dict) -> str:
    L = [f"LUMEN intervention layer (slot `intervention`: {rep['layer']['status']}). {rep['label']}", ""]
    L.append(f"{rep['activity_scale']}; the target must be held across days "
             f"{rep['hold_window_days'][0]:.0f}-{rep['hold_window_days'][1]:.0f}.")
    L.append(f"Untreated baseline: activity {rep['baselines']['untreated']['activity_end']}, "
             f"damage at 104 w {rep['baselines']['untreated']['damage_104w']}.")
    for name, m in rep["modalities"].items():
        L.append("")
        L.append(f"{name}  (acts on {m['acts_on']}; max {m['max_strength']} {m['unit']})")
        L.append(f"  at max strength: activity floor {m['at_max_strength']['activity_min']}, "
                 f"autoantibody at 104 w {m['at_max_strength']['autoantibody_104w']}, "
                 f"damage {m['at_max_strength']['damage_104w']}")
        for r in m["reach"]:
            if r["reachable"]:
                L.append(f"  target {r['target']}: reachable at {r['min_strength']} {r['unit']} "
                         f"(+-{r['tolerance']}), damage {r['damage_104w']}")
            else:
                L.append(f"  target {r['target']}: NOT reachable - {r['why']}")
    L += ["", "Caveat: " + rep["caveat"], rep["disclaimer"]]
    return "\n".join(L)


# ---- C12 (round 229): gate check under a declared damage form and readout delay (exposes G6-G10, no new claims) ----
GATE_FS = (0.2, 0.5, 0.8, 1.0, 1.5, 3.0)        # gate thresholds as multiples of the untreated activity floor (G5-G10)
_CAL_TOL, _CAL_LO, _CAL_HI, _CAL_IT = 0.01, 1e-3, 1e6, 60    # as experiments/g6-damage-form/run_g6.calibrate


def _calibrate(p: dict, d_target: float):
    import math
    def d(scale):
        return untreated(params=dict(p, dmg_scale=scale))["damage_104w"]
    lo, hi = math.log(_CAL_LO), math.log(_CAL_HI)
    if d(math.exp(hi)) < d_target * (1 - _CAL_TOL) or d(math.exp(lo)) > d_target * (1 + _CAL_TOL):
        return None
    for _ in range(_CAL_IT):
        mid = 0.5 * (lo + hi)
        v = d(math.exp(mid))
        if abs(v / d_target - 1) <= _CAL_TOL:
            return math.exp(mid)
        lo, hi = (mid, hi) if v < d_target else (lo, mid)
    return None


def gate_check(name: str, strength: float, damage_form: str = "linear", ac_mult: float = 1.0, delay: float = 0.0,
               params: dict | None = None) -> dict:
    """R4 gate study (G5-G10 definition) for one effector class on one parameter set (default: reference core).
    Non-linear damage forms are calibrated so untreated 104-week damage matches the linear form within 1%."""
    if damage_form not in ("linear", "threshold", "convex"):
        raise ValueError(f"unknown damage_form {damage_form!r}; use linear, threshold or convex")
    p = dict(params or {})
    base = untreated(params=p or None)
    d0, floor = base["damage_104w"], base["activity_end"]
    scale = 1.0
    if damage_form != "linear":
        q = dict(p, dmg_form=damage_form)
        if damage_form == "threshold":
            q["dmg_Ac"] = ac_mult * floor
        scale = _calibrate(q, d0)
        if scale is None:
            return {"calibrated": False, "damage_form": damage_form}
        p = dict(q, dmg_scale=scale)
    cont = run(name, strength, params=p or None)
    gates = []
    for f in GATE_FS:
        g = run(name, strength, params=p or None, gate={"threshold": f * floor, "delay": delay})
        gates.append({"f": f, "exposure_ratio": g["exposure"] / cont["exposure"],
                      "damage_ratio": g["damage_104w"] / cont["damage_104w"]})
    pays = [x for x in gates if x["damage_ratio"] <= 1.25 and x["exposure_ratio"] <= 0.90]
    return {"calibrated": True, "modality": name, "strength": strength, "damage_form": damage_form,
            "ac_mult": ac_mult if damage_form == "threshold" else None, "delay_days": delay, "dmg_scale": scale,
            "floor": floor, "gates": gates, "R4_holds": not pays,
            "label": "Hypothetical (simulation on the reference parameter set; damage form declared, not fitted)",
            "see": "G6 (r218), G8 (r222), G9 (r224), G10 (r227): docs/RESEARCH-LEDGER.md, gated delivery row"}


def gate_check_text(r: dict) -> str:
    if not r.get("calibrated"):
        return f"damage form {r['damage_form']}: could not be calibrated on this parameter set"
    lines = [f"Gate check - {r['label']}",
             f"{r['modality']} at {r['strength']}, damage form {r['damage_form']}"
             + (f" (threshold {r['ac_mult']}x the untreated floor {r['floor']:.3f})" if r['ac_mult'] else "")
             + f", readout delay {r['delay_days']:g} d",
             "  gate threshold (x floor)  exposure vs continuous  damage vs continuous"]
    for g in r["gates"]:
        lines.append(f"  {g['f']:>22}  {g['exposure_ratio']:>22.2f}  {g['damage_ratio']:>20.2f}")
    lines.append("R4 holds (no gate saves >= 10% exposure within 1.25x damage): " + str(r["R4_holds"])
                 + ("  -> gating does not pay here" if r["R4_holds"] else "  -> gating pays here"))
    lines.append(f"See {r['see']}. Research and simulation only. Not clinical or drug-development guidance.")
    return "\n".join(lines)
