"""Reset-therapy design check (CURE track; CURE4, round 174). Simulation only, labelled Hypothetical.

Question: can a single-arm study of an immune-reset therapy (CD19 / BCMA-CD19 CAR-T, T-cell engagers) in refractory
LN / SLE, with n patients and F years of drug-free follow-up after the last patient enters, tell a cure fraction
(30 / 50 / 70%) from a long remission with a falling relapse hazard (Weibull)? The answer is read from the write-once
simulation experiments/cure/cure4_result.json (script cure4_design_sim.py, committed before its first run).

Rules:
  * The user's design is rounded DOWN to the nearest simulated grid point (n 25/50/100/200/400, F 3/5/10/15 y).
  * Only the criterion chosen in round 174 counts; LUMEN never prints 'cure' from a study that does not reach it.
  * Open data (round 173): cure not identifiable (n 23, current-status, <= 46 months).
Research and simulation only. Not clinical guidance.
"""
from __future__ import annotations
import json, math
from ..provenance import REPO
from .. import registry

RESULT = REPO / "experiments" / "cure" / "cure4_result.json"
OPEN_DATA_VERDICT = ("cure not identifiable from open data (n 23 patients, current-status, <= 46 months follow-up; "
                     "round 173): remission duration observed only")
LABEL = "Hypothetical (simulation; CURE4 round 174; no patient data)"
_R = None


def result():
    global _R
    if _R is None:
        _R = json.loads(RESULT.read_text())
    return _R


def chosen_criterion(res=None):
    """Criterion with the smallest separating design at pi 0.5 (n first, then F); R3 wins ties; None if none."""
    res = res or result()
    best = None
    for c in ("R3", "R2", "R1"):
        d = res["designs"][c]["0.5"]["_smallest_design"]
        if d is not None and (best is None or tuple(d) < tuple(best[1])):
            best = (c, d)
    return best[0] if best else None


def check(n: int, years: float, data: str = "exact") -> dict:
    res = result()
    out = {"label": LABEL, "open_data": OPEN_DATA_VERDICT, "design": {"n": n, "followup_years": years, "data": data},
           "layer": {"name": "reset_therapy", "status": registry.status_of("reset_therapy"),
                     "evidence": "Hypothetical (simulation, CURE4 round 174); supporting, never a headline"}}
    if data != "exact":
        out["verdict"] = ("current-status data (one visit per patient) were simulated only as a sensitivity; "
                          "LUMEN gives no design guarantee for them. " + OPEN_DATA_VERDICT)
        out["can_distinguish_pi"] = []
        return out
    crit = chosen_criterion(res)
    ng = max([g for g in (25, 50, 100, 200, 400) if g <= n], default=None)
    fg = max([g for g in (3, 5, 10, 15) if g <= years], default=None)
    if crit is None:
        out["verdict"] = ("no single-arm design up to n 400 x 15 y distinguishes cure from long remission in "
                          "simulation; LUMEN never prints cure, only remission duration")
        out["can_distinguish_pi"] = []
        return out
    out["criterion"] = crit
    if ng is None or fg is None:
        out["verdict"] = "design below the simulated grid (n >= 25, >= 3 y): cannot distinguish cure from long remission"
        out["can_distinguish_pi"] = []
        return out
    key = f"n{ng}_F{fg}"
    ok, caveat, rows = [], False, {}
    for p in ("0.3", "0.5", "0.7"):
        d = res["designs"][crit][p][key]
        rows[p] = {k: d[k] for k in ("power", "fp_match", "fp_weib_lf", "fp_lomax_lf", "separates")}
        if d["separates"]:
            ok.append(float(p))
            caveat = caveat or d["lomax_caveat"]
    out["grid_design_used"] = {"n": ng, "followup_years": fg}
    # Descriptive, post hoc (round 174; not the decision criterion): criteria that at this design also keep the
    # false-positive rate <= 0.10 against the least-favourable frailty (Lomax) long remission.
    robust = {}
    for c in ("R1", "R2", "R3"):
        ps = [float(p) for p in ("0.3", "0.5", "0.7") if res["designs"][c][p][key]["separates"]
              and res["designs"][c][p][key]["fp_lomax_lf"] <= 0.10]
        if ps:
            robust[c] = ps
    out["frailty_robust_descriptive"] = robust
    out["by_cure_fraction"] = rows
    out["can_distinguish_pi"] = ok
    if ok:
        v = (f"this design can tell a cure fraction of {', '.join(f'{int(100*x)}%' for x in ok)} from the matched "
             f"Weibull long remission (shape 0.5, same 24-month remission; power >= 0.80, false-positive <= 0.10) "
             f"using criterion {crit} only")
        # Audit round 175 (display only; decision rule unchanged): the separation rule uses the matched Weibull.
        # Against the least-favourable (closest-fitting) Weibull, R3's false-positive rate exceeds 0.10 at 13 of its
        # 48 separating designs (0.105-0.295, mostly 15 y or n >= 200), so the claim is not 'any Weibull'.
        wlf = max(rows[f"{x:.1f}"]["fp_weib_lf"] for x in ok)
        out["fp_weib_lf_max"] = wlf
        if wlf > 0.10:
            v += (f"; against the closest-fitting Weibull the false-positive rate is up to {wlf:.2f} (> 0.10), so it "
                  f"does not exclude every Weibull-type long remission at this design")
        if caveat:
            v += ("; it CANNOT exclude a frailty-type long remission (Lomax) that mimics the cure curve: "
                  "'only against the matched Weibull long remission'")
        out["verdict"] = v
    else:
        out["verdict"] = "this design cannot distinguish cure (30-70%) from long remission; report remission duration only"
    return out
