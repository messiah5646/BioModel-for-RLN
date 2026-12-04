"""C5 (round 204): `lumen score rec1|g1`, the pre-committed prospective scorer for the Brier-type frozen sets.
Written and committed BEFORE lumen/score.py. No outcome of any frozen trial exists today; every test below uses
synthetic arm tables (counts invented here, never committed as data). No network.

Rules implemented (copied, not changed): PREREG-REC1 s6-s9 (Brier, gap g, paired trial bootstrap 2000 / seed
20261128, FAIL / SWITCH-eligible / decision) and PREREG-G1 s7-s8 (Brier of L, LP, P1, B, C05; ADD / FAIL; looks at
>= 20 and final >= 50; bootstrap 10 000 / seed 20261203). Event per active arm: e = 1[log OR (0.5 added to every
cell) > 0]. Unit = trial (within-trial mean over its active arms)."""
import csv, json, math
import numpy as np
import pytest
from lumen import score as S

COLS = ["nct", "arm_index", "active_label", "control_label", "r_active", "n_active", "r_control", "n_control", "source"]


def _row(nct, ai, ra, na, rc, nc, src="ctgov"):
    return {"nct": nct, "arm_index": ai, "active_label": f"A{ai}", "control_label": "Placebo",
            "r_active": ra, "n_active": na, "r_control": rc, "n_control": nc, "source": src}


def _write(tmp_path, rows, name="arms.csv"):
    p = tmp_path / name
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); [w.writerow(r) for r in rows]
    return p


def _pos(nct, ai=0):   # active clearly better -> e = 1
    return _row(nct, ai, 30, 50, 15, 50)


def _neg(nct, ai=0):   # active clearly worse -> e = 0
    return _row(nct, ai, 10, 50, 25, 50)


# ---------- event and input checks ----------

def test_log_or_adds_half_to_every_cell_like_lumen_forecast_load():
    a, b, c, d = 12.5, 38.5, 8.5, 42.5          # r=12/50 vs 8/50
    assert S.log_or(12, 50, 8, 50) == pytest.approx(math.log(a * d / (b * c)), abs=1e-12)


def test_event_is_strictly_positive_log_or():
    assert S.event(_row("X", 0, 10, 50, 10, 50)) == 0       # tie -> log OR 0 -> e = 0
    assert S.event(_row("X", 0, 11, 50, 10, 50)) == 1
    assert S.event(_row("X", 0, 0, 20, 0, 20)) == 0          # zero cells handled by the 0.5 correction


def test_read_arms_validates(tmp_path):
    ok = S.read_arms(_write(tmp_path, [_pos("NCT1")]))
    assert ok[0]["r_active"] == 30 and ok[0]["arm_index"] == 0
    for bad in [_row("NCT1", 0, 51, 50, 1, 50), _row("NCT1", 0, -1, 50, 1, 50), _row("NCT1", 0, 1, 0, 1, 50),
                _row("NCT1", 0, 1, 50, 1, 50, src="tweet")]:
        with pytest.raises(S.ScoreInputError):
            S.read_arms(_write(tmp_path, [bad], "bad.csv"))
    with pytest.raises(S.ScoreInputError):                    # duplicate (nct, arm_index)
        S.read_arms(_write(tmp_path, [_pos("NCT1"), _pos("NCT1")], "dup.csv"))
    p = tmp_path / "missing.csv"; p.write_text("nct,arm_index\nNCT1,0\n")
    with pytest.raises(S.ScoreInputError):
        S.read_arms(p)


# ---------- REC1 (PREREG-REC1 s6-s9) ----------

def _rec1_fc(ncts, a, b, c, B=0.7, D=0.85, table="ln"):
    """Injected forecasts: a/b/c are dicts nct -> P, or constants."""
    g = lambda x, n: x[n] if isinstance(x, dict) else x
    return {n: {"P_a": g(a, n), "P_b": g(b, n), "P_c": g(c, n), "B": B, "D_legacy_latent": D, "C05": 0.5,
                "P1": 0.75, "table": table} for n in ncts}


def test_rec1_hand_computed_brier_and_gap():
    arms = [_pos("T1", 0), _neg("T1", 1), _pos("T2", 0)]     # T1 mean e 0.5, T2 mean e 1
    fc = _rec1_fc(["T1", "T2"], a=0.6, b=0.6, c=0.6, B=0.7)
    r = S.score_rec1(arms, forecasts=fc)
    # B: T1 ((0.7-1)^2 + (0.7-0)^2)/2 = 0.29 ; T2 0.09 ; Brier = 0.19 ; g = ((0.7-0.5) + (0.7-1))/2 = -0.05
    assert r["brier"]["B"] == pytest.approx(0.19)
    assert r["gap"]["B"] == pytest.approx(-0.05)
    assert r["n_trials"] == 2 and r["n_arms"] == 3
    assert r["look"] == "UNDERPOWERED" and r["decision"] is None


def test_rec1_bootstrap_is_paired_seeded_and_reproducible():
    ncts = [f"T{i}" for i in range(7)]
    arms = [(_pos if i % 3 else _neg)(n) for i, n in enumerate(ncts)]
    fc = _rec1_fc(ncts, a={n: 0.5 + 0.05 * i for i, n in enumerate(ncts)}, b=0.6, c=0.8)
    r1, r2 = S.score_rec1(arms, forecasts=fc), S.score_rec1(arms, forecasts=fc)
    assert r1["boot"] == r2["boot"]
    # explicit recomputation: one shared index matrix default_rng(20261128).integers(0, n, (2000, n))
    idx = np.random.default_rng(20261128).integers(0, 7, size=(2000, 7))
    order = sorted(ncts)
    e = np.array([1.0 if any(x["nct"] == n and S.event(x) for x in arms) else 0.0 for n in order])
    d = (fc["T0"]["P_c"] - e) ** 2 - (0.7 - e) ** 2
    lo, hi = np.percentile(d[idx].mean(1), [2.5, 97.5])
    assert r1["boot"]["c"]["brier_diff_ci"] == pytest.approx([lo, hi], abs=1e-12)
    assert r1["bootstrap"] == {"resamples": 2000, "seed": 20261128, "unit": "trial", "ci": "percentile 95%"}


def _good(ncts, arms):
    e = {n: S.event([x for x in arms if x["nct"] == n][0]) for n in ncts}
    return {n: (0.9 if e[n] else 0.1) for n in ncts}


def _bad(ncts, arms):
    e = {n: S.event([x for x in arms if x["nct"] == n][0]) for n in ncts}
    return {n: (0.05 if e[n] else 0.95) for n in ncts}


def _mix(k):
    ncts = [f"T{i:02d}" for i in range(k)]
    return ncts, [(_pos if i % 4 else _neg)(n) for i, n in enumerate(ncts)]


def test_rec1_switch_at_10_trials_to_lowest_brier():
    ncts, arms = _mix(10)
    # B = 0.6 (|g(B)| 0.1): with B exactly calibrated (0.7 = mean e) the s9 condition |g(X)| < |g(B)| is unreachable
    r = S.score_rec1(arms, forecasts=_rec1_fc(ncts, a=0.6, b=0.6, c=_good(ncts, arms), B=0.6))
    assert r["verdict"]["c"] == "SWITCH-eligible" and r["decision"] == "SWITCH" and r["switch_to"] == "c"
    assert r["look"] == "decision look" and "three competitors" in r["multiplicity"]


def test_rec1_interim_lead_at_5_to_9_trials():
    ncts, arms = _mix(6)
    r = S.score_rec1(arms, forecasts=_rec1_fc(ncts, a=0.6, b=0.6, c=_good(ncts, arms), B=0.5))
    assert r["verdict"]["c"] == "SWITCH-eligible" and r["decision"] == "KEEP-OPEN"
    assert r["interim_lead"] == "c"


def test_rec1_close_when_all_three_fail():
    ncts, arms = _mix(5)
    bad = _bad(ncts, arms)
    r = S.score_rec1(arms, forecasts=_rec1_fc(ncts, a=bad, b=bad, c=bad))
    assert all(r["verdict"][x] == "FAIL" for x in "abc") and r["decision"] == "CLOSE"


def test_rec1_keep_open_when_competitors_equal_B():
    ncts, arms = _mix(12)
    r = S.score_rec1(arms, forecasts=_rec1_fc(ncts, a=0.7, b=0.7, c=0.7))
    assert all(r["verdict"][x] == "INCONCLUSIVE" for x in "abc") and r["decision"] == "KEEP-OPEN"


def test_rec1_gap_fail_branch():
    ncts, arms = _mix(8)                                   # mean e 0.75; B 0.7 -> |g| 0.05
    r = S.score_rec1(arms, forecasts=_rec1_fc(ncts, a=0.55, b=0.7, c=0.7))   # |g(a)| 0.20 >= 0.05 + 0.10
    assert r["verdict"]["a"] == "FAIL"


def test_rec1_press_sensitivity_and_table_split():
    ncts, arms = _mix(6)
    arms[0]["source"] = "press"
    fc = _rec1_fc(ncts, a=0.7, b=0.7, c=0.7)
    fc["T01"]["table"] = "sri4"
    r = S.score_rec1(arms, forecasts=fc)
    assert r["sensitivity_no_press"]["n_trials"] == 5
    assert r["by_table"]["ln"]["n_trials"] == 5 and r["by_table"]["sle"]["n_trials"] == 1


# ---------- G1 (PREREG-G1 s7-s8) ----------

def _g1_fc(ncts, L, LP, P1=0.7, B=0.7, knows=None):
    g = lambda x, n: x[n] if isinstance(x, dict) else x
    return {(n, 0): {"L": g(L, n), "LP": g(LP, n), "P1": P1, "B": B, "C05": 0.5,
                     "knows": (knows or {}).get(n, 0)} for n in ncts}


def test_g1_underpowered_below_20():
    ncts, arms = _mix(19)
    r = S.score_g1(arms, forecasts=_g1_fc(ncts, L=_good(ncts, arms), LP=0.7))
    assert r["look"] == "UNDERPOWERED" and r["decision"] is None


def test_g1_add_when_L_clearly_better_than_best_baseline():
    ncts, arms = _mix(20)
    r = S.score_g1(arms, forecasts=_g1_fc(ncts, L=_good(ncts, arms), LP=0.7))
    assert r["rule"]["L"]["ADD"] and r["decision"] == "ADD" and r["add_forecaster"] == "L"
    assert r["bootstrap"]["resamples"] == 10000 and r["bootstrap"]["seed"] == 20261203
    assert r["best_baseline"] in ("P1", "B")


def test_g1_fail_needs_both_forecasters():
    ncts, arms = _mix(20)
    bad = _bad(ncts, arms)
    r1 = S.score_g1(arms, forecasts=_g1_fc(ncts, L=bad, LP=0.7))
    assert r1["rule"]["L"]["FAIL"] and r1["decision"] == "KEEP-OPEN"
    r2 = S.score_g1(arms, forecasts=_g1_fc(ncts, L=bad, LP=bad))
    assert r2["decision"] == "FAIL"


def test_g1_final_look_without_add_is_fail():
    ncts, arms = _mix(50)
    r = S.score_g1(arms, forecasts=_g1_fc(ncts, L=0.7, LP=0.7))
    assert r["look"] == "final look" and r["decision"] == "FAIL"
    ncts, arms = _mix(30)
    assert S.score_g1(arms, forecasts=_g1_fc(ncts, L=0.7, LP=0.7))["decision"] == "KEEP-OPEN"


def test_g1_knows_result_secondary_excludes_flagged_trials():
    ncts, arms = _mix(20)
    r = S.score_g1(arms, forecasts=_g1_fc(ncts, L=0.7, LP=0.7, knows={"T00": 1, "T03": 2}))
    assert r["secondary_excl_knows_result"]["n_trials"] == 18


# ---------- real frozen files (no outcomes) ----------

def test_real_rec1_forecasts_load_21_trials():
    fc = S.rec1_forecasts()
    assert len(fc) == 21
    for v in fc.values():
        assert all(0 <= v[k] <= 1 for k in ("P_a", "P_b", "P_c", "B", "D_legacy_latent", "C05", "P1"))


def test_real_g1_forecasts_cover_every_arm_with_P1_and_B():
    fc = S.g1_forecasts()
    assert len({k[0] for k in fc}) == 36 and len(fc) == 60       # 120 records = 60 arms x (L, LP)
    for v in fc.values():
        assert all(0 <= v[k] <= 1 for k in ("L", "LP", "P1", "B", "C05"))


def test_unknown_trial_or_arm_is_refused(tmp_path):
    with pytest.raises(S.ScoreInputError):
        S.score_rec1([_pos("NCT00000000")])
    g1_nct = sorted({k[0] for k in S.g1_forecasts()})[0]
    with pytest.raises(S.ScoreInputError):
        S.score_g1([_pos(g1_nct, ai=99)])


def test_scorer_has_no_network_or_results_fetch():
    src = (S.__file__ and open(S.__file__).read())
    assert "urllib" not in src and "requests" not in src and "resultsSection" not in src


def test_cli_scores_a_synthetic_table_without_saving(tmp_path, capsys):
    from lumen import cli
    nct = sorted(S.rec1_forecasts())[0]
    p = _write(tmp_path, [_pos(nct)])
    assert cli.main(["score", "rec1", "--arms", str(p), "--json"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["look"] == "UNDERPOWERED" and out["n_trials"] == 1
