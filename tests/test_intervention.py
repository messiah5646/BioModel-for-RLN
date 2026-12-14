"""Tests for the intervention / controllability layer (C8, round 208).

Committed BEFORE lumen/layers/core_rln.py and lumen/layers/intervention.py (rule 9b: tests before code).
Everything here is synthetic: the layer makes no empirical claim and reads no patient data.
"""
from __future__ import annotations
import importlib.util
import math
import pathlib

import numpy as np
import pytest

from lumen.layers import core_rln, intervention as iv

REPO = pathlib.Path(__file__).resolve().parents[1]
ORIG = REPO / "experiments" / "rln-identifiability" / "model.py"


def _orig():
    """The round-40..61 shared core, loaded straight from experiments/ (not importable as a package)."""
    spec = importlib.util.spec_from_file_location("rln_orig_model", ORIG)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- core copy-forward

def test_core_is_a_faithful_copy_forward_with_no_effector():
    """core_rln.rhs must equal the original rhs exactly when no effector is supplied."""
    o = _orig()
    rng = np.random.default_rng(208)
    for phi in (0.0, 0.5):
        p_o, p_n = o.make_params(phi=phi), core_rln.make_params(phi=phi)
        assert p_n.get("u") is None
        for _ in range(20):
            y = rng.uniform(0.0, 2.0, 6)
            t = float(rng.uniform(0, 900))
            a = np.asarray(o.rhs(t, y, p_o), float)
            b = np.asarray(core_rln.rhs(t, y, p_n), float)
            assert np.allclose(a, b, rtol=0, atol=0), (phi, t, y, a, b)


def test_core_matches_original_through_the_legacy_depletion_window():
    o = _orig()
    p_o, p_n = o.make_params(), core_rln.make_params()
    for p in (p_o, p_n):
        p.update(dep_kill=0.05, dep_on=180.0, dep_off=240.0)
    tg = np.arange(0, 400.0, 7.0)
    assert np.allclose(o.simulate(p_o, tg, rtol=1e-9, atol=1e-11),
                       core_rln.simulate(p_n, tg, rtol=1e-9, atol=1e-11), rtol=1e-7, atol=1e-9)


def test_core_observables_unchanged():
    o = _orig()
    p_o, p_n = o.make_params(), core_rln.make_params()
    y = np.array([1.0, 1.0, 1.0, 1.0, 1.0, 0.2])
    assert np.allclose(o.observe(y, p_o, 100.0), core_rln.observe(y, p_n, 100.0))


def test_damage_stays_monotone_under_every_modality():
    """dD/dt >= 0 is a structural commitment of the core; an effector must not break it."""
    tg = np.arange(0, 730.0, 7.0)
    for name in iv.MODALITIES:
        Y = iv.run(name, strength=iv.MODALITIES[name].max_strength, tgrid=tg)["states"]
        D = Y[:, 5]
        assert np.all(np.diff(D) >= -1e-12), name


# ---------------------------------------------------------------- effectors

def test_cd19_depletion_cannot_touch_the_long_lived_pool():
    """Structural: the CD19-negative pool decays only at its own rate, whatever the strength."""
    tg = np.array([0.0, 364.0])
    pl_free = math.exp(-core_rln.make_params()["d_Pl"] * 364.0)
    for s in (0.05, 0.5, 5.0):
        Y = iv.run("cd19_depletion", strength=s, tgrid=tg)["states"]
        assert Y[-1, 2] > 0.5 * pl_free          # driven down only via lost B-cell influx
    Y = iv.run("plasma_targeting", strength=0.5, tgrid=tg)["states"]
    assert Y[-1, 2] < 1e-3                       # this one does reach it


def test_stronger_is_not_weaker_for_every_modality():
    tg = np.arange(0, 730.0, 14.0)
    for name in iv.MODALITIES:
        lo = iv.run(name, strength=0.3 * iv.MODALITIES[name].max_strength, tgrid=tg)
        hi = iv.run(name, strength=iv.MODALITIES[name].max_strength, tgrid=tg)
        assert hi["activity_min"] <= lo["activity_min"] + 1e-9, name
        assert hi["damage_104w"] <= lo["damage_104w"] + 1e-9, name


def test_zero_strength_is_the_untreated_run():
    tg = np.arange(0, 730.0, 14.0)
    a = iv.run("cd19_depletion", strength=0.0, tgrid=tg)
    b = iv.untreated(tgrid=tg)
    assert abs(a["damage_104w"] - b["damage_104w"]) < 1e-12
    assert a["exposure"] == 0.0


# ---------------------------------------------------------------- reachability

def test_reachability_returns_none_when_the_target_is_out_of_reach():
    r = iv.reach("cd19_depletion", target=1e-4, window=(364.0, 728.0))
    assert r["min_strength"] is None and r["reachable"] is False


def test_reachability_finds_a_strength_for_an_easy_target():
    r = iv.reach("plasma_targeting", target=0.5, window=(364.0, 728.0))
    assert r["reachable"] is True and 0 < r["min_strength"] <= iv.MODALITIES["plasma_targeting"].max_strength
    # the returned strength must actually hold the target over the whole window
    assert r["activity_max_in_window"] <= 0.5 + 1e-6


def test_reachability_is_monotone_in_the_target():
    easy = iv.reach("plasma_targeting", target=0.6, window=(364.0, 728.0))
    hard = iv.reach("plasma_targeting", target=0.3, window=(364.0, 728.0))
    assert easy["min_strength"] <= hard["min_strength"] + 1e-9


# ---------------------------------------------------------------- gating (conditional / pulsed delivery)

def test_a_gate_that_never_fires_is_the_untreated_run():
    tg = np.arange(0, 730.0, 14.0)
    g = iv.run("cd19_depletion", strength=0.2, tgrid=tg, gate={"threshold": 1e9})
    b = iv.untreated(tgrid=tg)
    assert abs(g["damage_104w"] - b["damage_104w"]) < 1e-9
    assert g["exposure"] == pytest.approx(0.0, abs=1e-9)


def test_a_gate_with_a_zero_threshold_is_the_continuous_run():
    tg = np.arange(0, 730.0, 14.0)
    g = iv.run("cd19_depletion", strength=0.2, tgrid=tg, gate={"threshold": 0.0})
    c = iv.run("cd19_depletion", strength=0.2, tgrid=tg)
    assert g["damage_104w"] == pytest.approx(c["damage_104w"], rel=1e-6)
    assert g["exposure"] == pytest.approx(c["exposure"], rel=1e-6)


def test_gating_never_spends_more_exposure_than_continuous():
    tg = np.arange(0, 730.0, 7.0)
    for thr in (0.2, 0.5, 0.8):
        g = iv.run("cd19_depletion", strength=0.2, tgrid=tg, gate={"threshold": thr})
        c = iv.run("cd19_depletion", strength=0.2, tgrid=tg)
        assert g["exposure"] <= c["exposure"] + 1e-9


def test_gate_delay_acts_as_hysteresis_not_as_lost_control():
    """CORRECTED after the first run (round 208, declared in the round doc).

    The version committed before the code asserted `slow["activity_auc"] >= fast["activity_auc"]`, i.e. that an
    actuation delay can only cost control. That is wrong for a threshold-crossing gate, and the simulation says so
    (delay 0 -> 60 d: exposure 11.2 -> 22.4, activity AUC 155.0 -> 140.8). A delay makes the controller act on
    stale high readings, so the effector stays on past the crossing: it is hysteresis. The cost is exposure, not
    activity. Asserted here in the direction the mechanism actually has.
    """
    tg = np.arange(0, 730.0, 7.0)
    fast = iv.run("cd19_depletion", strength=0.2, tgrid=tg, gate={"threshold": 0.5, "delay": 0.0})
    slow = iv.run("cd19_depletion", strength=0.2, tgrid=tg, gate={"threshold": 0.5, "delay": 60.0})
    assert slow["exposure"] >= fast["exposure"] - 1e-9          # a delay can only keep the effector on longer
    assert slow["activity_auc"] <= fast["activity_auc"] + 1e-9  # and that extra exposure buys suppression


# ---------------------------------------------------------------- report / labels

def test_report_carries_the_gated_label_and_the_trivial_baselines():
    rep = iv.report(modalities=("cd19_depletion",), targets=(0.5,), n_grid=6)
    assert rep["layer"]["status"] in ("gated", "supporting")
    assert rep["label"].startswith("Hypothetical")
    assert "untreated" in rep["baselines"] and "continuous_max" in rep["baselines"]
    assert "Not clinical" in rep["disclaimer"]
    # no empirical claim may appear without its simulation caveat
    assert "simulation" in rep["label"] or "simulation" in rep["caveat"]


def test_report_is_deterministic():
    a = iv.report(modalities=("cd19_depletion",), targets=(0.5,), n_grid=6)
    b = iv.report(modalities=("cd19_depletion",), targets=(0.5,), n_grid=6)
    assert a["modalities"] == b["modalities"] and a["baselines"] == b["baselines"]


def test_unknown_modality_raises():
    with pytest.raises(KeyError):
        iv.run("photoswitch_magic", strength=1.0)
