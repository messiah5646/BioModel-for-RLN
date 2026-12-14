"""W3 first-batch freeze (PREREG-W3.md, ec6a487, section 5). Write-once prospective freeze of the shipped drug_effect
M1, P1/B, REC1 competitors a/b/c, O1a/O1b, O3 P1, O2 R1/B1/B2 control-rate predictives, assurance and C0 slots for
every W3 batch-1 trial; plus assurance only (section 4 exception, R-20261128-6) for the 21 W1/REC1 trials.
No outcome of any trial exists or is read. All model code is imported unchanged (freeze_rec1, run_o1, run_o2, run_o3,
lumen.candidates, lumen.layers.drug_effect).

Usage (repo root):  python3 -I experiments/lumen-bench/prospective/w3/freeze_w3.py --selftest   (simulated; writes nothing)
                    python3 -I experiments/lumen-bench/prospective/w3/freeze_w3.py              (batch 1 real freeze; write-once)
                    python3 -I experiments/lumen-bench/prospective/w3/freeze_w3.py --batch K --list <targets CSV>
                        --screen <manual-screen CSV> --topline <topline screen md> --round N --date YYYY-MM-DD
                    (later batches, AMENDMENT-W3-batchK.md, round 172: same functions and fields; batch-1 path unchanged)
Research and simulation only. Not clinical or drug-development guidance.
"""
from __future__ import annotations
import argparse, csv, gzip, json, math, os, pathlib, re, sys
import numpy as np
from scipy.stats import norm, t as tdist
from scipy.special import expit

REPO = pathlib.Path(__file__).resolve().parents[4]
for p in (REPO, REPO / "experiments/lumen-v3", REPO / "experiments/lumen-bench",
          REPO / "experiments/lumen-bench/timeforward"):
    sys.path.insert(0, str(p))
W3 = REPO / "experiments/lumen-bench/prospective/w3"
PREREG = "experiments/lumen-bench/prospective/w3/PREREG-W3.md"
REC1_FROZEN = REPO / "experiments/lumen-bench/prospective/rec1/frozen_REC1_2026-11-28.json"
TABLE_FILE = {"ln": "resp_table.csv", "sri4": "sle/sri4_table.csv", "bicla": "sle/bicla_table.csv"}
O2_STRATUM = {"ln": "LN", "sri4": "SLE"}          # no BICLA control pool in RT-2/O2
BATCH1 = ["NCT06791772", "NCT06859931", "NCT07447986", "NCT07509892", "NCT07299422", "NCT07760155", "NCT07311200",
          "NCT07405970", "NCT07438496", "NCT06535412", "NCT07409181", "NCT06617325", "NCT07515014", "NCT05835310",
          "NCT07937501", "NCT03673748", "NCT07678203"]          # = PREREG-W3 section 4 table, in order
ENDPOINT_RE = {"sri4": re.compile(r"\bSRI[\s\-\(]*4|responder index[\s\-\(]*4", re.I),
               "bicla": re.compile(r"BICLA|BILAG.{0,40}Composite Lupus Assessment", re.I),
               "ln": re.compile(r"complete renal|CRR|renal remission|complete response", re.I)}


# ---------------------------------------------------------------- pure helpers (tested in selftest)
def assurance(m, sd, se):
    """PREREG-W3 5.8: P(observed log OR / se_ant > 1.96) under the predictive N(m, sd^2 + se^2)."""
    return float(norm.cdf((m - 1.96 * se) / math.sqrt(sd ** 2 + se ** 2)))


def weeks_in(text):
    """Visit weeks named in a registry time-frame string ('Week 12, 24', 'month 6', 'Day 85')."""
    out = set()
    for unit, num in re.findall(r"(week|wk|month|day)s?\s*(\d+(?:\s*(?:,|and|or|/)\s*\d+)*)", text, re.I):
        for n in re.findall(r"\d+", num):
            n = int(n); u = unit.lower()
            out.add(n if u in ("week", "wk") else round(n * 52 / 12) if u == "month" else round(n / 7))
    for num in re.findall(r"(\d+)\s*(?:th\s*)?weeks?", text, re.I):
        out.add(int(num))
    return sorted(out)


def c0_slots(sec_outcomes, tab, primary_week):
    rx = ENDPOINT_RE[tab]
    slots = []
    for o in sec_outcomes:
        title, tf = o.get("measure", ""), o.get("timeFrame", "")
        if not rx.search(title + " " + (o.get("description") or "")):
            continue
        wk = [w for w in weeks_in(tf) if primary_week is None or w < primary_week]
        if wk:
            slots.append({"measure": title[:200], "timeFrame": tf[:200], "earlier_weeks": wk})
    return slots


def arms(rec):
    ag = rec["protocolSection"].get("armsInterventionsModule", {}).get("armGroups", [])
    ctrl_types = {"PLACEBO_COMPARATOR", "SHAM_COMPARATOR", "NO_INTERVENTION"}
    ctrl = [a["label"] for a in ag if a.get("type") in ctrl_types]
    act = [a["label"] for a in ag if a["label"] not in ctrl]
    return len(ag), ctrl, act


# ---------------------------------------------------------------- model predictives (imported code, unchanged)
def table_predictives(tab):
    """O1a/O1b (as run_o1.freeze_w1) and O3 phase inputs on the full table's late arms (<= 104 wk)."""
    import lumen_forecast as L
    from lumen import candidates as C
    R = L.load(str(REPO / "experiments/lumen-bench" / TABLE_FILE[tab]))
    P = R[R.week <= 104].sort_values("week").groupby(["trial", "arm"]).tail(1).copy()
    y, se = P.lor.values.astype(float), P.se.values.astype(float)
    m, s, df = C.predictive_frequentist(y, se); q = tdist.ppf(0.975, df)
    mb, sb = C.predictive_bayes(y, se, half_normal_tau=0.5)
    return P, dict(O1a=dict(mean=round(m, 3), sd=round(s, 3), df=df, logOR_95=[round(m - q * s, 3), round(m + q * s, 3)]),
                   O1b=dict(mean=round(mb, 3), sd=round(sb, 3), logOR_95=[round(mb - 1.96 * sb, 3), round(mb + 1.96 * sb, 3)]))


def o3_predictive(P, phases):
    import run_o3 as O3
    import lumen_forecast as L
    P = P.copy(); P["ph3"] = [O3.ph3(n) for n in P.nct]
    x0 = 1 if "PHASE3" in phases else 0
    y, se = P.lor.values.astype(float), P.se.values.astype(float); tau2 = L.dl(y, se)
    tph = P.drop_duplicates("trial").ph3; fb = bool((tph == 1).sum() < 3 or (tph == 0).sum() < 3)
    m, v, _, _ = O3.wls(y, se, None, None, tau2) if fb else O3.wls(y, se, P.ph3.values.astype(float), x0, tau2)
    s = math.sqrt(v)
    return dict(registry_phases=phases, ph3=x0, fallback=fb, mean=round(m, 3), sd=round(s, 3),
                logOR_95=[round(m - 1.96 * s, 3), round(m + 1.96 * s, 3)])


def o2_predictives():
    import run_o2 as O2
    ct = json.load(gzip.open(REPO / "data/real/ctgov/lupus_with_results.json.gz"))
    D = {s["protocolSection"]["identificationModule"]["nctId"]: s for s in ct}
    U = O2.unit_table(lambda st, g: O2.pick(g, 0, O2.CAP[st]), D)
    out = {}
    for tab, st in O2_STRATUM.items():
        S = U[U.stratum == st]
        out[tab] = {"n_units": int(len(S))}
        for name in ("R1", "B1", "B2"):
            p = O2.MODELS[name](S.y.values, S.se2.values)
            m = O2.mix_mean(p); lo, hi = O2.mix_quantile(p, .025), O2.mix_quantile(p, .975)
            out[tab][name] = dict(mean_logit=round(m, 4), rate_at_mean=round(float(expit(m)), 4),
                                  rate_95_true=[round(float(expit(lo)), 4), round(float(expit(hi)), 4)])
    return out


# ---------------------------------------------------------------- selftest (simulated inputs only)
def selftest():
    import freeze_rec1 as F
    assert abs(assurance(0.0, 1e-9, 0.2) - norm.cdf(-1.96)) < 1e-9          # null effect -> one-sided alpha
    assert assurance(1.0, 0.1, 0.2) > 0.9 and assurance(0.3, 0.17, 0.3) < assurance(0.3, 0.17, 0.15)
    rng = np.random.default_rng(3)                                             # simulated check of the formula
    m, sd, se = 0.3, 0.17, 0.2; th = rng.normal(m, sd, 200000); z = rng.normal(th, se) / se
    assert abs((z > 1.96).mean() - assurance(m, sd, se)) < 0.005
    assert weeks_in("Week 12, 24 and 52") == [12, 24, 52] and weeks_in("month 6") == [26] and weeks_in("Day 85") == [12]
    fake = [{"measure": "SRI-4 response rate", "timeFrame": "Week 12, 16"}, {"measure": "SRI-4 response", "timeFrame": "Week 52"},
            {"measure": "BICLA response", "timeFrame": "Week 12"}]
    s = c0_slots(fake, "sri4", 24); assert len(s) == 1 and s[0]["earlier_weeks"] == [12, 16], s
    f = F.trial_forecast(0.31, 0.03, 0.05, 0.66, 0.26, 1.58); assert 0.5 < f["P_a"] < f["P1"]
    assert len(BATCH1) == 17 and len(set(BATCH1)) == 17
    # batch-K guards (AMENDMENT-W3-batchK): list/screen agreement, column check, no re-freezing (temp files only)
    import tempfile
    seen = already_frozen(); assert set(BATCH1) <= seen and len(seen) >= 38, len(seen)
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d); li, sc = d / "l.csv", d / "s.csv"
        li.write_text(",".join(TARGET_COLS) + "\nNCT00000001,x,x,unknown,sri4,SRI-4,24,t\n")
        sc.write_text("nct,decision,reason\nNCT00000001,eligible,x\nNCT00000002,exclude,y\n")
        assert [r["nct"] for r in batch_list(li, sc)] == ["NCT00000001"]
        sc.write_text("nct,decision,reason\nNCT00000001,eligible,x\nNCT00000002,eligible,y\n")
        try:
            batch_list(li, sc); raise RuntimeError("mismatch not caught")
        except AssertionError:
            pass
    print("SELFTEST PASS: assurance formula matches simulation (%.4f), weeks parser, C0 slot filter, REC1 functions, batch-K guards" % assurance(m, sd, se))


# ---------------------------------------------------------------- real freeze
def freeze(date):
    import freeze_rec1 as F
    from lumen.layers import drug_effect as de
    from lumen import provenance as pv
    ok = pv.verify_all(); assert all(ok.values()), ok
    rec1 = json.loads(REC1_FROZEN.read_text())
    w, T = rec1["_meta"]["fit"]["w_mixture"], rec1["_meta"]["fit"]["T_temperature_descriptive"]
    tg = {r["nct"]: r for r in csv.DictReader(open(W3 / "w3_targets.csv"))}
    ms = {r["nct"]: r["decision"] for r in csv.DictReader(open(W3 / "manual_screen.csv"))}
    assert [n for n in ms if ms[n] == "eligible"] and set(n for n in ms if ms[n] == "eligible") == set(BATCH1) == set(tg)
    p0s = {t: F.table_p0(de.table(t)) for t in TABLE_FILE}
    preds = {t: table_predictives(t) for t in TABLE_FILE}
    o2 = o2_predictives()
    out = {"_meta": {
        "prereg": PREREG, "item": "W3", "batch": 1, "round": 171,
        "event": "registered endpoint at registered visit, each active arm vs its own control, log OR (PREREG-W3 s6)",
        "inclusion": "PREREG-W3 section 4 table (17 trials), unchanged", "excluded": [],
        "exclusion_screen": "experiments/lumen-bench/prospective/w3/topline_screen_2026-11-28.md",
        "sources_manifest": "experiments/lumen-bench/prospective/w3/sources/MANIFEST.tsv",
        "targets": "experiments/lumen-bench/prospective/w3/w3_targets.csv (registry text; unknown -> unknown)",
        "rec1_params": {"w_mixture": w, "T_descriptive": T, "from": "frozen_REC1_2026-11-28.json"},
        "p0_nominal_control_rate": {t: {"median": round(v[0], 4), "n_trials": v[1]} for t, v in p0s.items()},
        "O1_inputs": "full-table late arms (<= 104 wk), as run_o1.freeze_w1", "O3_inputs": "as run_o3.freeze_w1, registry phase",
        "O2": {"note": "control-rate predictives for the TRUE control logit (no arm se2), trained on all O2 units of the stratum; "
                       "BICLA: not frozen (no BICLA control pool in RT-2/O2)", "by_table": o2},
        "assurance_formula": "Phi((M1 - 1.96 se_ant) / sqrt(sd^2 + se_ant^2)); se_ant = freeze_rec1.se_ant2(enrolment/n_arms, table median p0, M1)",
        "lumen_forecast_md5": pv.FROZEN["experiments/lumen-bench/lumen_forecast.py"],
        "tables_md5": {t: pv.FROZEN[de.TABLES[t]] for t in TABLE_FILE}}}
    for nct in BATCH1:
        rec = json.loads((W3 / "sources" / f"{nct}.json").read_text())
        assert rec.get("hasResults") is False, nct
        out[nct] = trial_record(rec, tg[nct], p0s, preds, o2, w, T)
    # section 4 exception: assurance for the 21 W1/REC1 trials (none has reported; hasResults 0/21 in rounds 162/166/170)
    a21 = {}
    for nct, r in rec1.items():
        if nct == "_meta":
            continue
        a21[nct] = {"trial": r["trial"], "table": r["table"], "M1": r["M1"], "sd": round(math.sqrt(r["v"]), 4),
                    "se_ant": r["se_ant"], "assurance": round(assurance(r["M1"], math.sqrt(r["v"]), r["se_ant"]), 4)}
    out["_meta"]["assurance_W1_21"] = {"note": "assurance only, from the frozen REC1 M1/v/se_ant; other fields not back-filled (PREREG-W3 s4)",
                                       "trials": a21}
    path = _write(out, W3 / f"frozen_W3_batch1_{date}.json")
    print("W1-21 assurance:", {k: v["assurance"] for k, v in a21.items()})
    return path


def _write(out, path):
    from lumen import provenance as pv
    out = pv.stamp(out, prereg=PREREG)
    out["_meta"]["frozen_utc"] = out.pop("run_utc"); out["_meta"]["git_head"] = out.pop("git_head")
    out["_meta"]["prereg_commit"] = out.pop("prereg_commit")
    res = pv.write_frozen(path, out, indent=1, default=float)
    print("wrote", res)
    for k, r in out.items():
        if k == "_meta" or "M1_pooled" not in r:
            continue
        print("%s %-26s %-5s M1 %.3f sd %.3f se_ant %.3f A %.3f P1 %.3f a %.3f b %.3f B %.2f O3 %.3f C0 %d" % (
            k, r["trial"][:26], r["table"], r["M1_pooled"]["prior_logOR"], r["M1_pooled"]["prior_sd"], r["se_ant"], r["assurance"],
            r["REC1_style"]["P1"], r["REC1_style"]["P_a"], r["REC1_style"]["P_b"], r["REC1_style"]["B"], r["O3_P1"]["mean"], len(r["C0_slots"])))
    return path


def trial_record(rec, tr, p0s, preds, o2, w, T):
    """PREREG-W3 section 5 fields for one trial (shared by batch 1 and batch K, unchanged)."""
    import freeze_rec1 as F
    from lumen.layers import drug_effect as de
    ps = rec["protocolSection"]; tab = tr["table"]
    enr = ps["designModule"]["enrollmentInfo"]; phases = ps["designModule"].get("phases") or []
    n_arms, ctrl, act = arms(rec)
    mol = tr["molecule"].split(";")[0]
    pr = de.prior(mol, tr["target"], tab, anchor=False)
    M1, sd = float(pr["prior_logOR"]), float(pr["prior_sd"]); v = sd ** 2
    pa = de.prior(mol, tr["target"], tab, anchor=True)
    cf = (float(pa["prior_logOR"]), float(pa["prior_sd"]) ** 2) if pa["anchor"] == "molecule" else None
    B = de.forecast(mol, tr["target"], tab)["base_rate_positive"]["value"]
    n_a = enr["count"] / n_arms
    s2 = F.se_ant2(n_a, p0s[tab][0], M1); se = math.sqrt(s2)
    f = F.trial_forecast(M1, v, s2, B, w, T, cf)
    pw = int(tr["primary_week"]) if tr["primary_week"] else None
    P, o1 = preds[tab]
    return {
        "trial": tr["trial_label"], "molecule": tr["molecule"], "target": tr["target"], "target_source": tr["target_source"],
        "table": tab, "endpoint": tr["endpoint"], "primary_week": pw,
        "primary_registry": [{"measure": o.get("measure", "")[:200], "timeFrame": o.get("timeFrame", "")[:200]}
                             for o in ps.get("outcomesModule", {}).get("primaryOutcomes", [])],
        "status": ps["statusModule"]["overallStatus"],
        "primary_completion": ps["statusModule"].get("primaryCompletionDateStruct", {}).get("date"),
        "registry_phases": phases, "enrollment": enr, "n_arms": n_arms, "control_arms": ctrl, "active_arms": act,
        "M0_null": {"logOR": 0.0},
        "M1_pooled": {"prior_logOR": M1, "prior_sd": sd, "OR": pr["OR"], "OR_95": pr["OR_95"],
                      "logOR_95": [round(M1 - 1.96 * sd, 3), round(M1 + 1.96 * sd, 3)], "P_benefit_legacy": pr["P_benefit"]},
        "M3_anchored_secondary": {"anchor": pa["anchor"], "prior_logOR": pa["prior_logOR"], "prior_sd": pa["prior_sd"]},
        "n_per_arm_anticipated": round(n_a, 2), "se_ant": round(se, 4),
        "REC1_style": f,
        "O1": o1,
        "O3_P1": o3_predictive(P, phases),
        "O2_control_rate": o2.get(tab, "not frozen: no BICLA control pool"),
        "assurance": round(assurance(M1, sd, se), 4),
        "C0_slots": c0_slots(ps.get("outcomesModule", {}).get("secondaryOutcomes", []), tab, pw)}


# ---------------------------------------------------------------- later batches (AMENDMENT-W3-batchK.md, round 172)
TARGET_COLS = ["nct", "trial_label", "molecule", "target", "table", "endpoint", "primary_week", "target_source"]


def already_frozen():
    """NCTs frozen in any earlier W3 batch or in the W1/REC1 set (never re-frozen)."""
    seen = {k for k in json.loads(REC1_FROZEN.read_text()) if k != "_meta"}
    for f in sorted(W3.glob("frozen_W3_batch*_*.json")):
        seen |= {k for k in json.loads(f.read_text()) if k != "_meta"}
    return seen


def batch_list(list_csv, screen_csv):
    """Committed eligible list for batch K: same columns as w3_targets.csv; eligible set must equal the screen's."""
    rows = list(csv.DictReader(open(list_csv)))
    assert rows and list(rows[0].keys()) == TARGET_COLS, "list CSV must have the w3_targets.csv columns"
    ms = {r["nct"]: r["decision"] for r in csv.DictReader(open(screen_csv))}
    el = {n for n, d in ms.items() if d == "eligible"}
    ncts = [r["nct"] for r in rows]
    assert len(ncts) == len(set(ncts)) and set(ncts) == el, (sorted(set(ncts) ^ el))
    for r in rows:
        assert r["table"] in TABLE_FILE, r
    return rows


def freeze_batch(K, list_csv, screen_csv, topline, rnd, date):
    import freeze_rec1 as F
    from lumen.layers import drug_effect as de
    from lumen import provenance as pv
    assert K >= 2, "batch 1 uses the unchanged batch-1 path"
    ok = pv.verify_all(); assert all(ok.values()), ok
    rec1 = json.loads(REC1_FROZEN.read_text())
    w, T = rec1["_meta"]["fit"]["w_mixture"], rec1["_meta"]["fit"]["T_temperature_descriptive"]
    rows = batch_list(list_csv, screen_csv)
    dup = sorted({r["nct"] for r in rows} & already_frozen())
    assert not dup, f"already frozen in an earlier batch or W1: {dup}"
    p0s = {t: F.table_p0(de.table(t)) for t in TABLE_FILE}
    preds = {t: table_predictives(t) for t in TABLE_FILE}
    o2 = o2_predictives()
    rel = lambda p: str(pathlib.Path(p).resolve().relative_to(REPO))
    out = {"_meta": {
        "prereg": PREREG, "amendment": "experiments/lumen-bench/prospective/w3/AMENDMENT-W3-batchK.md",
        "item": "W3", "batch": K, "round": rnd,
        "event": "registered endpoint at registered visit, each active arm vs its own control, log OR (PREREG-W3 s6)",
        "inclusion": f"{rel(list_csv)} (eligible in {rel(screen_csv)})", "inclusion_md5": pv.md5(pathlib.Path(list_csv)),
        "excluded": [], "exclusion_screen": rel(topline),
        "sources_manifest": "experiments/lumen-bench/prospective/w3/sources/MANIFEST.tsv",
        "targets": f"{rel(list_csv)} (registry text; unknown -> unknown)",
        "rec1_params": {"w_mixture": w, "T_descriptive": T, "from": "frozen_REC1_2026-11-28.json"},
        "p0_nominal_control_rate": {t: {"median": round(v[0], 4), "n_trials": v[1]} for t, v in p0s.items()},
        "O1_inputs": "full-table late arms (<= 104 wk), as run_o1.freeze_w1", "O3_inputs": "as run_o3.freeze_w1, registry phase",
        "O2": {"note": "control-rate predictives for the TRUE control logit (no arm se2), trained on all O2 units of the stratum; "
                       "BICLA: not frozen (no BICLA control pool in RT-2/O2)", "by_table": o2},
        "assurance_formula": "Phi((M1 - 1.96 se_ant) / sqrt(sd^2 + se_ant^2)); se_ant = freeze_rec1.se_ant2(enrolment/n_arms, table median p0, M1)",
        "lumen_forecast_md5": pv.FROZEN["experiments/lumen-bench/lumen_forecast.py"],
        "tables_md5": {t: pv.FROZEN[de.TABLES[t]] for t in TABLE_FILE}}}
    for tr in rows:
        nct = tr["nct"]
        rec = json.loads((W3 / "sources" / f"{nct}.json").read_text())
        if rec.get("hasResults") is not False:       # PREREG-W3 s4: excluded and listed
            out["_meta"]["excluded"].append({"nct": nct, "reason": "CT.gov hasResults true at freeze"}); continue
        out[nct] = trial_record(rec, tr, p0s, preds, o2, w, T)
    return _write(out, W3 / f"frozen_W3_batch{K}_{date}.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--date", default="2026-11-28")
    ap.add_argument("--batch", type=int, default=1); ap.add_argument("--list"); ap.add_argument("--screen")
    ap.add_argument("--topline"); ap.add_argument("--round", type=int)
    a = ap.parse_args()
    if a.selftest:
        selftest()
    elif a.batch == 1:
        assert not (a.list or a.screen or a.topline or a.round), "batch 1 takes no list/screen/topline/round (unchanged path)"
        freeze(a.date)
    else:
        assert a.list and a.screen and a.topline and a.round, "--batch K needs --list --screen --topline --round"
        freeze_batch(a.batch, a.list, a.screen, a.topline, a.round, a.date)
