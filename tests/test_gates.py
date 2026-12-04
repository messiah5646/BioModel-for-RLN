"""C1 (round 199): `lumen gates`, the re-open gate watcher. Written and committed BEFORE lumen/gates.py.

The watcher may read only registry status/design fields (never outcome values), must reproduce the committed
G2/G4 mechanical catalogue counts from committed raw files, and must flag a gate only when its count reaches the
pre-stated threshold. No network in these tests (fetch is injected)."""
import json
from lumen import gates, provenance

REPO = provenance.REPO


def test_frozen_sets_have_the_committed_trial_counts():
    n = {s["id"]: len(gates.frozen_ncts(REPO / s["path"])) for s in gates.FROZEN_SETS}
    assert n["W1-LN"] == 13
    assert n["W1-SLE"] == 8
    assert n["REC1"] == 21
    assert n["W3-batch1"] == 17
    assert n["G1"] == 36


def test_pooled_set_P_is_W1_LN_plus_W1_SLE_plus_W3():
    p = gates.pooled_P()
    assert len(p) == 13 + 8 + 17  # PREREG-W3 s1: P = W1-LN + W1-SLE + every W3 batch (disjoint)


def test_mechanical_rule_reproduces_committed_catalogue_counts():
    igan = json.loads((REPO / "experiments/g2-igan/raw/IgA_nephropathy.json").read_text())["studies"]
    dkd = json.loads((REPO / "experiments/g4-dkd/raw/DKD_p1.json").read_text())["studies"]
    assert sum(gates.qualifies(s) for s in igan) == 11   # CATALOGUE-G2.md: mechanical qualify 11
    assert sum(gates.qualifies(s) for s in dkd) == 41    # CATALOGUE-G4.md: mechanical pass 41


def test_new_qualifying_is_zero_against_itself():
    dkd = json.loads((REPO / "experiments/g4-dkd/raw/DKD_p1.json").read_text())["studies"]
    assert gates.new_qualifying(dkd, dkd) == []


def test_urls_never_request_outcome_values():
    urls = [gates.status_url(["NCT05039840", "NCT06559163"])] + [gates.design_url(c) for c in gates.DESIGN_CONDS.values()]
    for u in urls:
        assert "fields=" in u
        assert "resultsSection" not in u and "outcomeMeasures" not in u and "OutcomeMeasure" not in u


def test_threshold_logic():
    assert gates.crossed(5, 5) and not gates.crossed(4, 5) and gates.crossed(12, 10)


def _fake_fetch(results_ncts=(), new_design=None):
    """Returns status records (hasResults True only for results_ncts) and design pages equal to the committed raw
    files unless new_design overrides them."""
    raw = {"IgAN": json.loads((REPO / "experiments/g2-igan/raw/IgA_nephropathy.json").read_text()),
           "DKD": json.loads((REPO / "experiments/g4-dkd/raw/DKD_p1.json").read_text())}
    if new_design:
        raw.update(new_design)

    def fetch(kind, arg):
        if kind == "status":
            return {"studies": [{"protocolSection": {"identificationModule": {"nctId": n}, "statusModule": {}},
                                 "hasResults": n in results_ncts} for n in arg]}
        return raw[arg]
    return fetch


def test_report_quiet_when_nothing_reported():
    rep = gates.report(_fake_fetch())
    assert rep["crossed"] == []
    assert all(g["count"] == 0 for g in rep["gates"] if g["kind"] == "frozen")
    assert any(g["kind"] == "manual" for g in rep["gates"])


def test_report_flags_w1_sle_look_at_five():
    sle = sorted(gates.frozen_ncts(REPO / "experiments/lumen-bench/prospective/w1-sle/frozen_2026-11-26.json"))
    rep = gates.report(_fake_fetch(results_ncts=set(sle[:5])))
    assert "W1-SLE decision look" in rep["crossed"]
    rep4 = gates.report(_fake_fetch(results_ncts=set(sle[:4])))
    assert "W1-SLE decision look" not in rep4["crossed"]


def test_report_flags_new_dkd_candidates():
    dkd = json.loads((REPO / "experiments/g4-dkd/raw/DKD_p1.json").read_text())
    extra = json.loads(json.dumps(dkd))
    template = next(s for s in dkd["studies"] if gates.qualifies(s))
    for i in range(10):
        s = json.loads(json.dumps(template))
        s["protocolSection"]["identificationModule"]["nctId"] = f"NCT9900{i:04d}"
        extra["studies"].append(s)
    rep = gates.report(_fake_fetch(new_design={"DKD": extra}))
    g = next(g for g in rep["gates"] if g["id"] == "G4 DKD re-open")
    assert g["count"] == 10 and "G4 DKD re-open" in rep["crossed"]
