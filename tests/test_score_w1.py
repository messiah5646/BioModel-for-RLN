"""C6 (round 206): `lumen score w1ln|w1sle`, the pre-committed IV-MSE scorer for the W1-LN and W1-SLE frozen sets.
Written and committed BEFORE lumen/score_w1.py. No outcome of any frozen trial exists today (0/21 results posted,
round 199/203); every test uses synthetic arm tables (counts invented here, never committed as data). No network.

Rules implemented (copied, not changed):
- PREREG-W1-2026-11-21 'Scoring rule': log OR of CRR, 0.5 continuity correction; multi-dose arms scored, trial-weighted
  equally; baselines null (0) and pooled mean (frozen pooled_logOR); PASS once >= 3 anchored trials are scored if
  (a) >= 80% of all scored arms in the forecaster's 95% interval and (b) forecaster IV-MSE on anchored arms <= pooled
  and < null; FAIL otherwise; before that 'interim'.
- PREREG-W1-SLE s5-s10: primary IV-MSE (weights 1/se^2) of M1 vs M0 over every active arm at the registered endpoint
  and visit; < 5 scored trials UNDERPOWERED; A(M1) >= 1.10 A(M0) FAIL; A(M1) <= 0.90 A(M0) PASS; else INCONCLUSIVE;
  secondaries S1-S7."""
import csv, math
import numpy as np
import pytest
from lumen import score_w1 as W

COLS = ["nct", "arm_index", "active_label", "control_label", "r_active", "n_active", "r_control", "n_control",
        "source", "endpoint", "week", "visit_role", "results_first_posted"]


def _counts(target_lor, n=400, pc=0.3):
    """Active responders giving a log OR close to target (control fixed at pc)."""
    rc = int(round(pc * n)); oc = (rc + .5) / (n - rc + .5)
    oa = oc * math.exp(target_lor); ra = int(round((oa * (n + .5) - .5) / (1 + oa)))
    return ra, n, rc, n


def _row(nct, ai, lor, endpoint="CRR", week=52, src="ctgov", role="primary", posted="", n=400):
    ra, na, rc, nc = _counts(lor, n)
    return {"nct": nct, "arm_index": ai, "active_label": f"A{ai}", "control_label": "Placebo", "r_active": ra,
            "n_active": na, "r_control": rc, "n_control": nc, "source": src, "endpoint": endpoint, "week": week,
            "visit_role": role, "results_first_posted": posted}


def _write(tmp_path, rows, name="arms.csv"):
    p = tmp_path / name
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); [w.writerow(r) for r in rows]
    return p


def _obs(r):
    a, b = r["r_active"] + .5, r["n_active"] - r["r_active"] + .5
    c, d = r["r_control"] + .5, r["n_control"] - r["r_control"] + .5
    return math.log(a * d / (b * c)), math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)


# synthetic W1-LN freeze: 4 anchored (A1-A4) + 2 pooled-only trials; pooled 0.342
LN_FC = {f"NCTA{i}": {"logOR": 0.6, "sd": 0.3, "anchored": True, "pooled": 0.342} for i in range(1, 5)}
LN_FC.update({f"NCTP{i}": {"logOR": 0.342, "sd": 0.27, "anchored": False, "pooled": 0.342} for i in range(1, 3)})
LN_EXPOSED = {"NCTP1"}

# synthetic W1-SLE freeze: 8 trials, M1 0.3 sd 0.2, M3 0.45 sd 0.22
SLE_FC = {f"NCTS{i}": {"M1": 0.3, "M1_sd": 0.2, "M3": 0.45, "M3_sd": 0.22, "endpoint": "SRI-4" if i <= 5 else "BICLA",
                       "week": 52, "molecule": f"mol{i}"} for i in range(1, 9)}
SLE_FC["NCTS2"]["molecule"] = "mol1"            # same-molecule pair NCTS1/NCTS2 (S2)
SLE_PAIRS = [("NCTS1", "NCTS2")]
SLE_C0 = {"NCTS3": 36}                            # C0 slot: early visit wk36 carried to primary


# ---------- shared ----------

def test_obs_matches_lumen_forecast_load():
    r = _row("X", 0, 0.5)
    y, se = W.obs(r)
    assert (y, se) == pytest.approx(_obs(r), abs=1e-12)


def test_ivmse_hand_computed():
    ys, ses, m = np.array([0.1, 0.5, 0.9]), np.array([0.2, 0.3, 0.4]), 0.3
    w = 1 / ses ** 2
    assert W.ivmse(ys, ses, np.full(3, m)) == pytest.approx(float((w * (ys - m) ** 2).sum() / w.sum()), abs=1e-12)


def test_read_arms_validates(tmp_path):
    ok = W.read_arms(_write(tmp_path, [_row("NCTA1", 0, 0.5)]))
    assert ok[0]["visit_role"] == "primary" and ok[0]["week"] == 52
    for bad in [dict(_row("NCTA1", 0, .5), r_active=999), dict(_row("NCTA1", 0, .5), source="tweet"),
                dict(_row("NCTA1", 0, .5), visit_role="late"), dict(_row("NCTA1", 0, .5), week="x")]:
        with pytest.raises(W.ScoreInputError):
            W.read_arms(_write(tmp_path, [bad], "bad.csv"))
    with pytest.raises(W.ScoreInputError):          # duplicate (nct, arm_index, visit_role)
        W.read_arms(_write(tmp_path, [_row("NCTA1", 0, .5), _row("NCTA1", 0, .6)], "dup.csv"))


# ---------- W1-LN ----------

def test_ln_unknown_trial_and_wrong_endpoint_refused():
    with pytest.raises(W.ScoreInputError):
        W.score_w1ln([_row("NCTZZ", 0, .5)], forecasts=LN_FC, exposed=LN_EXPOSED)
    with pytest.raises(W.ScoreInputError):
        W.score_w1ln([_row("NCTA1", 0, .5, endpoint="PRR")], forecasts=LN_FC, exposed=LN_EXPOSED)
    with pytest.raises(W.ScoreInputError):          # no early-visit rows in W1-LN
        W.score_w1ln([_row("NCTA1", 0, .5, role="early")], forecasts=LN_FC, exposed=LN_EXPOSED)


def test_ln_interim_below_three_anchored():
    rows = [_row("NCTA1", 0, .6), _row("NCTA2", 0, .6), _row("NCTP1", 0, .3), _row("NCTP2", 0, .3)]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    assert r["n_anchored_scored"] == 2 and r["decision"] == "INTERIM" and r["n_trials"] == 4
    assert sorted(r["unscorable"]) == ["NCTA3", "NCTA4"]


def test_ln_pass_when_anchored_forecaster_is_right_and_covers():
    rows = [_row(f"NCTA{i}", 0, .6) for i in range(1, 4)] + [_row("NCTP1", 0, .34)]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    assert r["n_anchored_scored"] == 3 and r["coverage"] == 1.0
    a = r["ivmse_anchored"]
    assert a["F"] <= a["pooled"] and a["F"] < a["null"] and r["decision"] == "PASS"


def test_ln_fail_on_low_coverage_even_if_mse_better():
    # anchored right, but pooled-only trials far outside their intervals -> coverage 3/6 < 0.80
    rows = [_row(f"NCTA{i}", 0, .6) for i in range(1, 4)] + [_row("NCTP1", 0, 2.0), _row("NCTP1", 1, 2.0),
                                                            _row("NCTP2", 0, -1.5)]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    assert r["coverage"] == pytest.approx(3 / 6) and r["decision"] == "FAIL"
    assert r["fail_reasons"] == ["coverage < 0.80"]


def test_ln_fail_when_pooled_beats_anchored_forecaster():
    rows = [_row(f"NCTA{i}", 0, .34) for i in range(1, 5)]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    assert r["ivmse_anchored"]["F"] > r["ivmse_anchored"]["pooled"] and r["decision"] == "FAIL"
    assert "IV-MSE anchored F > pooled" in r["fail_reasons"]


def test_ln_multidose_trial_weighted_equally():
    # NCTA1 with 2 dose arms: each arm's IV weight is divided by 2, so the trial weighs like a 1-arm trial
    rows = [_row("NCTA1", 0, .2), _row("NCTA1", 1, .2), _row("NCTA2", 0, 1.0)]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    ys, ses = zip(*[_obs(x) for x in rows])
    ys, ses = np.array(ys), np.array(ses)
    w = (1 / ses ** 2) / np.array([2, 2, 1])
    exp = float((w * (ys - .6) ** 2).sum() / w.sum())
    assert r["ivmse_all"]["F"] == pytest.approx(exp, abs=1e-12)
    assert r["sensitivity_arm_weights"]["F"] == pytest.approx(W.ivmse(ys, ses, np.full(3, .6)), abs=1e-12)


def test_ln_exposure_and_press_sensitivities():
    rows = [_row(f"NCTA{i}", 0, .6) for i in range(1, 4)] + [_row("NCTP1", 0, .3), _row("NCTP2", 0, .3, src="press")]
    r = W.score_w1ln(rows, forecasts=LN_FC, exposed=LN_EXPOSED)
    assert r["sensitivity_no_exposed"]["n_trials"] == 4
    assert r["sensitivity_no_press"]["n_trials"] == 4
    assert r["label_cap"] == "Emerging"   # n < 10 scored trials


# ---------- W1-SLE ----------

def _sle(nct, ai, lor, **k):
    f = SLE_FC[nct]
    return _row(nct, ai, lor, endpoint=k.pop("endpoint", f["endpoint"]), week=k.pop("week", f["week"]), **k)


def _sle_score(rows):
    return W.score_w1sle(rows, forecasts=SLE_FC, pairs=SLE_PAIRS, c0=SLE_C0)


def test_sle_wrong_endpoint_or_visit_refused():
    for bad in [_sle("NCTS1", 0, .3, endpoint="BICLA"), _sle("NCTS1", 0, .3, week=24),
                _sle("NCTS1", 0, .3, role="early", week=36)]:    # early rows only for C0 slots
        with pytest.raises(W.ScoreInputError):
            _sle_score([bad])


def test_sle_underpowered_below_five():
    r = _sle_score([_sle(f"NCTS{i}", 0, .3) for i in range(1, 5)])
    assert r["n_trials"] == 4 and r["decision"] == "UNDERPOWERED"


def test_sle_pass_fail_inconclusive():
    assert _sle_score([_sle(f"NCTS{i}", 0, .3) for i in range(1, 6)])["decision"] == "PASS"
    assert _sle_score([_sle(f"NCTS{i}", 0, 0.0) for i in range(1, 6)])["decision"] == "FAIL"
    # observed 0.15 = halfway: A(M1) == A(M0) up to rounding of counts (large n) -> INCONCLUSIVE
    r = _sle_score([_sle(f"NCTS{i}", 0, .15, n=20000) for i in range(1, 6)])
    assert 0.9 < r["ivmse"]["M1"] / r["ivmse"]["M0"] < 1.1 and r["decision"] == "INCONCLUSIVE"


def test_sle_primary_is_plain_iv_weights_over_arms():
    rows = [_sle("NCTS1", 0, .1), _sle("NCTS1", 1, .5), _sle("NCTS3", 0, .9)]
    r = _sle_score(rows)
    ys, ses = map(np.array, zip(*[_obs(x) for x in rows]))
    assert r["ivmse"]["M1"] == pytest.approx(W.ivmse(ys, ses, np.full(3, .3)), abs=1e-12)
    assert r["ivmse"]["M0"] == pytest.approx(W.ivmse(ys, ses, np.zeros(3)), abs=1e-12)
    assert r["ivmse"]["M3"] == pytest.approx(W.ivmse(ys, ses, np.full(3, .45)), abs=1e-12)


def test_sle_secondaries():
    rows = ([_sle("NCTS1", 0, .3, posted="2027-05-01"), _sle("NCTS2", 0, .3, posted="2027-03-01")]
            + [_sle(f"NCTS{i}", 0, .3) for i in (3, 4)] + [_sle("NCTS6", 0, .3, src="press")]
            + [_sle("NCTS3", 0, .25, role="early", week=36)])
    r = _sle_score(rows)
    assert r["n_trials"] == 5 and r["n_arms"] == 5                      # early row is not a scored arm
    s = r["secondaries"]
    assert s["S1_equal_trial_weights"]["n_trials"] == 5
    assert s["S2_one_per_molecule"]["dropped"] == ["NCTS1"]             # NCTS2 posted first -> kept
    assert set(s["S3_anchored"]) == {"M1", "M0", "M3"}
    assert s["S4_by_endpoint"]["SRI-4"]["n_trials"] == 4 and s["S4_by_endpoint"]["BICLA"]["n_trials"] == 1
    assert s["S5_coverage_M1"]["coverage"] == 1.0 and s["S5_coverage_M1"]["flag_too_narrow"] is False
    assert s["S6_no_press"]["n_trials"] == 4
    c0 = s["S7_C0"]
    assert c0["n_arms"] == 1 and set(c0["ivmse"]) == {"C0", "M1", "M0"}


def test_sle_s2_needs_dates():
    rows = [_sle("NCTS1", 0, .3), _sle("NCTS2", 0, .3)] + [_sle(f"NCTS{i}", 0, .3) for i in (3, 4, 5)]
    assert "not computable" in _sle_score(rows)["secondaries"]["S2_one_per_molecule"]["status"]


def test_sle_coverage_flag_and_label_cap():
    rows = [_sle(f"NCTS{i}", 0, 1.5) for i in range(1, 6)]
    r = _sle_score(rows)
    assert r["secondaries"]["S5_coverage_M1"]["flag_too_narrow"] is True and r["label_cap"] == "Emerging"


# ---------- real freezes (read only) ----------

def test_real_freezes_load():
    ln = W.w1ln_forecasts()
    assert len(ln) == 13 and sum(v["anchored"] for v in ln.values()) == 4
    assert ln["NCT06406205"]["logOR"] == pytest.approx(0.736)
    sle = W.w1sle_forecasts()
    assert len(sle) == 8 and sle["NCT05843643"]["endpoint"] == "BICLA" and sle["NCT05639114"]["week"] == 60
    assert set(W.W1SLE_C0) == {"NCT05639114", "NCT05624749"}


def test_empty_table_is_interim_and_underpowered():
    assert W.score_w1ln([])["decision"] == "INTERIM"
    assert W.score_w1sle([])["decision"] == "UNDERPOWERED"
