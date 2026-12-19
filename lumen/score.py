"""`lumen score rec1|g1`: pre-committed prospective scorer for the Brier-type frozen sets (capability item C5,
round 204).

Written on 2026-12-04, before any of the frozen trials has posted results, so that the first scoring run only has to
extract counts by arm into a CSV (committed before scoring) and run one command. It implements, without changing
them, PREREG-REC1 s6-s9 and PREREG-G1 s7-s8. Choices the PREREG text leaves open are listed in IMPL_NOTES (and in
experiments/score/IMPLEMENTATION-NOTES.md); fixing them now, before outcomes exist, is the point of this module.

Input: an arm table CSV with columns ARM_COLS, one row per active arm vs its own control, at the registered endpoint
and visit of the source freeze. `arm_index` is the G1 arm index (0-based order of the source freeze's active arms).
`source` is ctgov | paper | press. This module never touches the network and reads no outcome except that CSV.
Procedural tool only: it applies frozen rules; the run that uses it writes the round doc and labels.
"""
from __future__ import annotations
import csv, json, math
import numpy as np
from . import provenance

REPO = provenance.REPO
REC1_PATH = "experiments/lumen-bench/prospective/rec1/frozen_REC1_2026-11-28.json"
W3_PATHS = ["experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json"]  # add later batches here
G1_PATHS = ["experiments/g1-reasoning/frozen_G1_2026-12-04.json"]                        # add later G1 batches here
ARM_COLS = ["nct", "arm_index", "active_label", "control_label", "r_active", "n_active", "r_control", "n_control",
            "source"]
SOURCES = {"ctgov", "paper", "press"}
SLE_TABLES = {"sri4", "bicla"}

REC1_BOOT = {"resamples": 2000, "seed": 20261128, "unit": "trial", "ci": "percentile 95%"}
G1_BOOT = {"resamples": 10000, "seed": 20261203, "unit": "trial", "ci": "percentile 95%"}

IMPL_NOTES = [
    "Bootstrap draw: one index matrix numpy.random.default_rng(seed).integers(0, n, size=(resamples, n)) over trials "
    "sorted by NCT id, shared by every competitor (paired); CI = numpy.percentile(..., [2.5, 97.5]) (linear).",
    "Event e = 1 only if log OR > 0 strictly (0.5 added to every cell, as lumen_forecast.load); a tie scores e = 0.",
    "A trial is scored on the arms present in the CSV; a frozen active arm with no row is unscorable and listed.",
    "REC1 'interim lead' (s7) = a SWITCH-eligible competitor at 5-9 scored trials; decision stays KEEP-OPEN.",
    "REC1 'flips only at >= 10 more scored trials' (s7) needs the previous decision; this function reports the "
    "decision at this look and the scoring run applies the flip rule against the last committed result.",
    "G1 best baseline = the lower observed Brier of P1 and B (tie -> B), fixed before bootstrapping; the bootstrap CI "
    "is of Brier(X) - Brier(best) with that best held fixed.",
    "G1 ADD by both L and LP -> label 'reasoning alone' (L); only LP -> 'reasoning on top of LUMEN's prior'.",
    "G1 final look = any look with >= 50 scored trials; there, no ADD -> FAIL (s3).",
    "G1 P1 and B per trial come from the source freeze: REC1 record, else the W3 batch record's REC1_style block.",
    "G1 freezes span model versions (ADDENDUM-G1-model-field.md): every record carries `model` from "
    "experiments/g1-reasoning/MODEL-MAP.tsv (2026-12-04 freeze = claude-opus-5-5, batch K = claude-opus-5). A look "
    "reports per-model Brier scores beside the pooled ones; the pooled result is labelled 'reasoning model of the "
    "Claude 5 family as configured at each freeze'. If the per-model scores disagree at a look with >= 20 scored "
    "trials, the split is reported beside the pooled number and the ADD/FAIL label names the models it rests on.",
    "Press-release rows are scored in the primary and dropped in a sensitivity (as PREREG-W3 s6).",
]


class ScoreInputError(ValueError):
    pass


# ---------- arm table ----------

def log_or(ra, na, rc, nc) -> float:
    a, b, c, d = ra + .5, na - ra + .5, rc + .5, nc - rc + .5
    return math.log(a * d / (b * c))


def event(row) -> int:
    return int(log_or(row["r_active"], row["n_active"], row["r_control"], row["n_control"]) > 0)


def _clean(r: dict) -> dict:
    try:
        out = {"nct": str(r["nct"]).strip(), "arm_index": int(r["arm_index"]),
               "active_label": str(r.get("active_label", "")), "control_label": str(r.get("control_label", "")),
               "source": str(r["source"]).strip().lower()}
        for k in ("r_active", "n_active", "r_control", "n_control"):
            out[k] = int(r[k])
    except (KeyError, TypeError, ValueError) as e:
        raise ScoreInputError(f"bad arm row {r}: {e}")
    if out["source"] not in SOURCES:
        raise ScoreInputError(f"{out['nct']} arm {out['arm_index']}: source must be one of {sorted(SOURCES)}")
    for r_, n_ in (("r_active", "n_active"), ("r_control", "n_control")):
        if out[n_] <= 0 or not 0 <= out[r_] <= out[n_]:
            raise ScoreInputError(f"{out['nct']} arm {out['arm_index']}: need 0 <= {r_} <= {n_} and {n_} > 0")
    return out


def read_arms(path) -> list:
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        missing = [c for c in ARM_COLS if c not in (rd.fieldnames or [])]
        if missing:
            raise ScoreInputError(f"{path}: missing columns {missing}")
        rows = [_clean(r) for r in rd]
    return _dedup(rows)


def _dedup(rows):
    seen = set()
    for r in rows:
        k = (r["nct"], r["arm_index"])
        if k in seen:
            raise ScoreInputError(f"duplicate arm row {k}")
        seen.add(k)
    return rows


def _by_trial(rows):
    t = {}
    for r in rows:
        t.setdefault(r["nct"], []).append(r)
    return dict(sorted(t.items()))


# ---------- frozen forecasts (read only) ----------

def _load(rel):
    return json.loads((REPO / rel).read_text())


def rec1_forecasts() -> dict:
    d = _load(REC1_PATH)
    keys = ("P_a", "P_b", "P_c", "B", "D_legacy_latent", "C05", "P1")
    return {n: {**{k: float(v[k]) for k in keys}, "table": v["table"]} for n, v in d.items() if n != "_meta"}


def _p1_b() -> dict:
    out = {n: {"P1": v["P1"], "B": v["B"]} for n, v in rec1_forecasts().items()}
    for rel in W3_PATHS:
        for n, v in _load(rel).items():
            if n.startswith("NCT") and n not in out:
                out[n] = {"P1": float(v["REC1_style"]["P1"]), "B": float(v["REC1_style"]["B"])}
    return out


def g1_forecasts() -> dict:
    pb = _p1_b()
    out = {}
    for rel in G1_PATHS:
        for rec in _load(rel)["forecasts"]:
            k = (rec["nct"], int(rec["arm_index"]))
            if rec["nct"] not in pb:
                raise ScoreInputError(f"G1 trial {rec['nct']} has no P1/B in REC1 or W3 freezes")
            o = out.setdefault(k, {"P1": pb[rec["nct"]]["P1"], "B": pb[rec["nct"]]["B"], "C05": 0.5, "knows": 0})
            o[rec["forecaster"]] = float(rec["p_positive"])
            o["knows"] += int(rec.get("knows_result_yes", 0) or 0)
    return out


# ---------- shared metrics ----------

def _brier_terms(trials, P):
    """trials: nct -> rows; P: function (nct, row) -> prob. Returns per-trial Brier and per-trial (P_mean - e_mean)."""
    b, g = [], []
    for n, rows in trials.items():
        p = np.array([P(n, r) for r in rows]); e = np.array([event(r) for r in rows], float)
        b.append(float(((p - e) ** 2).mean())); g.append(float(p.mean() - e.mean()))
    return np.array(b), np.array(g)


def _idx(n, boot):
    return np.random.default_rng(boot["seed"]).integers(0, n, size=(boot["resamples"], n))


def _ci(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return [float(lo), float(hi)]


# ---------- REC1 ----------

def score_rec1(arms, forecasts=None, boot=REC1_BOOT) -> dict:
    fc = rec1_forecasts() if forecasts is None else forecasts
    arms = _dedup([_clean(a) for a in arms])
    unknown = sorted({a["nct"] for a in arms} - set(fc))
    if unknown and forecasts is None:
        known_elsewhere = set(_p1_b()) | {k[0] for k in g1_forecasts()}
        bad = [u for u in unknown if u not in known_elsewhere]
        if bad:
            raise ScoreInputError(f"trials in no frozen set: {bad}")
    elif unknown:
        raise ScoreInputError(f"trials without forecasts: {unknown}")
    use = [a for a in arms if a["nct"] in fc]
    rep = _rec1_core(use, fc, boot)
    rep["ignored_not_in_REC1"] = unknown
    nopress = [a for a in use if a["source"] != "press"]
    rep["sensitivity_no_press"] = _rec1_summary(nopress, fc)
    rep["by_table"] = {
        "ln": _rec1_summary([a for a in use if fc[a["nct"]]["table"] not in SLE_TABLES], fc),
        "sle": _rec1_summary([a for a in use if fc[a["nct"]]["table"] in SLE_TABLES], fc)}
    rep["bootstrap"] = dict(boot)
    rep["implementation_notes"] = IMPL_NOTES
    rep["prereg"] = "experiments/lumen-v3/PREREG-REC1.md s6-s9"
    return rep


REC1_ALL = {"a": "P_a", "b": "P_b", "c": "P_c", "B": "B", "D": "D_legacy_latent", "C05": "C05", "P1": "P1"}


def _rec1_summary(arms, fc):
    t = _by_trial(arms)
    if not t:
        return {"n_trials": 0, "n_arms": 0}
    out = {"n_trials": len(t), "n_arms": len(arms), "brier": {}, "gap": {}}
    for x, key in REC1_ALL.items():
        b, g = _brier_terms(t, lambda n, r, key=key: fc[n][key])
        out["brier"][x] = float(b.mean()); out["gap"][x] = float(g.mean())
    return out


def _rec1_core(arms, fc, boot):
    t = _by_trial(arms)
    n = len(t)
    rep = {"n_trials": n, "n_arms": len(arms), "trials": list(t), "brier": {}, "gap": {}, "boot": {},
           "verdict": {}, "decision": None, "switch_to": None, "interim_lead": None,
           "multiplicity": "three competitors (a, b, c) each compared with B; SWITCH needs the bootstrap bound"}
    terms = {x: _brier_terms(t, lambda nn, r, key=key: fc[nn][key]) for x, key in REC1_ALL.items()}
    for x in REC1_ALL:
        rep["brier"][x] = float(terms[x][0].mean()) if n else None
        rep["gap"][x] = float(terms[x][1].mean()) if n else None
    if n == 0:
        rep["look"] = "UNDERPOWERED"; return rep
    idx = _idx(n, boot)
    bB, gB = terms["B"]
    for x in "abc":
        bx, gx = terms[x]
        d = (bx - bB)[idx].mean(1)
        dg = np.abs(gx[idx].mean(1)) - np.abs(gB[idx].mean(1))
        rep["boot"][x] = {"brier_diff_ci": _ci(d), "absgap_diff_ci": _ci(dg)}
        Bx, BB = rep["brier"][x], rep["brier"]["B"]
        fail = Bx >= 1.10 * BB or abs(rep["gap"][x]) >= abs(rep["gap"]["B"]) + 0.10
        elig = (Bx <= 0.90 * BB and rep["boot"][x]["brier_diff_ci"][1] < 0 and abs(rep["gap"][x]) < abs(rep["gap"]["B"])
                and Bx < rep["brier"]["D"] and Bx <= rep["brier"]["C05"])
        rep["verdict"][x] = "FAIL" if fail else ("SWITCH-eligible" if elig else "INCONCLUSIVE")
        rep.setdefault("skill", {})[x] = 1 - Bx / BB if BB > 0 else None
    if n < 5:
        rep["look"] = "UNDERPOWERED"; return rep
    rep["look"] = "decision look"
    elig = [x for x in "cba" if rep["verdict"][x] == "SWITCH-eligible"]   # tie order c, b, a (fewest parameters)
    best = min(elig, key=lambda x: rep["brier"][x]) if elig else None
    if best and n >= 10:
        rep["decision"], rep["switch_to"] = "SWITCH", best
    elif all(rep["verdict"][x] == "FAIL" for x in "abc"):
        rep["decision"] = "CLOSE"
    else:
        rep["decision"] = "KEEP-OPEN"
        rep["interim_lead"] = best
    return rep


# ---------- G1 ----------

def score_g1(arms, forecasts=None, boot=G1_BOOT) -> dict:
    fc = g1_forecasts() if forecasts is None else forecasts
    arms = _dedup([_clean(a) for a in arms])
    g1_ncts = {k[0] for k in fc}
    bad_arm = [(a["nct"], a["arm_index"]) for a in arms if a["nct"] in g1_ncts and (a["nct"], a["arm_index"]) not in fc]
    if bad_arm:
        raise ScoreInputError(f"arm rows not in the G1 freeze: {bad_arm}")
    other = sorted({a["nct"] for a in arms} - g1_ncts)
    if other and forecasts is None:
        bad = [u for u in other if u not in set(_p1_b())]
        if bad:
            raise ScoreInputError(f"trials in no frozen set: {bad}")
    use = [a for a in arms if a["nct"] in g1_ncts]
    rep = _g1_core(use, fc, boot)
    rep["ignored_not_in_G1"] = other
    flagged = {k[0] for k, v in fc.items() if v.get("knows", 0) > 0}
    sub = [a for a in use if a["nct"] not in flagged]
    rep["secondary_excl_knows_result"] = _g1_summary(sub, fc)
    rep["sensitivity_no_press"] = _g1_summary([a for a in use if a["source"] != "press"], fc)
    rep["unscored_frozen_arms"] = sorted(f"{n}#{i}" for (n, i) in fc if n in {a["nct"] for a in use}
                                         and (n, i) not in {(a["nct"], a["arm_index"]) for a in use})
    rep["bootstrap"] = dict(boot)
    rep["implementation_notes"] = IMPL_NOTES
    rep["prereg"] = "experiments/g1-reasoning/PREREG-G1.md s7-s8"
    return rep


G1_ALL = ("L", "LP", "P1", "B", "C05")


def _g1_terms(t, fc):
    return {x: _brier_terms(t, lambda n, r, x=x: fc[(n, r["arm_index"])][x])[0] for x in G1_ALL}


def _g1_summary(arms, fc):
    t = _by_trial(arms)
    if not t:
        return {"n_trials": 0}
    return {"n_trials": len(t), "brier": {x: float(v.mean()) for x, v in _g1_terms(t, fc).items()}}


def _g1_core(arms, fc, boot):
    t = _by_trial(arms)
    n = len(t)
    rep = {"n_trials": n, "n_arms": len(arms), "trials": list(t), "brier": {}, "rule": {}, "decision": None,
           "add_forecaster": None, "add_label": None, "best_baseline": None}
    if n == 0:
        rep["look"] = "UNDERPOWERED"; return rep
    terms = _g1_terms(t, fc)
    rep["brier"] = {x: float(v.mean()) for x, v in terms.items()}
    best = "P1" if rep["brier"]["P1"] < rep["brier"]["B"] else "B"
    rep["best_baseline"] = best
    idx = _idx(n, boot)
    for x in ("L", "LP"):
        ci = _ci((terms[x] - terms[best])[idx].mean(1))
        add = rep["brier"][x] <= 0.90 * rep["brier"][best] and ci[1] < 0
        fail = rep["brier"][x] >= 1.10 * min(rep["brier"]["B"], rep["brier"]["C05"])
        rep["rule"][x] = {"brier_minus_best_ci": ci, "ADD": bool(add), "FAIL": bool(fail)}
    if n < 20:
        rep["look"] = "UNDERPOWERED"; return rep
    final = n >= 50
    rep["look"] = "final look" if final else "decision look"
    if rep["rule"]["L"]["ADD"] or rep["rule"]["LP"]["ADD"]:
        x = "L" if rep["rule"]["L"]["ADD"] else "LP"
        rep["decision"], rep["add_forecaster"] = "ADD", x
        rep["add_label"] = "reasoning alone" if x == "L" else "reasoning on top of LUMEN's prior"
    elif (rep["rule"]["L"]["FAIL"] and rep["rule"]["LP"]["FAIL"]) or final:
        rep["decision"] = "FAIL"
    else:
        rep["decision"] = "KEEP-OPEN"
    return rep


def text(rep: dict, which: str) -> str:
    lines = [f"lumen score {which}: {rep['n_trials']} scored trials, {rep['n_arms']} arms; look: {rep['look']}; "
             f"decision: {rep['decision']}"]
    for x, v in rep.get("brier", {}).items():
        lines.append(f"  Brier {x:4s} {v:.4f}" if v is not None else f"  Brier {x:4s} NA")
    for x, v in (rep.get("verdict") or {}).items():
        lines.append(f"  {x}: {v}  CI(Brier {x} - B) {rep['boot'][x]['brier_diff_ci']}")
    for x, v in (rep.get("rule") or {}).items():
        lines.append(f"  {x}: ADD {v['ADD']} FAIL {v['FAIL']}  CI(Brier {x} - {rep['best_baseline']}) "
                     f"{v['brier_minus_best_ci']}")
    return "\n".join(lines)
