"""Tests for the toxicity / exposure-harm readout (C10, round 212).

Committed BEFORE lumen/layers/harm.py and the `lumen control --harm` flag (rule 9b: tests before code).
Synthetic only: the harm readout is a declared ASSUMPTION (not fitted), computed from the effector trace of a run;
it never feeds back into the six-state core, so the core stays bit-identical (round 208 equivalence).
"""
from __future__ import annotations
import json, subprocess, sys

import numpy as np
import pytest

from lumen.layers import intervention as iv
from lumen.layers import harm

TG = np.arange(0, 730.0, 7.0)


def test_forms_and_assumption_are_declared():
    assert set(harm.FORMS) == {"cumulative", "reversible"}
    a = harm.ASSUMPTION
    assert "assumption" in a.lower() and "not fitted" in a.lower()
    assert "Hypothetical" in harm.LABEL
    dois = " ".join(s["doi"] for s in harm.SOURCES)
    assert "10.1001/jamanetworkopen.2018.4169" in dois and "10.1007/s10067-016-3492-6" in dois


def test_zero_strength_has_zero_harm():
    r = iv.run("cd19_depletion", 0.0, tgrid=TG)
    for f in harm.FORMS:
        h = harm.evaluate(r, f)
        assert h["harm"] == 0.0 and h["peak_load"] == 0.0


def test_cumulative_harm_is_k_times_normalised_exposure():
    for name in iv.MODALITIES:
        mx = iv.MODALITIES[name].max_strength
        r = iv.run(name, 0.5 * mx, tgrid=TG)
        h = harm.evaluate(r, "cumulative", k=2.0)
        assert h["harm"] == pytest.approx(2.0 * r["exposure"] / mx, rel=1e-12)


def test_cumulative_harm_is_linear_in_constant_strength():
    a = harm.evaluate(iv.run("plasma_targeting", 0.1, tgrid=TG), "cumulative")["harm"]
    b = harm.evaluate(iv.run("plasma_targeting", 0.2, tgrid=TG), "cumulative")["harm"]
    assert b == pytest.approx(2 * a, rel=1e-12)


def test_reversible_load_approaches_steady_state_and_decays_after_stop():
    tg = np.arange(0, 3000.0, 1.0)
    r = iv.run("cd19_depletion", 0.25, tgrid=tg)
    h = harm.evaluate(r, "reversible", k=1.0, tau_rec=60.0)
    ss = 1.0 * 60.0 * 0.25 / 0.5                       # k * tau * s / s_max
    assert h["peak_load"] == pytest.approx(ss, rel=1e-2)
    assert h["peak_load"] <= ss + 1e-9
    # stop at day 364: load must decay afterwards
    r2 = iv.run("cd19_depletion", 0.25, tgrid=tg, gate=None, start=0.0)
    on = r2["on"].copy(); on[365:] = 0.0
    z = harm.load_trace(tg, on / 0.5, k=1.0, tau_rec=60.0)
    assert z[-1] < 0.01 * z[364]


def test_gating_never_costs_more_harm_than_continuous():
    c = iv.run("cd19_depletion", 0.2, tgrid=TG)
    for thr in (0.02, 0.1, 0.5):
        g = iv.run("cd19_depletion", 0.2, tgrid=TG, gate={"threshold": thr, "delay": 0.0})
        for f in harm.FORMS:
            assert harm.evaluate(g, f)["harm"] <= harm.evaluate(c, f)["harm"] + 1e-9


def test_harm_is_a_readout_and_does_not_change_the_core():
    a = iv.run("plasma_targeting", 0.1, tgrid=TG)
    harm.evaluate(a, "reversible")
    b = iv.run("plasma_targeting", 0.1, tgrid=TG)
    assert np.array_equal(a["states"], b["states"])


def test_report_without_flag_is_unchanged_and_with_flag_puts_harm_beside_exposure():
    base = iv.report(modalities=("cd19_depletion",), targets=(0.3,), n_grid=6, tgrid=TG)
    assert "harm" not in json.dumps(base)
    ann = harm.annotate(iv.report(modalities=("cd19_depletion",), targets=(0.3,), n_grid=6, tgrid=TG),
                        "cumulative", tgrid=TG)
    row = ann["modalities"]["cd19_depletion"]["reach"][0]
    assert row["reachable"] and "exposure" in row and "harm" in row
    assert ann["harm"]["form"] == "cumulative" and ann["harm"]["assumption"] == harm.ASSUMPTION
    assert "net" not in json.dumps(ann["harm"]).lower().split('"')   # no combined benefit-harm score


def test_gate_study_side_by_side():
    gs = harm.gate_study("cd19_depletion", 0.2, "cumulative", thresholds=(0.02,), delays=(0.0,), tgrid=TG)
    row = gs["gated"][0]
    for k in ("exposure_vs_continuous", "harm_vs_continuous", "damage_104w", "excess_damage_vs_continuous"):
        assert k in row
    assert row["harm_vs_continuous"] == pytest.approx(row["exposure_vs_continuous"], rel=1e-6)


def test_cli_flag():
    out = subprocess.run([sys.executable, "-m", "lumen.cli", "control", "--modality", "antibody_clearance",
                          "--targets", "0.5", "--harm", "reversible", "--json"],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    assert d["harm"]["form"] == "reversible"
    assert "harm" in d["modalities"]["antibody_clearance"]["reach"][0]
