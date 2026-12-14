"""C4 (round 203): `lumen gates --eta`, the gate ETA projector. Written and committed BEFORE lumen/gate_eta.py.

The projector may read only registry status fields (never outcome values). It estimates the lag from primary
completion to first posted results with Kaplan-Meier (censored at the fetch date), per sponsor class (pooled when a
stratum has < 30 trials), and projects for each frozen gate the probability that it is crossed by a date.
Procedural tool only. No network in these tests."""
import datetime as dt
from lumen import gate_eta as ge

D = dt.date


def _st(nct, pcd, status="COMPLETED", res=None, cls="INDUSTRY"):
    s = {"protocolSection": {"identificationModule": {"nctId": nct},
                             "statusModule": {"overallStatus": status, "primaryCompletionDateStruct": {"date": pcd}},
                             "sponsorCollaboratorsModule": {"leadSponsor": {"class": cls}}},
         "hasResults": res is not None}
    if res:
        s["protocolSection"]["statusModule"]["resultsFirstPostDateStruct"] = {"date": res}
    return s


def test_urls_request_status_fields_only():
    for u in [ge.history_url(), ge.history_url("tok"), ge.status_url(["NCT05039840"])]:
        assert "resultsSection" not in u and "outcomeMeasures" not in u and "OutcomeMeasure" not in u
        assert "PrimaryCompletionDate" in u and "ResultsFirstPostDate" in u


def test_date_parse_month_only_is_mid_month():
    assert ge.pdate("2023-05") == D(2023, 5, 15)
    assert ge.pdate("2023-05-02") == D(2023, 5, 2)
    assert ge.pdate(None) is None


def test_history_filter_and_censoring():
    asof = D(2026, 12, 4)
    st = [_st("NCT00000001", "2010-01-01", res="2011-01-01"),               # event, lag 365
          _st("NCT00000002", "2020-01-01"),                                  # censored at asof
          _st("NCT00000003", "2007-12-31", res="2009-01-01"),               # PCD before window -> out
          _st("NCT00000004", "2025-01-01", res="2025-06-01"),               # PCD after window -> out
          _st("NCT00000005", "2015-01-01", status="RECRUITING"),           # status -> out
          _st("NCT00000006", "2016-01-01", status="TERMINATED", cls="OTHER", res="2016-07-01")]
    h = ge.parse_history(st, asof)
    assert sorted(r["nct"] for r in h) == ["NCT00000001", "NCT00000002", "NCT00000006"]
    r1 = next(r for r in h if r["nct"] == "NCT00000001")
    assert r1["event"] and r1["lag"] == 365
    r2 = next(r for r in h if r["nct"] == "NCT00000002")
    assert (not r2["event"]) and r2["lag"] == (asof - D(2020, 1, 1)).days
    assert next(r for r in h if r["nct"] == "NCT00000006")["cls"] == "OTHER"


def test_kaplan_meier_known_values():
    km = ge.kaplan_meier([1, 2, 3], [True, True, True])
    assert km == [(1, 2 / 3), (2, 1 / 3), (3, 0.0)]
    km = ge.kaplan_meier([1, 2, 3, 4], [True, False, True, False])
    # at t=1: 3/4; t=2 censored; t=3: 3/4 * (1 - 1/2) = 3/8
    assert km == [(1, 0.75), (3, 0.375)]
    assert ge.surv(km, 0) == 1.0 and ge.surv(km, 2) == 0.75 and ge.surv(km, 10) == 0.375


def test_strata_pool_small_class():
    h = [{"lag": 100, "event": True, "cls": "INDUSTRY"}] * 40 + [{"lag": 100, "event": True, "cls": "OTHER"}] * 10
    kms = ge.strata(h)
    assert kms["INDUSTRY"] is not kms["OTHER"]
    assert kms["_pooled_for"] == ["OTHER"]          # OTHER has < 30 -> uses the pooled curve
    assert kms["OTHER"] == ge.kaplan_meier([100] * 50, [True] * 50)


def test_conditional_sampling_never_and_sure():
    rng = __import__("random").Random(1)
    km_sure = [(30, 0.0)]                 # every trial posts exactly 30 days after primary completion
    today = D(2026, 12, 4)
    d = ge.sample_post(D(2026, 12, 1), today, km_sure, rng)
    assert d == D(2026, 12, 31)
    assert ge.sample_post(D(2026, 1, 1), today, km_sure, rng) is None   # past all mass and unposted -> never
    km_plateau = [(30, 0.4)]              # 60% post at day 30, 40% never
    pcd = D(2027, 1, 1)
    xs = [ge.sample_post(pcd, today, km_plateau, rng) for _ in range(4000)]
    never = sum(x is None for x in xs) / 4000
    assert abs(never - 0.4) < 0.03
    assert all(x is None or x == pcd + dt.timedelta(days=30) for x in xs)


def test_conditional_sampling_never_before_today():
    rng = __import__("random").Random(2)
    km = ge.kaplan_meier(list(range(1, 2001)), [True] * 2000)
    today = D(2026, 12, 4)
    for _ in range(500):
        d = ge.sample_post(D(2024, 1, 1), today, km, rng)
        assert d is None or d > today


def test_gate_probabilities_monotone_and_deterministic():
    trials = {f"NCT{i:08d}": {"pcd": D(2027, 1, 1), "cls": "INDUSTRY", "posted": False} for i in range(10)}
    kms = {"INDUSTRY": [(200, 0.5), (500, 0.0)], "OTHER": [(200, 0.5), (500, 0.0)], "_pooled_for": []}
    sets = {"S": set(trials)}
    gates_ = [("g5", "S", 5)]
    a = ge.project(gates_, sets, trials, kms, D(2026, 12, 4), [D(2026, 12, 31), D(2027, 12, 31), D(2028, 12, 31)],
                   draws=500, seed=20261204)
    b = ge.project(gates_, sets, trials, kms, D(2026, 12, 4), [D(2026, 12, 31), D(2027, 12, 31), D(2028, 12, 31)],
                   draws=500, seed=20261204)
    assert a == b
    p = a[0]["p_by"]
    assert p["2026-12-31"] == 0.0 and p["2026-12-31"] <= p["2027-12-31"] <= p["2028-12-31"]
    assert p["2028-12-31"] == 1.0          # all 10 post by 2028-05 -> >= 5 surely


def test_already_posted_count_toward_gate():
    trials = {"NCT00000001": {"pcd": D(2020, 1, 1), "cls": "INDUSTRY", "posted": True},
              "NCT00000002": {"pcd": D(2020, 1, 1), "cls": "INDUSTRY", "posted": False}}
    kms = {"INDUSTRY": [(10, 0.0)], "OTHER": [(10, 0.0)], "_pooled_for": []}
    r = ge.project([("g1", "S", 1), ("g2", "S", 2)], {"S": set(trials)}, trials, kms, D(2026, 12, 4),
                   [D(2026, 12, 31)], draws=100, seed=1)
    assert r[0]["p_by"]["2026-12-31"] == 1.0 and r[0]["median"] == "already crossed"
    assert r[1]["p_by"]["2026-12-31"] == 0.0 and r[1]["median"] == "not by 2030"
