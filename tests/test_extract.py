"""C7 (round 207): `lumen extract`, the pre-committed CT.gov results extractor for the frozen sets.
Written and committed BEFORE lumen/extract.py. No frozen trial has posted results (0/38, rounds 199/203); the only
real outcome data used here is the committed historical snapshot data/real/ctgov/lupus_with_results.json.gz, already
analysed in rounds 107 (resp_table.csv) and 113-116 (P3 sri4/bicla tables). Every other test uses synthetic
CT.gov-shaped studies invented here. No network.

What the tests pin down:
1. Positive control: the extractor's ported rules reproduce the committed tables row for row (same regexes as the
   committed scripts, checked by pattern string).
2. Prospective path (frozen set -> arm CSV in the scorers' schema): percent -> count (half up), non-responder classes
   dropped, placebo-with-dose is not a control, frozen endpoint + week chosen, registered primary visit used when the
   freeze stores no week, < 50% denominator visit dropped, wrong endpoint -> NO_MATCH, no results -> NO_RESULTS,
   ambiguous control or relabelled arm -> a review flag (never a silent guess).
3. Targets load from all five freezes; output CSV is accepted by both scorers; no network; write-once CLI."""
import csv, gzip, io, json, pathlib, socket
import pytest
from lumen import extract as X, provenance, score, score_w1

REPO = provenance.REPO
RAW = REPO / "data/real/ctgov/lupus_with_results.json.gz"
SLE_SCRIPT = REPO / "experiments/lumen-bench/sle/build_sle_table.py"
LN_SCRIPT = REPO / "experiments/lumen-bench/resp_table/build_resp_table.py"


def _defs(script, marker):
    """Definitions part of a committed builder script (everything before it opens the data file)."""
    ns = {}
    exec(compile(script.read_text().split(marker)[0], str(script), "exec"), ns)
    return ns


@pytest.fixture(scope="module")
def D():
    return {s["protocolSection"]["identificationModule"]["nctId"]: s for s in json.load(gzip.open(RAW))}


def _csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


KEY = ["nct", "arm", "week", "r_drug", "n_drug", "r_ctrl", "n_ctrl", "measure_drug", "measure_ctrl"]


def _keys(rows):
    return sorted(tuple(str(r[k]) for k in KEY) for r in rows)


# ---------- 1. positive control on committed tables ----------

def test_regexes_are_the_committed_ones():
    s = _defs(SLE_SCRIPT, "\nD = {")
    l = _defs(LN_SCRIPT, "\nD={")
    assert X.SRI.pattern == s["SRI"].pattern and X.BIC.pattern == s["BIC"].pattern
    assert X.EXC_SLE.pattern == s["EXC"].pattern and X.DROPG.pattern == s["DROPG"].pattern
    assert X.INC.pattern == l["INC"].pattern and X.EXC_CRR.pattern == l["EXC"].pattern
    assert X.CLS_OK.pattern == l["CLS_OK"].pattern and X.CLS_BAD.pattern == l["CLS_BAD"].pattern


@pytest.mark.parametrize("ep,table,n", [("SRI-4", "sri4_table.csv", 119), ("BICLA", "bicla_table.csv", 83)])
def test_reproduces_committed_sle_tables(D, ep, table, n):
    s = _defs(SLE_SCRIPT, "\nD = {")
    rows = X.legacy_sle(D, s["LABELS"], s["EXCLUDED"], ep)
    want = _csv(REPO / "experiments/lumen-bench/sle" / table)
    assert len(want) == n
    assert _keys(rows) == _keys(want)


def test_reproduces_committed_crr_table(D):
    l = _defs(LN_SCRIPT, "\nD={")
    rows = X.legacy_crr(D, l["NCT"], l["ARMS"], l["ALIAS"])
    want = _csv(REPO / "experiments/lumen-bench/resp_table.csv")
    assert len(want) == 43
    assert _keys(rows) == _keys(want)


# ---------- synthetic CT.gov-shaped studies ----------

def _study(nct, groups, measures, primary=(), posted="2027-05-03"):
    """groups: [(gid, title)]; measures: dicts with title, classes [(class_title, [(cat_title, {gid: value})])],
    denoms {gid: N}, and optional type/paramType/unit/timeFrame."""
    oms = []
    for m in measures:
        oms.append({"type": m.get("type", "PRIMARY"), "title": m["title"], "timeFrame": m.get("timeFrame", ""),
                    "paramType": m.get("paramType", "COUNT_OF_PARTICIPANTS"),
                    "unitOfMeasure": m.get("unit", "Participants"),
                    "groups": [{"id": g, "title": t} for g, t in groups],
                    "denoms": [{"units": "Participants",
                                "counts": [{"groupId": g, "value": str(v)} for g, v in m["denoms"].items()]}],
                    "classes": [{"title": ct, "categories": [{"title": cat, "measurements": [
                        {"groupId": g, "value": str(v)} for g, v in vals.items()]} for cat, vals in cats]}
                                for ct, cats in m["classes"]]})
    return {"protocolSection": {"identificationModule": {"nctId": nct},
                                "statusModule": {"resultsFirstPostDateStruct": {"date": posted}},
                                "outcomesModule": {"primaryOutcomes": [{"measure": p, "timeFrame": tf}
                                                                       for p, tf in primary]}},
            "resultsSection": {"outcomeMeasuresModule": {"outcomeMeasures": oms}}, "hasResults": True}


def _sri(week, vals, denoms, **kw):
    return dict(title=f"Percentage of Participants Achieving SRI-4 Response at Week {week}", classes=[("", [("", vals)])],
                denoms=denoms, **kw)


TGT_SLE = {"endpoint": "SRI-4", "week": 24, "controls": ["Placebo"],
           "arms": [{"arm_index": 0, "active_label": "Drug X", "control_label": "Placebo"}]}


def test_percent_to_count_half_up():
    st = _study("NCT00000001", [("A", "Drug X"), ("B", "Placebo")],
                [_sri(24, {"A": 50.5, "B": 33.3}, {"A": 101, "B": 99}, paramType="NUMBER", unit="percentage of participants")])
    out = X.extract_trial(st, TGT_SLE)
    (r,) = out["rows"]
    assert (r["r_active"], r["n_active"], r["r_control"], r["n_control"]) == (51, 101, 33, 99)  # 51.005 -> 51; 32.967 -> 33
    assert r["from_percent"] == 1 and r["review"] == ""
    assert out["status"] == "OK"


def test_nonresponder_class_dropped_and_counts_kept():
    m = dict(title="Number of Participants With SRI-4 Response at Week 24",
             classes=[("", [("Responder", {"A": 40, "B": 30}), ("Non-responder", {"A": 60, "B": 70})])],
             denoms={"A": 100, "B": 100})
    (r,) = X.extract_trial(_study("NCT00000002", [("A", "Drug X"), ("B", "Placebo")], [m]), TGT_SLE)["rows"]
    assert (r["r_active"], r["r_control"]) == (40, 30)


def test_placebo_with_dose_is_not_control():
    tgt = {"endpoint": "SRI-4", "week": 24, "controls": [], "arms": []}
    st = _study("NCT00000003", [("A", "Placebo then Drug 10 mg"), ("B", "Placebo")],
                [_sri(24, {"A": 45, "B": 30}, {"A": 100, "B": 100})])
    (r,) = X.extract_trial(st, tgt)["rows"]
    assert r["group_control"] == "Placebo" and r["group_active"] == "Placebo then Drug 10 mg"
    assert "results order" in r["review"]                       # no frozen arm list -> flagged


def test_frozen_week_is_used():
    st = _study("NCT00000004", [("A", "Drug X"), ("B", "Placebo")],
                [_sri(12, {"A": 20, "B": 10}, {"A": 100, "B": 100}), _sri(24, {"A": 45, "B": 30}, {"A": 100, "B": 100}),
                 _sri(52, {"A": 50, "B": 31}, {"A": 100, "B": 100})])
    (r,) = X.extract_trial(st, TGT_SLE)["rows"]
    assert r["week"] == 24 and r["r_active"] == 45


def test_registered_primary_visit_when_freeze_has_no_week():
    tgt = {"endpoint": "CRR", "week": None, "controls": ["Placebo"],
           "arms": [{"arm_index": 0, "active_label": "Drug X", "control_label": "Placebo"}]}
    crr = lambda w, a, b, ty: dict(title=f"Percentage of Participants With Complete Renal Response (CRR) at Week {w}",
                                   classes=[("", [("", {"A": a, "B": b})])], denoms={"A": 100, "B": 100}, type=ty,
                                   paramType="NUMBER", unit="percentage of participants")
    st = _study("NCT00000005", [("A", "Drug X"), ("B", "Placebo")],
                [crr(24, 30, 20, "SECONDARY"), crr(52, 41, 25, "PRIMARY"), crr(76, 44, 27, "SECONDARY")],
                primary=[("Percentage of Participants With Complete Renal Response (CRR) at Week 52", "Week 52")])
    (r,) = X.extract_trial(st, tgt)["rows"]
    assert r["week"] == 52 and (r["r_active"], r["r_control"]) == (41, 25) and r["review"] == ""


def test_ambiguous_primary_visit_is_flagged():
    tgt = {"endpoint": "CRR", "week": None, "controls": ["Placebo"],
           "arms": [{"arm_index": 0, "active_label": "Drug X", "control_label": "Placebo"}]}
    crr = lambda w: dict(title=f"Number of Participants With Complete Renal Response at Week {w}",
                         classes=[("", [("", {"A": 30, "B": 20})])], denoms={"A": 100, "B": 100}, type="SECONDARY")
    st = _study("NCT00000006", [("A", "Drug X"), ("B", "Placebo")], [crr(24), crr(52)])
    (r,) = X.extract_trial(st, tgt)["rows"]
    assert r["week"] == 52 and "primary visit" in r["review"]


def test_low_denominator_visit_dropped():
    st = _study("NCT00000007", [("A", "Drug X"), ("B", "Placebo")],
                [_sri(24, {"A": 10, "B": 8}, {"A": 40, "B": 100}), _sri(52, {"A": 50, "B": 31}, {"A": 100, "B": 100})])
    out = X.extract_trial(st, TGT_SLE)
    assert out["rows"] == [] and out["status"] == "NO_MATCH"
    assert any("50%" in u["reason"] for u in out["unscorable"])


def test_wrong_endpoint_and_no_results():
    bic = dict(title="Percentage of Participants With BICLA Response at Week 24", classes=[("", [("", {"A": 1, "B": 1})])],
               denoms={"A": 10, "B": 10})
    out = X.extract_trial(_study("NCT00000008", [("A", "Drug X"), ("B", "Placebo")], [bic]), TGT_SLE)
    assert out["status"] == "NO_MATCH" and out["rows"] == []
    st = {"protocolSection": {"identificationModule": {"nctId": "NCT00000009"}}, "hasResults": False}
    assert X.extract_trial(st, TGT_SLE)["status"] == "NO_RESULTS"


def test_ambiguous_control_is_flagged_not_guessed():
    tgt = {"endpoint": "SRI-4", "week": 24, "controls": [], "arms": []}
    st = _study("NCT00000010", [("A", "Drug X"), ("B", "Placebo IV"), ("C", "Placebo SC")],
                [_sri(24, {"A": 45, "B": 30, "C": 31}, {"A": 100, "B": 100, "C": 100})])
    out = X.extract_trial(st, tgt)
    assert all("control" in r["review"] for r in out["rows"]) or (out["rows"] == [] and out["unscorable"])


def test_relabelled_single_arm_is_mapped_with_flag():
    st = _study("NCT00000011", [("A", "Drug X 300 mg"), ("B", "Placebo")], [_sri(24, {"A": 45, "B": 30}, {"A": 100, "B": 100})])
    (r,) = X.extract_trial(st, TGT_SLE)["rows"]
    assert r["arm_index"] == 0 and "label differs" in r["review"]


def test_multi_arm_mapping_by_frozen_label():
    tgt = {"endpoint": "SRI-4", "week": 24, "controls": ["Placebo"],
           "arms": [{"arm_index": 0, "active_label": "Drug 1 mg", "control_label": "Placebo"},
                    {"arm_index": 1, "active_label": "Drug 3 mg", "control_label": "Placebo"}]}
    st = _study("NCT00000012", [("B", "Placebo"), ("C", "drug  3 MG"), ("A", "Drug 1 mg")],
                [_sri(24, {"A": 40, "B": 30, "C": 50}, {"A": 100, "B": 100, "C": 100})])
    rows = {r["arm_index"]: r for r in X.extract_trial(st, tgt)["rows"]}
    assert rows[0]["r_active"] == 40 and rows[1]["r_active"] == 50
    assert rows[0]["review"] == "" and rows[1]["review"] == ""   # case/whitespace-normalised match is exact


def test_early_rows_for_c0_slots():
    st = _study("NCT05639114", [("A", "Ianalumab s.c. monthly"), ("B", "Placebo s.c. monthly")],
                [_sri(36, {"A": 40, "B": 30}, {"A": 100, "B": 100}), _sri(60, {"A": 45, "B": 30}, {"A": 100, "B": 100})])
    tgt = X.targets("w1sle")["NCT05639114"]
    out = X.extract_trial(st, tgt, early_weeks=(36,))
    roles = {(r["arm_index"], r["visit_role"]): r["week"] for r in out["rows"]}
    assert roles[(0, "primary")] == 60 and roles[(0, "early")] == 36


# ---------- 3. targets, scorer round trip, no network, CLI ----------

def test_targets_load_from_all_freezes():
    n = {w: len(X.targets(w)) for w in ("w1ln", "w1sle", "rec1", "w3", "g1")}
    assert n == {"w1ln": 13, "w1sle": 8, "rec1": 21, "w3": 17, "g1": 36}
    assert {t["endpoint"] for t in X.targets("w1ln").values()} == {"CRR"}
    assert X.targets("w1sle")["NCT05039840"]["week"] == 24
    assert {a["active_label"] for a in X.targets("g1")["NCT05843643"]["arms"]} == {"Study 1- Upadacitinib Dose A",
                                                                                   "Study 2- Upadacitinib Dose A"}


def _frex():
    return _study("NCT05039840", [("A", "Frexalimab"), ("B", "Placebo")],
                  [_sri(24, {"A": 30, "B": 20}, {"A": 60, "B": 60})])


def test_output_csv_accepted_by_both_scorers(tmp_path):
    out = X.extract_trial(_frex(), X.targets("w1sle")["NCT05039840"])
    p = tmp_path / "arms.csv"; p.write_text(X.rows_csv(out["rows"]))
    a = score_w1.read_arms(p); b = score.read_arms(p)
    assert a[0]["endpoint"] == "SRI-4" and a[0]["week"] == 24 and b[0]["arm_index"] == 0
    assert a[0]["results_first_posted"] == "2027-05-03"
    assert score_w1.score_w1sle(a)["decision"] == "UNDERPOWERED"


def test_extract_set_no_network_and_cli_write_once(tmp_path, monkeypatch):
    raw = tmp_path / "raw.json"; raw.write_text(json.dumps([_frex()]))
    def boom(*a, **k): raise AssertionError("network used")
    monkeypatch.setattr(socket, "create_connection", boom)
    monkeypatch.setattr(socket.socket, "connect", boom)
    rep = X.extract_set("w1sle", raw)
    assert rep["raw_md5"] == provenance.md5(raw) and rep["n_targets"] == 8 and rep["n_with_results"] == 1
    assert [r["nct"] for r in rep["rows"]] == ["NCT05039840"]
    from lumen import cli
    outp = tmp_path / "arms_w1sle.csv"
    assert cli.main(["extract", "w1sle", "--raw", str(raw), "--save", str(outp)]) == 0
    assert outp.exists() and (tmp_path / "arms_w1sle.report.json").exists()
    assert cli.main(["extract", "w1sle", "--raw", str(raw), "--save", str(outp)]) == 0   # identical re-run: no-op
    outp.write_text(outp.read_text() + "tampered\n")
    with pytest.raises(provenance.ProvenanceError):
        cli.main(["extract", "w1sle", "--raw", str(raw), "--save", str(outp)])
