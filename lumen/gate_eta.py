"""`lumen gates --eta`: gate ETA projector (capability item C4, round 203).

For each frozen-set gate of `lumen gates`, project when it can plausibly be crossed.
  history   CT.gov interventional lupus trials, status fields only (primary completion, results first posted,
            hasResults, lead sponsor class, overall status); COMPLETED/TERMINATED with primary completion in
            2008-01-01..2024-12-31. Lag = results first posted - primary completion, censored at the fetch date
            when unposted.
  curve     Kaplan-Meier of that lag per sponsor class (INDUSTRY vs other; a class with < 30 trials uses the pooled
            curve). The curve's plateau is the share that never posts.
  project   for every frozen trial not yet posted, draw a post date from the curve conditional on no post by today
            (registered primary completion taken as is: no slip, so optimistic). A gate with threshold k is crossed
            on the k-th earliest post date in its set.
Reads only registry status fields; never resultsSection. hasResults is an upper bound on "scorable" (extraction may
fail) and a topline in a paper can also count (not seen here). Procedural tool only: no evidence labels, no slot change.
"""
from __future__ import annotations
import bisect, datetime as dt, json, random, statistics, urllib.parse
from . import gates

API = gates.API
FIELDS = "NCTId,HasResults,ResultsFirstPostDate,PrimaryCompletionDate,LeadSponsorClass,OverallStatus"
WINDOW = (dt.date(2008, 1, 1), dt.date(2024, 12, 31))
STATUSES = {"COMPLETED", "TERMINATED"}
MIN_STRATUM = 30
HORIZON = dt.date(2030, 12, 31)
CUTOFFS = [dt.date(2026, 12, 31), dt.date(2027, 12, 31), dt.date(2028, 12, 31)]
DRAWS, SEED = 4000, 20261204


def history_url(page_token=None) -> str:
    q = {"query.cond": "lupus", "filter.advanced": "AREA[StudyType]INTERVENTIONAL", "fields": FIELDS,
         "pageSize": 1000, "format": "json"}
    if page_token:
        q["pageToken"] = page_token
    return API + "?" + urllib.parse.urlencode(q)


def status_url(ncts, page_token=None) -> str:
    q = {"filter.ids": ",".join(sorted(ncts)), "fields": FIELDS, "pageSize": 1000, "format": "json"}
    if page_token:
        q["pageToken"] = page_token
    return API + "?" + urllib.parse.urlencode(q)


def pdate(s):
    if not s:
        return None
    p = s.split("-")
    return dt.date(int(p[0]), int(p[1]), int(p[2]) if len(p) > 2 else 15)


def _fields(s):
    p = s["protocolSection"]
    sm = p.get("statusModule", {})
    cls = p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("class", "")
    return {"nct": p["identificationModule"]["nctId"], "status": sm.get("overallStatus", ""),
            "pcd": pdate(sm.get("primaryCompletionDateStruct", {}).get("date")),
            "res": pdate(sm.get("resultsFirstPostDateStruct", {}).get("date")),
            "posted": bool(s.get("hasResults", False)),
            "cls": "INDUSTRY" if cls == "INDUSTRY" else "OTHER"}


def parse_history(studies, asof) -> list:
    out = []
    for s in studies:
        f = _fields(s)
        if f["status"] not in STATUSES or f["pcd"] is None or not (WINDOW[0] <= f["pcd"] <= WINDOW[1]):
            continue
        ev = f["posted"] and f["res"] is not None
        lag = ((f["res"] if ev else asof) - f["pcd"]).days
        out.append({"nct": f["nct"], "lag": max(lag, 0), "event": ev, "cls": f["cls"]})
    return out


def kaplan_meier(lags, events) -> list:
    """[(t, S(t))] at each event time; S is right-continuous."""
    pairs = sorted(zip(lags, events))
    n, out, s, i = len(pairs), [], 1.0, 0
    while i < len(pairs):
        t = pairs[i][0]
        d = sum(1 for x in pairs[i:] if x[0] == t and x[1])
        c = sum(1 for x in pairs[i:] if x[0] == t)
        if d:
            s *= (n - d) / n
            out.append((t, s))
        n -= c
        i += c
    return out


def surv(km, t) -> float:
    ts = [x[0] for x in km]
    k = bisect.bisect_right(ts, t)
    return 1.0 if k == 0 else km[k - 1][1]


def strata(hist) -> dict:
    pooled = kaplan_meier([r["lag"] for r in hist], [r["event"] for r in hist])
    out = {"_pooled_for": []}
    for c in ("INDUSTRY", "OTHER"):
        rs = [r for r in hist if r["cls"] == c]
        if len(rs) < MIN_STRATUM:
            out[c] = pooled
            out["_pooled_for"].append(c)
        else:
            out[c] = kaplan_meier([r["lag"] for r in rs], [r["event"] for r in rs])
    return out


def sample_post(pcd, today, km, rng):
    """Post date drawn from the KM conditional on no post by today; None = never (plateau)."""
    e = max((today - pcd).days, 0)
    se = surv(km, e)
    if se <= 0:
        return None
    target = rng.random() * se
    for t, s in km:
        if t > e and s <= target:
            return pcd + dt.timedelta(days=t)
    return None


def project(gate_list, sets, trials, kms, today, cutoffs, draws=DRAWS, seed=SEED) -> list:
    rng = random.Random(seed)
    order = sorted(set().union(*[sets[sid] for _, sid, _ in gate_list]) & set(trials))
    sims = []
    for _ in range(draws):
        d = {}
        for n in order:
            t = trials[n]
            d[n] = dt.date.min if t["posted"] else (None if t["pcd"] is None else sample_post(t["pcd"], today, kms[t["cls"]], rng))
        sims.append(d)
    out = []
    for gid, sid, thr in gate_list:
        ncts = [n for n in order if n in sets[sid]]
        posted = sum(trials[n]["posted"] for n in ncts)
        cross = []
        for d in sims:
            ds = sorted(x for x in (d[n] for n in ncts) if x is not None)
            cross.append(ds[thr - 1] if len(ds) >= thr else None)
        p_by = {c.isoformat(): round(sum(1 for x in cross if x is not None and x <= c) / draws, 3) for c in cutoffs}
        if posted >= thr:
            med = "already crossed"
        else:
            key = sorted((x if x is not None else dt.date.max) for x in cross)
            m = key[(draws - 1) // 2]
            med = "not by 2030" if m > HORIZON else m.isoformat()
        out.append({"id": gid, "set": sid, "threshold": thr, "n_frozen": len(ncts), "n_posted_now": posted,
                    "n_no_pcd": sum(trials[n]["pcd"] is None for n in ncts), "p_by": p_by, "median": med,
                    "p_never_by_2030": round(sum(1 for x in cross if x is None or x > HORIZON) / draws, 3)})
    return out


def km_summary(km) -> dict:
    return {"S_365": round(surv(km, 365), 3), "S_730": round(surv(km, 730), 3), "S_1095": round(surv(km, 1095), 3),
            "plateau_never_posts": round(km[-1][1] if km else 1.0, 3),
            "median_lag_days": next((t for t, s in km if s <= 0.5), None)}


def report(history_studies, status_studies, today) -> dict:
    hist = parse_history(history_studies, today)
    kms = strata(hist)
    trials = {}
    for s in status_studies:
        f = _fields(s)
        trials[f["nct"]] = {"pcd": f["pcd"], "cls": f["cls"], "posted": f["posted"]}
    sets = {s["id"]: gates.frozen_ncts(s["path"]) for s in gates.FROZEN_SETS}
    sets["P"] = gates.pooled_P()
    gl = [(gid, sid, thr) for gid, sid, thr, _, _ in gates.FROZEN_GATES]
    missing = sorted(set().union(*sets.values()) - set(trials))
    rows = project(gl, sets, trials, kms, today, CUTOFFS)
    by_cls = {c: sum(1 for r in hist if r["cls"] == c) for c in ("INDUSTRY", "OTHER")}
    ev_cls = {c: sum(1 for r in hist if r["cls"] == c and r["event"]) for c in ("INDUSTRY", "OTHER")}
    return {"what": "lumen gates --eta: projected crossing of frozen-set re-open gates (status fields only; no outcome values)",
            "today": today.isoformat(), "draws": DRAWS, "seed": SEED,
            "history": {"n": len(hist), "n_by_class": by_cls, "n_posted_by_class": ev_cls,
                        "window": [WINDOW[0].isoformat(), WINDOW[1].isoformat()], "statuses": sorted(STATUSES),
                        "pooled_for": kms["_pooled_for"],
                        "km": {c: km_summary(kms[c]) for c in ("INDUSTRY", "OTHER")}},
            "frozen_trials_missing_from_registry": missing,
            "frozen_trials_by_class": {c: sum(1 for t in trials.values() if t["cls"] == c) for c in ("INDUSTRY", "OTHER")},
            "caveats": ["registered primary completion taken as is (no slip): optimistic",
                        "hasResults is an upper bound on scorable; paper toplines also count and are not modelled",
                        "history = lupus trials 2008-2024; reporting practice may differ for the frozen trials"],
            "gates": rows}


def fetch_all(url_fn, arg=None) -> dict:
    import urllib.request
    studies, token = [], None
    while True:
        url = url_fn(arg, token) if arg is not None else url_fn(token)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lumen-gates-eta"}), timeout=60) as r:
            d = json.loads(r.read())
        studies += d.get("studies", [])
        token = d.get("nextPageToken")
        if not token:
            return {"studies": studies}


def run(raw=None) -> dict:
    """raw = directory with committed fetch.sh pages (history_p*.json, status.json, MANIFEST.tsv); None = live."""
    import pathlib
    if raw:
        d = pathlib.Path(raw)
        if not d.is_absolute():
            d = gates.REPO / d
        hist = [s for f in sorted(d.glob("history_p*.json")) for s in json.loads(f.read_text())["studies"]]
        st = json.loads((d / "status.json").read_text())["studies"]
        man = (d / "MANIFEST.tsv").read_text().strip().split("\n")[1:]
        today = dt.date.fromisoformat(min(l.split("\t")[0][:10] for l in man))
        src = str(d.relative_to(gates.REPO))
    else:
        allncts = set().union(*[gates.frozen_ncts(s["path"]) for s in gates.FROZEN_SETS])
        hist = fetch_all(history_url)["studies"]
        st = fetch_all(status_url, sorted(allncts))["studies"]
        today, src = dt.datetime.now(dt.timezone.utc).date(), "live CT.gov API v2"
    rep = report(hist, st, today)
    rep["source"] = src
    return rep


def text(rep) -> str:
    h = rep["history"]
    L = [f"lumen gates --eta ({rep['today']}): history n {h['n']} lupus trials (industry {h['n_by_class']['INDUSTRY']}, "
         f"posted {h['n_posted_by_class']['INDUSTRY']}; other {h['n_by_class']['OTHER']}, posted {h['n_posted_by_class']['OTHER']})"]
    for c, k in h["km"].items():
        L.append(f"  lag curve {c}: unposted at 1y {k['S_365']}, 2y {k['S_730']}, 3y {k['S_1095']}; never-posts plateau "
                 f"{k['plateau_never_posts']}; median lag {k['median_lag_days']} d")
    cs = list(rep["gates"][0]["p_by"]) if rep["gates"] else []
    L.append("  gate                                   thr  frozen posted  " + "  ".join(f"P<={c[:4]}" for c in cs) + "  median")
    for g in rep["gates"]:
        L.append(f"  {g['id'][:38]:38s} {g['threshold']:>3d} {g['n_frozen']:>7d} {g['n_posted_now']:>6d}  "
                 + "  ".join(f"{g['p_by'][c]:>6.2f}" for c in cs) + f"  {g['median']}")
    L.append("  Optimistic (no completion slip; hasResults = upper bound on scorable). Procedural, not a result.")
    return "\n".join(L)
