"""`lumen score w1ln|w1sle`: pre-committed IV-MSE scorer for the W1-LN and W1-SLE frozen sets (capability item C6,
round 206).

Written on 2026-12-04, before any of the 21 frozen trials has posted results (round 199/203: 0 posted), so that the
first scoring run only extracts counts by arm into a CSV (committed, with its fetch.sh manifest, before scoring) and
runs one command. It implements, without changing them, the 'Scoring rule' of
experiments/lumen-bench/prospective/w1/PREREG-W1-2026-11-21.md and s5-s10 of
experiments/lumen-bench/prospective/w1-sle/PREREG-W1-SLE.md. Choices the PREREG text leaves open are in IMPL_NOTES (and
experiments/score/IMPLEMENTATION-NOTES.md, section C6). No network; reads only the frozen JSONs and the arm CSV.
Procedural tool only: the run that uses it writes the round doc and the labels.
"""
from __future__ import annotations
import csv, json, math
import numpy as np
from . import provenance
from .score import ScoreInputError, SOURCES

REPO = provenance.REPO
W1LN_PATH = "experiments/lumen-bench/prospective/w1/w1_frozen_2026-11-21.json"
W1SLE_PATH = "experiments/lumen-bench/prospective/w1-sle/frozen_2026-11-26.json"
W1LN_EXPOSED = {"NCT04643470"}          # PREREG-W1: 'exposure-possible' (zanubrutinib, completed 2024-02)
W1SLE_PAIRS = [("NCT05672576", "NCT05648500"), ("NCT05639114", "NCT05624749")]   # S2: cenerimod, ianalumab
W1SLE_C0 = {"NCT05639114": 36, "NCT05624749": 36}                                 # S7: SRI-4 wk36 -> wk60
REQ_COLS = ["nct", "arm_index", "active_label", "control_label", "r_active", "n_active", "r_control", "n_control",
            "source", "endpoint", "week"]
OPT_COLS = ["visit_role", "results_first_posted"]
ROLES = {"primary", "early"}
Z = 1.96

IMPL_NOTES = [
    "Observed y = log OR with 0.5 added to every cell, se = sqrt(sum 1/cell) (as lumen_forecast.load).",
    "95% interval = frozen m +/- 1.96 sd (unrounded; the frozen OR_95 is rounded to 2 dp); inside if |y - m| <= 1.96 sd.",
    "W1-LN 'trial-weighted equally' for multi-dose trials: each arm's IV weight 1/se^2 is divided by the number of "
    "scored arms of its trial; plain arm IV weights are reported as a sensitivity.",
    "W1-LN endpoint must be 'CRR' (protocol-defined complete renal response, primary or CRR secondary); the week is "
    "recorded, not checked (the freeze stores no visit). Early-visit rows are refused.",
    "W1-LN anchored = frozen anchor 'molecule' or 'target' (IRIS, QLG1074, obinutuzumab paediatric, MIL62).",
    "W1-LN decision: < 3 anchored trials scored -> INTERIM; else PASS iff coverage >= 0.80 over all scored arms and "
    "IV-MSE(F) <= IV-MSE(pooled) and IV-MSE(F) < IV-MSE(null) on anchored arms; otherwise FAIL. The PREREG names no "
    "later-look rule: the first look with >= 3 anchored trials decides; later looks are reported as updates.",
    "W1-LN exposure-possible set = {NCT04643470} (the one trial the PREREG names); reported as a drop-sensitivity.",
    "W1-SLE trial unit = NCT id (SELECT-SLE's two studies under NCT05843643 count as one trial; each study's arms vs "
    "its own placebo are separate rows).",
    "W1-SLE rows must carry the frozen endpoint and primary week; 'early' rows only for the C0 slots (ianalumab wk36).",
    "W1-SLE decision flip after the decision look needs >= 10 scored trials and the previous result; this function "
    "reports this look only, the scoring run applies the flip rule against the last committed result.",
    "W1-SLE S2 keeps the pair member with the earlier results_first_posted (tie -> lower NCT id); if a scored pair "
    "member lacks the date, S2 is 'not computable'.",
    "W1-SLE S5 flag ('pooled intervals too narrow') is set only at >= 5 scored trials; below it is null.",
    "Press-release rows are scored in the primary and dropped in a sensitivity (PREREG-W1-SLE S6; same for W1-LN).",
    "Label cap: Supported only at >= 10 scored trials (PREREG-W1-SLE s11, rule 12); otherwise Emerging.",
]


# ---------- arm table ----------

def obs(r) -> tuple:
    a, b = r["r_active"] + .5, r["n_active"] - r["r_active"] + .5
    c, d = r["r_control"] + .5, r["n_control"] - r["r_control"] + .5
    return math.log(a * d / (b * c)), math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)


def ivmse(y, se, m) -> float:
    y, se, m = map(lambda v: np.asarray(v, float), (y, se, m))
    w = 1 / se ** 2
    return float((w * (y - m) ** 2).sum() / w.sum())


def _clean(r: dict) -> dict:
    try:
        out = {"nct": str(r["nct"]).strip(), "arm_index": int(r["arm_index"]),
               "active_label": str(r.get("active_label", "")), "control_label": str(r.get("control_label", "")),
               "source": str(r["source"]).strip().lower(), "endpoint": str(r["endpoint"]).strip(),
               "week": int(r["week"]), "visit_role": (str(r.get("visit_role") or "primary").strip().lower()),
               "results_first_posted": str(r.get("results_first_posted") or "").strip()}
        for k in ("r_active", "n_active", "r_control", "n_control"):
            out[k] = int(r[k])
    except (KeyError, TypeError, ValueError) as e:
        raise ScoreInputError(f"bad arm row {r}: {e}")
    if out["source"] not in SOURCES:
        raise ScoreInputError(f"{out['nct']} arm {out['arm_index']}: source must be one of {sorted(SOURCES)}")
    if out["visit_role"] not in ROLES:
        raise ScoreInputError(f"{out['nct']} arm {out['arm_index']}: visit_role must be one of {sorted(ROLES)}")
    for r_, n_ in (("r_active", "n_active"), ("r_control", "n_control")):
        if out[n_] <= 0 or not 0 <= out[r_] <= out[n_]:
            raise ScoreInputError(f"{out['nct']} arm {out['arm_index']}: need 0 <= {r_} <= {n_} and {n_} > 0")
    return out


def _dedup(rows):
    seen = set()
    for r in rows:
        k = (r["nct"], r["arm_index"], r["visit_role"])
        if k in seen:
            raise ScoreInputError(f"duplicate arm row {k}")
        seen.add(k)
    return rows


def read_arms(path) -> list:
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        missing = [c for c in REQ_COLS if c not in (rd.fieldnames or [])]
        if missing:
            raise ScoreInputError(f"{path}: missing columns {missing}")
        rows = [_clean(r) for r in rd]
    return _dedup(rows)


def _by_trial(rows):
    t = {}
    for r in rows:
        t.setdefault(r["nct"], []).append(r)
    return dict(sorted(t.items()))


# ---------- frozen forecasts (read only) ----------

def _load(rel):
    return json.loads((REPO / rel).read_text())


def w1ln_forecasts() -> dict:
    return {n: {"logOR": float(v["logOR"]), "sd": float(v["sd"]), "pooled": float(v["pooled_logOR"]),
                "anchored": v["anchor"] in ("molecule", "target")}
            for n, v in _load(W1LN_PATH).items() if n.startswith("NCT")}


def w1sle_forecasts() -> dict:
    return {n: {"M1": float(v["M1_pooled"]["prior_logOR"]), "M1_sd": float(v["M1_pooled"]["prior_sd"]),
                "M3": float(v["M3_anchored"]["prior_logOR"]), "M3_sd": float(v["M3_anchored"]["prior_sd"]),
                "endpoint": v["endpoint"], "week": int(v["primary_week"]), "molecule": v["molecule"]}
            for n, v in _load(W1SLE_PATH).items() if n.startswith("NCT")}


# ---------- W1-LN ----------

def _ln_block(rows, fc, equal_trial=True):
    if not rows:
        return {"n_trials": 0, "n_arms": 0}
    k = {}
    for r in rows:
        k[r["nct"]] = k.get(r["nct"], 0) + 1
    y, se = map(np.array, zip(*[obs(r) for r in rows]))
    se_eff = se * np.sqrt([k[r["nct"]] for r in rows]) if equal_trial else se   # weight / k  <=>  se * sqrt(k)
    F = np.array([fc[r["nct"]]["logOR"] for r in rows]); P = np.array([fc[r["nct"]]["pooled"] for r in rows])
    return {"n_trials": len(k), "n_arms": len(rows),
            "F": ivmse(y, se_eff, F), "pooled": ivmse(y, se_eff, P), "null": ivmse(y, se_eff, np.zeros(len(rows)))}


def score_w1ln(arms, forecasts=None, exposed=None) -> dict:
    fc = w1ln_forecasts() if forecasts is None else forecasts
    exposed = W1LN_EXPOSED if exposed is None else exposed
    arms = _dedup([_clean(a) for a in arms])
    for a in arms:
        if a["nct"] not in fc:
            raise ScoreInputError(f"{a['nct']} is not in the W1-LN freeze")
        if a["endpoint"].upper() != "CRR":
            raise ScoreInputError(f"{a['nct']} arm {a['arm_index']}: W1-LN scores CRR only, got {a['endpoint']}")
        if a["visit_role"] != "primary":
            raise ScoreInputError(f"{a['nct']} arm {a['arm_index']}: W1-LN has no early-visit slots")
    t = _by_trial(arms)
    anch = [a for a in arms if fc[a["nct"]]["anchored"]]
    n_anch = len({a["nct"] for a in anch})
    cov = None
    if arms:
        inside = [abs(obs(a)[0] - fc[a["nct"]]["logOR"]) <= Z * fc[a["nct"]]["sd"] for a in arms]
        cov = float(np.mean(inside))
    rep = {"set": "W1-LN", "n_trials": len(t), "n_arms": len(arms), "n_anchored_scored": n_anch,
           "unscorable": sorted(set(fc) - set(t)), "coverage": cov,
           "ivmse_all": _ln_block(arms, fc), "ivmse_anchored": _ln_block(anch, fc),
           "sensitivity_arm_weights": _ln_block(arms, fc, equal_trial=False),
           "sensitivity_no_exposed": _ln_block([a for a in arms if a["nct"] not in exposed], fc),
           "sensitivity_no_press": _ln_block([a for a in arms if a["source"] != "press"], fc),
           "label_cap": "Supported" if len(t) >= 10 else "Emerging"}
    if n_anch < 3:
        rep["decision"], rep["fail_reasons"] = "INTERIM", []
    else:
        a = rep["ivmse_anchored"]; why = []
        if cov < 0.80:
            why.append("coverage < 0.80")
        if a["F"] > a["pooled"]:
            why.append("IV-MSE anchored F > pooled")
        if not a["F"] < a["null"]:
            why.append("IV-MSE anchored F >= null")
        rep["decision"], rep["fail_reasons"] = ("FAIL" if why else "PASS"), why
    rep["rule"] = ("PREREG-W1-2026-11-21: PASS once >= 3 anchored trials scored if coverage >= 0.80 (all arms) and "
                   "anchored IV-MSE F <= pooled and < null; FAIL otherwise; INTERIM before")
    rep["implementation_notes"] = IMPL_NOTES
    rep["prereg"] = "experiments/lumen-bench/prospective/w1/PREREG-W1-2026-11-21.md"
    return rep


# ---------- W1-SLE ----------

def _sle_block(rows, fc, models=("M1", "M0", "M3")):
    if not rows:
        return {"n_trials": 0, "n_arms": 0}
    y, se = map(np.array, zip(*[obs(r) for r in rows]))
    pred = {"M1": [fc[r["nct"]]["M1"] for r in rows], "M0": [0.0] * len(rows), "M3": [fc[r["nct"]]["M3"] for r in rows]}
    return {"n_trials": len({r["nct"] for r in rows}), "n_arms": len(rows),
            **{m: ivmse(y, se, pred[m]) for m in models}}


def _sle_decision(n, a):
    if n < 5:
        return "UNDERPOWERED"
    if a["M1"] >= 1.10 * a["M0"]:
        return "FAIL"
    if a["M1"] <= 0.90 * a["M0"]:
        return "PASS"
    return "INCONCLUSIVE"


def score_w1sle(arms, forecasts=None, pairs=None, c0=None) -> dict:
    fc = w1sle_forecasts() if forecasts is None else forecasts
    pairs = W1SLE_PAIRS if pairs is None else pairs
    c0 = W1SLE_C0 if c0 is None else c0
    arms = _dedup([_clean(a) for a in arms])
    for a in arms:
        if a["nct"] not in fc:
            raise ScoreInputError(f"{a['nct']} is not in the W1-SLE freeze")
        f = fc[a["nct"]]
        if a["endpoint"] != f["endpoint"]:
            raise ScoreInputError(f"{a['nct']}: endpoint {a['endpoint']} != registered {f['endpoint']}")
        want = f["week"] if a["visit_role"] == "primary" else c0.get(a["nct"])
        if want is None:
            raise ScoreInputError(f"{a['nct']}: early-visit rows allowed only for C0 slots {sorted(c0)}")
        if a["week"] != want:
            raise ScoreInputError(f"{a['nct']} ({a['visit_role']}): week {a['week']} != registered {want}")
    prim = [a for a in arms if a["visit_role"] == "primary"]
    early = {(a["nct"], a["arm_index"]): a for a in arms if a["visit_role"] == "early"}
    t = _by_trial(prim)
    main = _sle_block(prim, fc)
    rep = {"set": "W1-SLE", "n_trials": len(t), "n_arms": len(prim), "unscorable": sorted(set(fc) - set(t)),
           "ivmse": {k: main.get(k) for k in ("M1", "M0", "M3")},
           "ratio_M1_M0": (main["M1"] / main["M0"]) if prim and main["M0"] > 0 else None}
    rep["decision"] = _sle_decision(len(t), main) if prim else "UNDERPOWERED"
    sec = {}
    # S1 equal trial weights
    per = {n: _sle_block(rs, fc) for n, rs in t.items()}
    sec["S1_equal_trial_weights"] = {"n_trials": len(per), **({m: float(np.mean([p[m] for p in per.values()]))
                                                              for m in ("M1", "M0", "M3")} if per else {})}
    # S2 one trial per same-molecule pair (earlier results_first_posted kept)
    drop, missing = [], []
    for p in pairs:
        sc = [n for n in p if n in t]
        if len(sc) < 2:
            continue
        dates = {n: min(r["results_first_posted"] for r in t[n]) for n in sc}
        if any(not d for d in dates.values()):
            missing += sc; continue
        keep = sorted(sc, key=lambda n: (dates[n], n))[0]
        drop += [n for n in sc if n != keep]
    if missing:
        sec["S2_one_per_molecule"] = {"status": f"not computable: results_first_posted missing for {sorted(missing)}"}
    else:
        sec["S2_one_per_molecule"] = {"status": "ok", "dropped": sorted(drop),
                                      **_sle_block([a for a in prim if a["nct"] not in drop], fc)}
    sec["S3_anchored"] = {m: main.get(m) for m in ("M1", "M0", "M3")}
    sec["S4_by_endpoint"] = {e: _sle_block([a for a in prim if fc[a["nct"]]["endpoint"] == e], fc)
                             for e in ("SRI-4", "BICLA")}
    cov = float(np.mean([abs(obs(a)[0] - fc[a["nct"]]["M1"]) <= Z * fc[a["nct"]]["M1_sd"] for a in prim])) if prim else None
    sec["S5_coverage_M1"] = {"coverage": cov, "flag_too_narrow": (cov < 0.80) if len(t) >= 5 else None}
    sec["S6_no_press"] = _sle_block([a for a in prim if a["source"] != "press"], fc)
    pairs_c0 = [(early[(a["nct"], a["arm_index"])], a) for a in prim if (a["nct"], a["arm_index"]) in early]
    if pairs_c0:
        y, se = map(np.array, zip(*[obs(a) for _, a in pairs_c0]))
        sec["S7_C0"] = {"n_trials": len({a["nct"] for _, a in pairs_c0}), "n_arms": len(pairs_c0),
                        "ivmse": {"C0": ivmse(y, se, [obs(e)[0] for e, _ in pairs_c0]),
                                  "M1": ivmse(y, se, [fc[a["nct"]]["M1"] for _, a in pairs_c0]),
                                  "M0": ivmse(y, se, np.zeros(len(pairs_c0)))},
                        "note": "descriptive; rule 8 early-read-out re-open needs >= 5 frozen trials with both visits"}
    else:
        sec["S7_C0"] = {"n_arms": 0}
    rep["secondaries"] = sec
    rep["label_cap"] = "Supported" if len(t) >= 10 else "Emerging"
    rep["rule"] = ("PREREG-W1-SLE s8-9: < 5 scored trials UNDERPOWERED; A(M1) >= 1.10 A(M0) FAIL; "
                   "A(M1) <= 0.90 A(M0) PASS; else INCONCLUSIVE")
    rep["implementation_notes"] = IMPL_NOTES
    rep["prereg"] = "experiments/lumen-bench/prospective/w1-sle/PREREG-W1-SLE.md s5-s10"
    return rep


def text(rep) -> str:
    L = [f"{rep['set']}: {rep['n_trials']} scored trials, {rep['n_arms']} arms -> {rep['decision']}"]
    if rep["set"] == "W1-LN":
        L.append(f"  anchored trials scored {rep['n_anchored_scored']} (need 3); coverage {rep['coverage']}")
        for k in ("ivmse_anchored", "ivmse_all"):
            b = rep[k]
            if b.get("n_arms"):
                L.append(f"  {k}: F {b['F']:.4f}  pooled {b['pooled']:.4f}  null {b['null']:.4f}")
        if rep.get("fail_reasons"):
            L.append("  fail: " + "; ".join(rep["fail_reasons"]))
    else:
        if rep["n_arms"]:
            a = rep["ivmse"]
            L.append(f"  IV-MSE M1 {a['M1']:.4f}  M0 {a['M0']:.4f}  M3 {a['M3']:.4f}  ratio M1/M0 {rep['ratio_M1_M0']:.3f}")
        L.append(f"  S5 coverage M1 {rep['secondaries']['S5_coverage_M1']}")
    L.append(f"  unscorable: {', '.join(rep['unscorable']) or 'none'}; label cap {rep['label_cap']}")
    return "\n".join(L)
