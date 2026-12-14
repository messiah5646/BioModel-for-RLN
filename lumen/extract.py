"""`lumen extract`: pre-committed CT.gov results extractor for the frozen sets (capability item C7, round 207).

Written on 2026-12-04, before any of the 38 frozen trials has posted results (rounds 199/203: 0 posted), so that the
first scoring run does not choose by hand which outcome measure, visit, control arm or arm index to use. It turns a
local CT.gov API v2 study JSON (fetched with scripts/provenance/fetch.sh and committed first) into the arm CSV that
`lumen score rec1|g1|w1ln|w1sle` reads, and flags every row a human must check in the `review` column.

The measure-selection rules are the committed ones, ported unchanged: SRI-4 / BICLA from
experiments/lumen-bench/sle/build_sle_table.py (P3, rounds 113-116) and CRR from
experiments/lumen-bench/resp_table/build_resp_table.py (Q17, round 107). `legacy_sle` / `legacy_crr` re-build the
committed sri4_table.csv, bicla_table.csv and resp_table.csv from the committed snapshot (positive control, tests).
Choices for the prospective path that no committed script made are in IMPL_NOTES (and
experiments/score/IMPLEMENTATION-NOTES.md, section C7). No network; reads the frozen JSONs and the local raw file only.
Procedural tool only: it applies fixed rules; the scoring run checks flagged rows, commits the CSV, then scores.
"""
from __future__ import annotations
import csv, gzip, io, json, math, re, unicodedata
from . import provenance
from .score import REC1_PATH, W3_PATHS, G1_PATHS
from .score_w1 import W1LN_PATH, W1SLE_PATH, W1SLE_C0, REQ_COLS

REPO = provenance.REPO
SETS = ("w1ln", "w1sle", "rec1", "w3", "g1")
OUT_COLS = REQ_COLS + ["visit_role", "results_first_posted", "review", "measure_index", "measure_index_control",
                       "measure_type", "measure_title", "from_percent", "group_active", "group_control"]

# ---------- rules ported unchanged from build_sle_table.py (P3) ----------
SRI = re.compile(r'SRI ?\(?4\)?|SRI-4|SLE Responder Index|Responder Index', re.I)
BIC = re.compile(r'BICLA|BILAG.{0,20}based (Composite|Combined)', re.I)
EXC_SLE = re.compile(r'[5-8]\)|SRI-?[5-8]|steroid|OCS|corticosteroid|prednis|sustain|time to|duration|interferon|IFN|test.?high|'
                     r'test.?low|modified|mSRI|subgroup|stratum|composite response|with no|without|and OCG|dose ≤|dose <=', re.I)
DROPG = re.compile(r'open-label|extension|\bLTE\b|long-term|safety follow|Part B|Part C|\(MEE\)|Cohort A|Phase 1b|pSS|'
                   r'Sj[oö]gren|Rheumatoid|\(RA\)|Main Study\) /', re.I)
_DOSE = re.compile(r'(\d+(\.\d+)?) ?(mg|mcg|µg|mg/kg)', re.I)


def has_dose(t) -> bool:  # parser fix 4 (round 115): a '0mg' placebo label is not a dose
    return any(float(m.group(1)) > 0 for m in _DOSE.finditer(t))


def weeks_sle(txt):
    m = re.search(r'(week|day|month)s?\s*(\d+)', txt or '', re.I)
    if m:
        u, v = m.group(1).lower(), int(m.group(2))
    else:  # parser fix 2 (round 115): 'N weeks/days/months' word order
        m = re.search(r'(\d+)\s*(week|day|month)s?\b', txt or '', re.I)
        if not m:
            return None
        u, v = m.group(2).lower(), int(m.group(1))
    return v if u == 'week' else round(v / 7) if u == 'day' else round(v * 52 / 12)


# ---------- rules ported unchanged from build_resp_table.py (Q17) ----------
INC = re.compile(r'complete (renal )?(response|remission)|\bCRR\b|\bCR\b', re.I)
EXC_CRR = re.compile(r'time to|duration|number of months|incidence|sustain|maintain|through|within those|steroid|prednison|corticosteroid|'
                     r'nephrotic|modified|mcrr|creatinine criteria|prr or|or prr|or crr|\(ri\) or|access definition|remaining|low dose', re.I)
CLS_OK = re.compile(r'^(CRR|CR\b|achieved response|responder|number of renal responders|week|day)', re.I)
CLS_BAD = re.compile(r'PRR|^PR\b|^NR|non-?responder|did not|PR -|NR -', re.I)


def weeks_crr(txt):
    m = re.search(r'(week|day|month)s?\s*(\d+)', txt, re.I)
    if not m:
        return None
    u, v = m.group(1).lower(), int(m.group(2))
    return v if u == 'week' else round(v / 7) if u == 'day' else round(v * 52 / 12)


def half_up(x):
    return int(math.floor(x + 0.5))


def _oms(study):
    return study.get('resultsSection', {}).get('outcomeMeasuresModule', {}).get('outcomeMeasures', [])


# ---------- candidate rows: (group title, week, r, N, measure index, type, title, from_percent) ----------

def cands_sle(study, ep):
    E = SRI if ep == "SRI-4" else BIC
    out = []
    for i, m in enumerate(_oms(study)):
        ttl = m['title']
        if not E.search(ttl):
            continue
        multi = E is SRI and re.search(r'SRI ?\(?4\)?', ttl) and any(
            re.search(r'SRI ?\(?4\)?|SRI-4', c.get('title', '')) for c in m.get('classes', []))
        if multi and not EXC_SLE.search(re.sub(r'SRI ?\(?[5-8]\)?', '', ttl)):
            pass  # parser fix 3 (round 115)
        elif EXC_SLE.search(ttl) and not (E is BIC and re.search(r'BICLA', ttl) and not EXC_SLE.search(ttl.replace('BICLA', ''))):
            continue
        if E is SRI and BIC.search(ttl):
            continue
        if m.get('paramType') not in ('COUNT_OF_PARTICIPANTS', 'NUMBER'):
            continue
        unit = (m.get('unitOfMeasure') or '').lower()
        pct = 'percent' in unit or m.get('paramType') == 'NUMBER' and 'participants' not in unit
        g = {x['id']: x['title'] for x in m.get('groups', [])}
        den = {c['groupId']: int(c['value']) for d in m.get('denoms', []) for c in d['counts']}
        for c in m.get('classes', []):
            ct = c.get('title', '')
            if multi and not re.search(r'SRI ?\(?4\)?|SRI-4', ct):
                continue
            if ct and re.search(r'non-?responder|did not|^no\b|not achiev', ct, re.I):
                continue
            wk = weeks_sle(ct) or weeks_sle(ttl) or weeks_sle(m.get('timeFrame', ''))
            if wk is None:
                continue
            for cat in c['categories']:
                if cat.get('title') and re.search(r'non-?responder|^no$|did not|not achiev', cat['title'], re.I):
                    continue
                for me in cat['measurements']:
                    v = me.get('value'); gid = me['groupId']
                    if v in (None, 'NA') or gid not in den or den[gid] == 0:
                        continue
                    N = den[gid]; r = half_up(float(v) * N / 100) if pct else int(float(v))
                    out.append((g[gid], wk, r, N, i, m['type'], ttl, int(bool(pct))))
    return out


def cands_crr(study, alias=None, strict=True):
    """strict=True reproduces build_resp_table.py exactly (KeyError on a measurement without denominator, as there);
    the prospective path uses strict=False and skips such cells."""
    out = []
    for i, m in enumerate(_oms(study)):
        ttl = m['title']
        if not (INC.search(ttl) or (alias is not None and alias.search(ttl))) or EXC_CRR.search(ttl):
            continue
        cls_titles = [c.get('title', '') for c in m.get('classes', [])]
        visit_in_class = any(weeks_crr(c) for c in cls_titles)
        if re.search(r'\bduring\b', ttl, re.I) and not re.search(r'\bat (week|day|month)', ttl, re.I) and not visit_in_class:
            continue  # cumulative 'ever'
        pct = 'percent' in (m.get('unitOfMeasure') or '').lower()
        if m.get('paramType') not in ('COUNT_OF_PARTICIPANTS', 'NUMBER'):
            continue
        g = {x['id']: x['title'] for x in m.get('groups', [])}
        den = {c['groupId']: int(c['value']) for d in m.get('denoms', []) for c in d['counts']}
        for c in m.get('classes', []):
            ct = c.get('title', '')
            if ct and (CLS_BAD.search(ct) or not CLS_OK.search(ct)):
                continue
            wk = weeks_crr(ct) or weeks_crr(ttl) or weeks_crr(m.get('timeFrame', ''))
            for cat in c['categories']:
                if cat.get('title') and CLS_BAD.search(cat['title']):
                    continue
                for me in cat['measurements']:
                    v = me.get('value')
                    if v in (None, 'NA'):
                        continue
                    if not strict and not den.get(me['groupId']):
                        continue
                    N = den[me['groupId']]; r = half_up(float(v) * N / 100) if pct else int(float(v))
                    out.append((g[me['groupId']], wk, r, N, i, m['type'], ttl, int(bool(pct))))
    return out


def _best(cands, arm_of):
    """Per (arm, week) keep the largest denominator, then PRIMARY, then the first measure (both committed scripts)."""
    best = {}
    for gt, wk, r, N, i, ty, ttl, pct in cands:
        a = arm_of(gt, wk)
        if a is None:
            continue
        k = (a, wk); sc = (N, ty == 'PRIMARY', -i)
        if k not in best or sc > best[k][0]:
            best[k] = (sc, r, N, i, ttl, ty, pct, gt)
    maxN = {}
    for (a, w), v in best.items():
        maxN[a] = max(maxN.get(a, 0), v[2])
    return best, maxN


# ---------- positive control: re-build the committed tables ----------

def legacy_sle(D, labels, excluded, ep):
    rows = []
    for nct, (lab, mol, tgt, cls) in labels.items():
        if nct in excluded or nct not in D:
            continue

        def arm_of(gt, wk):
            if DROPG.search(gt):
                return None
            is_ctrl = bool(re.search(r'placebo|\bPBO\b', gt, re.I)) and not has_dose(gt)
            if is_ctrl and re.search(r'followed by', gt, re.I) and wk > 24:
                return None
            return 'ctrl' if is_ctrl else re.sub(r'\s+', ' ', gt)[:60]
        best, maxN = _best(cands_sle(D[nct], ep), arm_of)
        for (a, w), v in sorted(best.items()):
            if a == 'ctrl':
                continue
            c = best.get(('ctrl', w))
            if c is None or v[2] < 0.5 * maxN[a] or c[2] < 0.5 * maxN['ctrl']:
                continue
            rows.append(dict(trial=lab, nct=nct, arm=a, molecule=mol, target=tgt, cls=cls, week=w, r_drug=v[1],
                             n_drug=v[2], r_ctrl=c[1], n_ctrl=c[2], measure_drug=v[3], measure_ctrl=c[3], title=v[4][:100]))
    return rows


def legacy_crr(D, nct_map, arms_map, alias_map):
    rows = []
    for t, nct in nct_map.items():
        def arm_of(gt, wk, t=t):
            return next((a for rx, a, mol in arms_map[t] if re.search(rx, gt)), None)
        best, maxN = _best(cands_crr(D[nct], alias_map.get(t)), arm_of)
        for (a, w), v in sorted(best.items(), key=lambda kv: (kv[0][0], -1 if kv[0][1] is None else kv[0][1])):
            if a == 'ctrl':
                continue
            c = best.get(('ctrl', w))
            if c is None or v[2] < 0.5 * maxN[a] or c[2] < 0.5 * maxN['ctrl']:
                continue
            rows.append(dict(trial=t, nct=nct, arm=a, week=w, r_drug=v[1], n_drug=v[2], r_ctrl=c[1], n_ctrl=c[2],
                             measure_drug=v[3], measure_ctrl=c[3]))
    return rows


# ---------- targets from the frozen sets (read only) ----------

_CMP = re.compile(r'^arm "(.+?)" vs control arm "(.+?)", endpoint (.+?) at (?:week (\d+)|the regist)', re.S)


def endpoint_of(txt: str) -> str:
    return "SRI-4" if "SRI" in txt else "BICLA" if "BICLA" in txt else "CRR"


def _load(rel):
    return json.loads((REPO / rel).read_text())


def _g1():
    out = {}
    for rel in G1_PATHS:
        for rec in _load(rel)["forecasts"]:
            if rec["forecaster"] != "L":
                continue
            m = _CMP.match(rec["comparison"])
            if not m:
                raise ValueError(f"G1 comparison not parseable: {rec['comparison'][:80]}")
            t = out.setdefault(rec["nct"], {"endpoint": endpoint_of(m.group(3)),
                                            "week": int(m.group(4)) if m.group(4) else None, "arms": []})
            t["arms"].append({"arm_index": int(rec["arm_index"]), "active_label": m.group(1), "control_label": m.group(2)})
    for t in out.values():
        t["arms"].sort(key=lambda a: a["arm_index"])
    return out


def _arms(nct, g1, controls, active=None):
    if nct in g1:
        return [dict(a) for a in g1[nct]["arms"]]
    if active and len(controls) == 1:
        return [{"arm_index": i, "active_label": a, "control_label": controls[0]} for i, a in enumerate(active)]
    return []


def targets(which: str) -> dict:
    """nct -> {endpoint, week (None = registered primary visit), arms [{arm_index, active_label, control_label}],
    controls [labels]}. arm_index = the G1 arm index where the trial is in G1 (0-based order of the source freeze's
    active arms), else the W3 active-arm order."""
    if which not in SETS:
        raise ValueError(f"set must be one of {SETS}")
    g1 = _g1()
    rec1 = {n: v for n, v in _load(REC1_PATH).items() if n.startswith("NCT")}
    sle = {n: v for n, v in _load(W1SLE_PATH).items() if n.startswith("NCT")}
    w3 = {}
    for rel in W3_PATHS:
        w3.update({n: v for n, v in _load(rel).items() if n.startswith("NCT")})
    ctl = lambda n: list(rec1.get(n, w3.get(n, {})).get("control_arms", []))

    def ln(n):
        wk = g1[n]["week"] if n in g1 else None
        return {"endpoint": "CRR", "week": wk, "arms": _arms(n, g1, ctl(n)), "controls": ctl(n)}

    def sl(n):
        return {"endpoint": endpoint_of(sle[n]["endpoint"]), "week": int(sle[n]["primary_week"]),
                "arms": _arms(n, g1, ctl(n)), "controls": ctl(n)}

    if which == "w1ln":
        return {n: ln(n) for n in _load(W1LN_PATH) if n.startswith("NCT")}
    if which == "w1sle":
        return {n: sl(n) for n in sle}
    if which == "rec1":
        return {n: (ln(n) if v["table"] == "ln" else sl(n)) for n, v in rec1.items()}
    if which == "w3":
        return {n: {"endpoint": endpoint_of(v["endpoint"]), "week": int(v["primary_week"]),
                    "arms": _arms(n, g1, v["control_arms"], v["active_arms"]), "controls": list(v["control_arms"])}
                for n, v in w3.items()}
    return {n: {**t, "controls": sorted({a["control_label"] for a in t["arms"]}), "arms": [dict(a) for a in t["arms"]]}
            for n, t in g1.items()}


# ---------- prospective extraction ----------

def norm(t: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", t or "")).strip().casefold()


def _is_placebo(gt):
    return bool(re.search(r'placebo|\bPBO\b', gt, re.I)) and not has_dose(gt) and not DROPG.search(gt)


def _primary_weeks(study, ep):
    E = {"SRI-4": SRI, "BICLA": BIC, "CRR": INC}[ep]
    po = study.get("protocolSection", {}).get("outcomesModule", {}).get("primaryOutcomes", [])
    return sorted({w for p in po if E.search(p.get("measure", ""))
                   for w in [weeks_sle(p.get("timeFrame", "")) or weeks_sle(p.get("measure", ""))] if w})


def extract_trial(study, target, early_weeks=()) -> dict:
    ps = study.get("protocolSection", {})
    nct = ps.get("identificationModule", {}).get("nctId", "")
    posted = (ps.get("statusModule", {}).get("resultsFirstPostDateStruct") or {}).get("date", "")
    out = {"nct": nct, "status": "NO_RESULTS", "rows": [], "unscorable": [], "notes": []}
    if not study.get("hasResults") or not _oms(study):
        return out
    ep = target["endpoint"]
    cands = cands_sle(study, ep) if ep in ("SRI-4", "BICLA") else cands_crr(study, strict=False)
    cands = [c for c in cands if c[1] is not None]
    if not cands:
        out["status"] = "NO_MATCH"
        out["unscorable"].append({"arm_index": None, "reason": f"no outcome measure matches the {ep} rules"})
        return out
    groups = list(dict.fromkeys(c[0] for c in cands))
    best, maxN = _best(cands, lambda gt, wk: gt)

    # controls: frozen label first, else the placebo rule (flagged)
    frozen_ctl = {norm(c) for c in target.get("controls", [])} | {norm(a["control_label"]) for a in target.get("arms", [])}
    by_norm = {}
    for g in groups:
        by_norm.setdefault(norm(g), g)
    ctl_groups = [g for g in groups if norm(g) in frozen_ctl]
    ctl_flag = ""
    if not ctl_groups:
        ctl_groups = [g for g in groups if _is_placebo(g)]
        ctl_flag = ("control picked by placebo rule (frozen control label not in results)" if frozen_ctl
                    else "control picked by placebo rule (no frozen control label)")

    # active arms
    arms = target.get("arms", [])
    act_pool = [g for g in groups if g not in ctl_groups and not DROPG.search(g)]
    mapped = []   # (arm_index, active_label, control_label or None, group, review)
    if arms:
        free_groups = list(act_pool); free_arms = []
        for a in arms:
            g = by_norm.get(norm(a["active_label"]))
            if g is not None and g in free_groups:
                free_groups.remove(g); mapped.append((a["arm_index"], a["active_label"], a["control_label"], g, ""))
            else:
                free_arms.append(a)
        if len(free_arms) == 1 and len(free_groups) == 1:
            a, g = free_arms[0], free_groups[0]
            mapped.append((a["arm_index"], a["active_label"], a["control_label"], g,
                           f"label differs: frozen '{a['active_label']}', results '{g}'"))
        else:
            for a in free_arms:
                out["unscorable"].append({"arm_index": a["arm_index"],
                                          "reason": f"no results group matches frozen arm '{a['active_label']}'"})
    else:
        for i, g in enumerate(act_pool):
            mapped.append((i, g, None, g, "arm_index by results order (no frozen arm list)"))

    # visit
    if target.get("week") is not None:
        wk, wk_flag = int(target["week"]), ""
    else:
        mg = {m[3] for m in mapped}
        have = sorted({w for (g, w) in best if g in mg})
        reg = [w for w in _primary_weeks(study, ep) if w in have]
        prim = sorted({w for (g, w), v in best.items() if g in mg and v[5] == "PRIMARY"})
        if len(reg) == 1:
            wk, wk_flag = reg[0], ""
        elif len(prim) == 1:
            wk, wk_flag = prim[0], ""
        elif len(have) == 1:
            wk, wk_flag = have[0], ""
        elif have:
            wk, wk_flag = have[-1], f"primary visit ambiguous: weeks {have}, latest taken"
        else:
            wk, wk_flag = None, ""

    def ctl_for(clabel):
        if clabel is not None:
            g = by_norm.get(norm(clabel))
            if g is not None and g in ctl_groups:
                return g, ""
        if len(ctl_groups) == 1:
            return ctl_groups[0], ctl_flag
        return None, f"ambiguous control: {ctl_groups}" if ctl_groups else "no control group in results"

    visits = [(wk, "primary", wk_flag)] + [(int(w), "early", "") for w in early_weeks]
    for ai, alab, clab, g, rflag in mapped:
        cg, cflag = ctl_for(clab)
        if cg is None:
            out["unscorable"].append({"arm_index": ai, "reason": cflag}); continue
        for w, role, wflag in visits:
            a, c = best.get((g, w)), best.get((cg, w))
            if w is None or a is None or c is None:
                out["unscorable"].append({"arm_index": ai, "visit_role": role, "reason": f"no {ep} row at week {w}"})
                continue
            if a[2] < 0.5 * maxN[g] or c[2] < 0.5 * maxN[cg]:
                out["unscorable"].append({"arm_index": ai, "visit_role": role, "reason":
                                          f"week {w}: denominator < 50% of the arm's largest (incomplete follow-up)"})
                continue
            review = "; ".join(x for x in (rflag, cflag, wflag) if x)
            out["rows"].append({"nct": nct, "arm_index": ai, "active_label": alab, "control_label": clab or cg,
                                "r_active": a[1], "n_active": a[2], "r_control": c[1], "n_control": c[2],
                                "source": "ctgov", "endpoint": ep, "week": w, "visit_role": role,
                                "results_first_posted": posted, "review": review, "measure_index": a[3],
                                "measure_index_control": c[3], "measure_type": a[5], "measure_title": a[4][:160],
                                "from_percent": int(a[6] or c[6]), "group_active": g, "group_control": cg})
    n_arms = len(arms) if arms else len(mapped)
    n_prim = len({r["arm_index"] for r in out["rows"] if r["visit_role"] == "primary"})
    out["status"] = "OK" if n_prim and n_prim >= n_arms else "PARTIAL" if n_prim else "NO_MATCH"
    return out


def load_raw(path) -> list:
    p = str(path)
    data = json.load(gzip.open(p, "rt") if p.endswith(".gz") else open(p))
    return data.get("studies", []) if isinstance(data, dict) else data


def extract_set(which: str, raw_path) -> dict:
    T = targets(which)
    studies = {s["protocolSection"]["identificationModule"]["nctId"]: s for s in load_raw(raw_path)}
    early = W1SLE_C0 if which in ("w1sle", "rec1") else {}
    rep = {"what": f"lumen extract {which} (C7, round 207): CT.gov results -> arm CSV for the scorer",
           "set": which, "raw": str(raw_path), "raw_md5": provenance.md5(raw_path), "n_targets": len(T),
           "n_with_results": 0, "trials": {}, "rows": [], "impl_notes": IMPL_NOTES}
    for n in sorted(T):
        if n not in studies:
            rep["trials"][n] = {"status": "NOT_IN_RAW"}; continue
        o = extract_trial(studies[n], T[n], early_weeks=(early[n],) if n in early else ())
        rep["n_with_results"] += o["status"] != "NO_RESULTS"
        rep["trials"][n] = {"status": o["status"], "n_rows": len(o["rows"]), "unscorable": o["unscorable"],
                            "n_review": sum(bool(r["review"]) for r in o["rows"])}
        rep["rows"] += o["rows"]
    return rep


def rows_csv(rows) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=OUT_COLS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in OUT_COLS})
    return buf.getvalue()


def text(rep) -> str:
    L = [f"lumen extract {rep['set']}: raw {rep['raw']} (md5 {rep['raw_md5'][:8]}); {rep['n_targets']} frozen trials, "
         f"{rep['n_with_results']} with results in the raw file; {len(rep['rows'])} arm rows, "
         f"{sum(bool(r['review']) for r in rep['rows'])} flagged for review"]
    for n, t in rep["trials"].items():
        if t["status"] != "NOT_IN_RAW":
            L.append(f"  {n}: {t['status']} rows {t.get('n_rows', 0)} review {t.get('n_review', 0)} "
                     f"unscorable {len(t.get('unscorable', []))}")
    L.append("Check every flagged row against the registry page, commit the CSV with its fetch.sh manifest, then run "
             "`lumen score ...`. Procedural tool; not clinical guidance.")
    return "\n".join(L)


IMPL_NOTES = [
    "Measure rules: SRI-4/BICLA = build_sle_table.py (P3) and CRR = build_resp_table.py (Q17), ported unchanged "
    "(tests rebuild the committed sri4/bicla/resp tables); per (group, week) the largest denominator, then PRIMARY, "
    "then the first measure; percent values -> counts by half-up rounding of pct x N / 100 (flag from_percent).",
    "CRR has no trial-specific ALIAS in the prospective path: a trial whose CRR measure is not titled 'complete "
    "response/remission'/'CRR'/'CR' (e.g. NCT07678203 'KDIGO renal remission') comes back NO_MATCH and is extracted "
    "by hand, as Q17 did for AURORA.",
    "Control arm: the results group whose title equals (NFKC, case- and whitespace-normalised) the frozen control "
    "label; if none, the single group matching the P3 placebo rule (placebo/PBO, no dose, not an extension group), "
    "flagged; two or more candidates -> unscorable 'ambiguous control', never a guess.",
    "Active arm: the results group whose normalised title equals the frozen active label (G1 comparison labels; W3 "
    "active_arms); if exactly one frozen arm and one results group are left unmatched they are paired and flagged "
    "'label differs'; otherwise the arm is unscorable. A trial with no frozen arm list gets arm_index by results "
    "order, flagged.",
    "Visit: the frozen week when the freeze stores one; else (W1-LN/REC1 LN, 'registered primary visit') the single "
    "week of a registered primary outcome matching the endpoint, else the single week of PRIMARY-type measures, else "
    "the only week; several -> the latest week, flagged 'primary visit ambiguous'.",
    "A visit where an arm's denominator is < 50% of that arm's largest denominator is dropped (both committed "
    "scripts' rule) and listed as unscorable.",
    "W1-SLE C0 slots (ianalumab NCT05639114 / NCT05624749): an 'early' row at week 36 is extracted as well.",
    "Every row carries source=ctgov; paper or press-release counts are added by hand with their own source tag.",
]
