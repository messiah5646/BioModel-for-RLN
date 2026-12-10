"""Toxicity / exposure-harm readout for the intervention layer (C10, round 212).

Round 208 (R4) found that an activity-gated effector looks strictly worse than continuous delivery because the core
represents benefit (activity, damage) but no cost of exposure. This module adds that cost as a READOUT computed from
the effector trace `on` of an `intervention.run` result. It never feeds back into the six-state core, so the core and
every round-208 number stay bit-identical.

Hypothetical. The forms and parameters are declared assumptions, not fitted to any data. They are sourced only for
their SHAPE (that harm grows with cumulative exposure, and that a reversible immune-suppression load recovers over
months), never for their size. No combined benefit-harm score is computed: exposure, harm and damage are reported
side by side, and weighing them is outside what this model can say.
"""
from __future__ import annotations
import copy, math

import numpy as np

from . import intervention as iv

FORMS = ("cumulative", "reversible")
K_DEFAULT = 1.0          # harm per unit of normalised exposure (s / s_max per day); same for every class (neutral)
TAU_REC_DEFAULT = 180.0  # days; recovery time constant of the reversible load (order of B-lineage recovery, months)

LABEL = ("Hypothetical (simulation, C10 round 212; harm is a declared assumption, not fitted, and does not feed back "
         "into the core). Equal class coefficient: class differences not detected in 51 lupus RCTs (BQ24 round 358: "
         "any SAE p 0.052, serious infection p 0.42; n 20,130)")
ASSUMPTION = (
    "Declared assumption, not fitted: harm depends only on the effector's normalised intensity u = s / s_max over "
    "time, with the same coefficient k for every effector class (no open data rank the classes). Form 'cumulative': "
    "harm = k * integral of u dt (irreversible, linear in exposure). Form 'reversible': a load z with "
    "dz/dt = k*u - z/tau_rec (tau_rec 180 d by default); harm = integral of z dt (load-days), peak_load = max z. "
    "Both are linear in exposure at fixed timing, so they can show what gating SAVES in harm, never that it is "
    "worth the damage it costs.")
SOURCES = [
    {"doi": "10.1001/jamanetworkopen.2018.4169", "pmid": "30646343",
     "used_for": "shape of the reversible load: severe infections rose after rituximab (17.2% -> 21.7%, n 4479), "
                 "with hypogammaglobulinaemia after B-lineage depletion (Barmettler 2018)"},
    {"doi": "10.1007/s10067-016-3492-6", "pmid": "27889859",
     "used_for": "shape of the cumulative form: higher cumulative glucocorticoid dose associated with higher SLICC "
                 "damage index in SLE (n 357; Tarr 2017)"},
]


def load_trace(tgrid, u, k: float = K_DEFAULT, tau_rec: float = TAU_REC_DEFAULT) -> np.ndarray:
    """Exact solution of dz/dt = k*u - z/tau for u piecewise constant on each grid step (u[i] on [t_i, t_i+1])."""
    tg = np.asarray(tgrid, float)
    u = np.asarray(u, float)
    z = np.zeros(len(tg))
    for i in range(len(tg) - 1):
        e = math.exp(-(tg[i + 1] - tg[i]) / tau_rec)
        z[i + 1] = z[i] * e + k * tau_rec * u[i] * (1.0 - e)
    return z


def evaluate(res: dict, form: str, k: float = K_DEFAULT, tau_rec: float = TAU_REC_DEFAULT) -> dict:
    """Harm of one intervention.run result under `form`. Reads only res['tgrid'], res['on'], res['modality']."""
    if form not in FORMS:
        raise KeyError(form)
    tg = np.asarray(res["tgrid"], float)
    dt = np.diff(tg)
    mx = iv.MODALITIES[res["modality"]].max_strength if res["modality"] in iv.MODALITIES else 1.0
    u = np.asarray(res["on"], float) / mx
    if form == "cumulative":
        harm = float(k * (u[:-1] * dt).sum())
        return {"form": form, "harm": harm, "peak_load": harm, "k": k}
    z = load_trace(tg, u, k, tau_rec)
    e = np.exp(-dt / tau_rec)
    integral = z[:-1] * tau_rec * (1 - e) + k * tau_rec * u[:-1] * (dt - tau_rec * (1 - e))
    return {"form": form, "harm": float(integral.sum()), "peak_load": float(z.max()), "k": k, "tau_rec": tau_rec}


def _meta(form, k, tau_rec):
    d = {"form": form, "k": k, "label": LABEL, "assumption": ASSUMPTION, "sources": SOURCES}
    if form == "reversible":
        d["tau_rec_days"] = tau_rec
    return d


def annotate(rep: dict, form: str, k: float = K_DEFAULT, tau_rec: float = TAU_REC_DEFAULT, tgrid=None) -> dict:
    """Put harm beside exposure in an intervention.report(). Re-runs each reachable row at its minimum strength."""
    out = copy.deepcopy(rep)
    for name, m in out["modalities"].items():
        top = iv.run(name, m["max_strength"], tgrid=tgrid)
        h = evaluate(top, form, k, tau_rec)
        m["at_max_strength"]["exposure"] = round(top["exposure"], 3)
        m["at_max_strength"]["harm"] = round(h["harm"], 4)
        for r in m["reach"]:
            if r.get("reachable"):
                best = iv.run(name, r["min_strength"], tgrid=tgrid)
                h = evaluate(best, form, k, tau_rec)
                r["harm"] = round(h["harm"], 4)
                r["peak_load"] = round(h["peak_load"], 4)
    out["harm"] = _meta(form, k, tau_rec)
    return out


def gate_study(name: str, strength: float, form: str, thresholds=(0.02, 0.05, 0.1, 0.3), delays=(0.0, 28.0),
               k: float = K_DEFAULT, tau_rec: float = TAU_REC_DEFAULT, tgrid=None) -> dict:
    """Round-208 gate study with harm beside exposure and damage. No combined score."""
    cont = iv.run(name, strength, tgrid=tgrid)
    hc = evaluate(cont, form, k, tau_rec)
    rows = []
    for thr in thresholds:
        for d in delays:
            g = iv.run(name, strength, tgrid=tgrid, gate={"threshold": thr, "delay": d})
            hg = evaluate(g, form, k, tau_rec)
            rows.append({"threshold": thr, "delay_days": d,
                         "exposure_vs_continuous": round(g["exposure"] / cont["exposure"], 4) if cont["exposure"] else None,
                         "harm_vs_continuous": round(hg["harm"] / hc["harm"], 4) if hc["harm"] else None,
                         "peak_load": round(hg["peak_load"], 4),
                         "damage_104w": round(g["damage_104w"], 5),
                         "excess_damage_vs_continuous": round(g["damage_104w"] - cont["damage_104w"], 5)})
    return {"modality": name, "strength": strength, "harm": _meta(form, k, tau_rec),
            "continuous": {"exposure": round(cont["exposure"], 3), "harm": round(hc["harm"], 4),
                           "peak_load": round(hc["peak_load"], 4), "damage_104w": round(cont["damage_104w"], 5)},
            "gated": rows}


def text_lines(rep: dict) -> list:
    h = rep["harm"]
    L = ["", f"Harm readout ({h['form']}): {h['label']}", "  " + h["assumption"]]
    for name, m in rep["modalities"].items():
        for r in m["reach"]:
            if r.get("reachable"):
                L.append(f"  {name} target {r['target']}: exposure {r['exposure']}, harm {r['harm']}, "
                         f"damage {r['damage_104w']}")
    L.append("  Sources (shape only): " + "; ".join(s["doi"] for s in h["sources"]))
    return L
