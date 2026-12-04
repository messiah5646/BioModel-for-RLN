"""`lumen gates`: re-open gate watcher (capability item C1, round 199).

Every rule-8 settlement and parked item has a re-open condition. The ones that are a count of ClinicalTrials.gov
records are checked here in one command:
  frozen gates  count trials in a committed prospective freeze whose registry record now has posted results
  design gates  count NEW trials that pass the G2/G4 mechanical catalogue rule (results posted, placebo/SoC
                control, kidney primary) and were not results-posted in the committed raw catalogue
The watcher reads ONLY registry status/design fields (hasResults, dates, status, arms, primary-outcome titles).
It never requests resultsSection, so it cannot see an outcome value. A crossed gate means "the next run should do
the scoring/adjudication named in `then`"; it is not a result. hasResults is an upper bound on "scorable"
(extraction may fail; a topline in a paper can also count and is not seen here).
Gates that are not CT.gov counts are listed as manual with the weekly item that checks them.
Procedural tool only: no evidence labels, no slot status change.
"""
from __future__ import annotations
import datetime, json, re, urllib.parse, urllib.request
from . import provenance

REPO = provenance.REPO
API = "https://clinicaltrials.gov/api/v2/studies"
STATUS_FIELDS = "NCTId,HasResults,ResultsFirstPostDate,OverallStatus,PrimaryCompletionDate"
DESIGN_FIELDS = ("protocolSection.identificationModule,protocolSection.statusModule,protocolSection.designModule,"
                 "protocolSection.armsInterventionsModule,protocolSection.outcomesModule.primaryOutcomes,hasResults")
DESIGN_CONDS = {"IgAN": "IgA nephropathy", "DKD": "diabetic kidney disease OR diabetic nephropathy"}
DESIGN_RAW = {"IgAN": "experiments/g2-igan/raw/IgA_nephropathy.json", "DKD": "experiments/g4-dkd/raw/DKD_p1.json"}

P = "experiments/lumen-bench/prospective/"
FROZEN_SETS = [
    {"id": "W1-LN", "path": P + "w1/w1_frozen_2026-11-21.json"},
    {"id": "W1-SLE", "path": P + "w1-sle/frozen_2026-11-26.json"},
    {"id": "REC1", "path": P + "rec1/frozen_REC1_2026-11-28.json"},
    {"id": "W3-batch1", "path": P + "w3/frozen_W3_batch1_2026-11-28.json"},
    {"id": "G1", "path": "experiments/g1-reasoning/frozen_G1_2026-12-04.json"},
]
POOLED_P = ["W1-LN", "W1-SLE", "W3-batch1"]  # PREREG-W3 s1: P = W1-LN + W1-SLE + every W3 batch (add new batches here)

# (gate id, frozen set or "P", threshold, what the next run does, source of the rule)
FROZEN_GATES = [
    ("W1-LN scoring due", "W1-LN", 1, "score the reporting LN trial(s) against w1_frozen (W1 weekly)", "W1 item"),
    ("W1-SLE decision look", "W1-SLE", 5, "score frozen_2026-11-26 per PREREG-W1-SLE", "PREREG-W1-SLE"),
    ("REC1 decision look", "REC1", 5, "score frozen_REC1 per PREREG-REC1 s6-s9", "PREREG-REC1"),
    ("REC1 SWITCH look", "REC1", 10, "REC1 SWITCH rule may fire", "PREREG-REC1"),
    ("G1 decision look", "G1", 20, "score frozen_G1 (L, LP vs P1, B, 0.5) per PREREG-G1", "PREREG-G1"),
    ("G1 final look", "G1", 50, "G1 final look (needs later G1 batches: only 36 frozen)", "PREREG-G1 s8"),
    ("early-read-out re-open (upper bound)", "P", 5, "check which reporting trials give both registered visits", "rule 8 / PREREG-W3 s8"),
    ("O2 re-open look", "P", 20, "recompute O2 on P per PREREG-W3 s8-s9", "PREREG-W3 s8"),
    ("CAL1 / O1 / O3 re-open look", "P", 50, "recompute CAL1, O1, O3 on P per PREREG-W3 s8-s9", "PREREG-W3 s8"),
]
DESIGN_GATES = [
    ("G2b IgAN re-open", "IgAN", 2, "adjudicate + extract new IgAN trials; G2b needs >= 8 scored (amend PREREG-G2 first)", "G2b item"),
    ("G4 DKD re-open", "DKD", 10, "adjudicate new DKD trials; re-open G4 only with >= 10 new results-posted", "round 198"),
]
MANUAL_GATES = [
    ("cell_state re-open", "harmonisable open paired pre/post-therapy sc lupus set >= 30 patients, or a new data type", "W2 weekly"),
    ("ZUMA-1 transfer (VC-T2)", "a harmonisable ZUMA-1 gene order", "experiments/vc-transfer/FORMAT-CHECK.md"),
    ("patient_state consumer", "open IFN-stratified response data with interaction power >= 0.80", "round 196"),
    ("P6 plasma-cell reservoir", ">= 8 CD19/CD20-only-depleted patients x >= 3 post-treatment titres, open", "W2 weekly"),
    ("Q9 urine flare", "open patient-level longitudinal urine data with flare labels", "Q9 blocked"),
]

NCT = re.compile(r"^NCT\d{8}$")


def frozen_ncts(path) -> set:
    d = json.loads(pathlib_read(path))
    out = {k for k in d if NCT.match(k)}
    fc = d.get("forecasts")
    if isinstance(fc, dict):
        out |= {k for k in fc if NCT.match(k)}
    elif isinstance(fc, list):
        out |= {r["nct"] for r in fc if isinstance(r, dict) and NCT.match(str(r.get("nct", "")))}
    return out


def pathlib_read(path) -> str:
    from pathlib import Path
    p = Path(path)
    return (p if p.is_absolute() else REPO / p).read_text()


def pooled_P() -> set:
    s = {x["id"]: x for x in FROZEN_SETS}
    out = set()
    for k in POOLED_P:
        out |= frozen_ncts(s[k]["path"])
    return out


def qualifies(study) -> bool:
    """Mechanical rule of experiments/g2-igan/catalogue_g2.py (= catalogue_g4.py), unchanged."""
    p = study["protocolSection"]
    arms = p.get("armsInterventionsModule", {}).get("armGroups", [])
    types = [a.get("type", "") for a in arms]
    prim = " | ".join(o.get("measure", "") for o in p.get("outcomesModule", {}).get("primaryOutcomes", []))
    ctrl = "PLACEBO_COMPARATOR" in types or "SHAM_COMPARATOR" in types
    soc = (not ctrl) and ("NO_INTERVENTION" in types or any(
        re.search(r"standard|supportive|usual|conventional|optimi[sz]ed", a.get("label", "") + a.get("description", ""), re.I)
        for a in arms if a.get("type") == "ACTIVE_COMPARATOR"))
    kid = bool(re.search(r"protein|UPCR|UPC|albumin|eGFR|GFR|creatinine|kidney failure|ESRD|ESKD|renal", prim, re.I))
    return bool(study.get("hasResults", False)) and (ctrl or soc) and kid


def _nct(study) -> str:
    return study["protocolSection"]["identificationModule"]["nctId"]


def new_qualifying(current, baseline) -> list:
    seen = {_nct(s) for s in baseline if s.get("hasResults", False)}
    return sorted(_nct(s) for s in current if qualifies(s) and _nct(s) not in seen)


def crossed(count: int, threshold: int) -> bool:
    return count >= threshold


def status_url(ncts, page_token=None) -> str:
    q = {"filter.ids": ",".join(sorted(ncts)), "fields": STATUS_FIELDS, "pageSize": 1000, "format": "json"}
    if page_token:
        q["pageToken"] = page_token
    return API + "?" + urllib.parse.urlencode(q)


def design_url(cond, page_token=None) -> str:
    q = {"query.cond": cond, "filter.advanced": "AREA[DesignAllocation]RANDOMIZED AND AREA[StudyType]INTERVENTIONAL",
         "fields": DESIGN_FIELDS, "pageSize": 1000, "format": "json"}
    if page_token:
        q["pageToken"] = page_token
    return API + "?" + urllib.parse.urlencode(q)


def ctgov_fetch(kind, arg) -> dict:
    """Live fetch, all pages. kind 'status' -> arg = NCT ids; kind 'design' -> arg = 'IgAN' | 'DKD'."""
    studies, token = [], None
    while True:
        url = status_url(arg, token) if kind == "status" else design_url(DESIGN_CONDS[arg], token)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lumen-gates"}), timeout=60) as r:
            d = json.loads(r.read())
        studies += d.get("studies", [])
        token = d.get("nextPageToken")
        if not token:
            return {"studies": studies}


def report(fetch=ctgov_fetch) -> dict:
    sets = {s["id"]: frozen_ncts(s["path"]) for s in FROZEN_SETS}
    sets["P"] = pooled_P()
    allncts = set().union(*sets.values())
    st = fetch("status", sorted(allncts))["studies"]
    reported = {_nct(s) for s in st if s.get("hasResults", False)}
    gates, hit = [], []
    for gid, sid, thr, then, src in FROZEN_GATES:
        r = sorted(sets[sid] & reported)
        g = {"id": gid, "kind": "frozen", "set": sid, "n_frozen": len(sets[sid]), "count": len(r), "threshold": thr,
             "crossed": crossed(len(r), thr), "reported_ncts": r, "then": then, "rule": src}
        gates.append(g)
        hit += [gid] if g["crossed"] else []
    for gid, dis, thr, then, src in DESIGN_GATES:
        base = json.loads(pathlib_read(DESIGN_RAW[dis]))["studies"]
        new = new_qualifying(fetch("design", dis)["studies"], base)
        g = {"id": gid, "kind": "design", "disease": dis, "count": len(new), "threshold": thr,
             "crossed": crossed(len(new), thr), "new_mechanical_ncts": new, "then": then, "rule": src,
             "baseline": DESIGN_RAW[dis]}
        gates.append(g)
        hit += [gid] if g["crossed"] else []
    for gid, cond, where in MANUAL_GATES:
        gates.append({"id": gid, "kind": "manual", "condition": cond, "checked_by": where})
    return {"what": "lumen gates: CT.gov-countable re-open conditions (status/design fields only; no outcome values)",
            "checked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "n_status_records": len(st), "n_frozen_with_results": len(reported & allncts),
            "crossed": hit, "gates": gates}


def text(rep: dict) -> str:
    lines = [f"lumen gates ({rep['checked_utc']}): {len(rep['crossed'])} crossed. Status fields only; no outcome values read."]
    for g in rep["gates"]:
        if g["kind"] == "manual":
            lines.append(f"  [manual ] {g['id']}: {g['condition']} (checked by {g['checked_by']})")
        else:
            mark = "CROSSED" if g["crossed"] else "waiting"
            extra = f" of {g['n_frozen']} frozen" if g["kind"] == "frozen" else " new mechanical candidates"
            lines.append(f"  [{mark}] {g['id']}: {g['count']}{extra}, threshold {g['threshold']}"
                         + (f" -> {g['then']}" if g["crossed"] else ""))
    return "\n".join(lines)
