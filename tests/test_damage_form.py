"""Tests for the damage-form switch in the six-state core (G6 / RT-20261207-1, round 217).

Committed BEFORE the switch is added to lumen/layers/core_rln.py (tests before code). The switch must leave the
core bit-identical when off (no 'dmg_form' key, or 'linear'), so every earlier result stands unchanged.
Synthetic only; no data.
"""
from __future__ import annotations
import numpy as np
import pytest

from lumen.layers import core_rln, intervention as iv

RNG = np.random.default_rng(217)


def _rand_states(n=20):
    for _ in range(n):
        y = RNG.uniform(0.0, 2.0, 6)
        y[5] = RNG.uniform(0.0, 0.6)
        yield float(RNG.uniform(0, 900)), y


def test_linear_form_is_bit_identical_to_the_default():
    p0 = core_rln.make_params()
    p1 = dict(p0, dmg_form="linear", dmg_Ac=0.3, dmg_scale=1.0)
    for t, y in _rand_states():
        assert np.array_equal(np.asarray(core_rln.rhs(t, y, p0), float), np.asarray(core_rln.rhs(t, y, p1), float))


def test_make_params_gains_no_new_keys():
    assert not any(k.startswith("dmg_") for k in core_rln.make_params())


def test_threshold_form_gives_no_activity_damage_below_threshold():
    p = dict(core_rln.make_params(), dmg_form="threshold", dmg_Ac=0.5, dmg_scale=3.0, k_prog=0.0)
    y = np.array([1.0, 1.0, 1.0, 1.0, 0.4, 0.1])
    assert core_rln.rhs(10.0, y, p)[5] == 0.0
    y[4] = 0.9
    assert core_rln.rhs(10.0, y, p)[5] > 0.0


def test_threshold_rate_uses_excess_over_threshold():
    base = core_rln.make_params()
    p = dict(base, dmg_form="threshold", dmg_Ac=0.5, dmg_scale=1.0)
    y = np.array([1.0, 1.0, 1.0, 1.0, 0.9, 0.1])
    lin = dict(base)
    y_ex = y.copy(); y_ex[4] = 0.9 - 0.5
    # same damage rate as the linear form evaluated at A - A_c (other states identical)
    assert core_rln.rhs(10.0, y, p)[5] == pytest.approx(core_rln.rhs(10.0, y_ex, lin)[5], rel=1e-12)


def test_convex_form_scales_with_activity_squared():
    p = dict(core_rln.make_params(), dmg_form="convex", dmg_scale=1.0, k_prog=0.0)
    y = np.array([1.0, 1.0, 1.0, 1.0, 0.3, 0.1])
    r1 = core_rln.rhs(10.0, y, p)[5]
    y2 = y.copy(); y2[4] = 0.6
    assert core_rln.rhs(10.0, y2, p)[5] == pytest.approx(4.0 * r1, rel=1e-12)


def test_scale_multiplies_only_the_activity_terms():
    base = dict(core_rln.make_params(), k_prog=1e-4)
    y = np.array([1.0, 1.0, 1.0, 1.0, 0.7, 0.1])
    r1 = core_rln.rhs(10.0, y, dict(base, dmg_form="convex", dmg_scale=1.0))[5]
    r2 = core_rln.rhs(10.0, y, dict(base, dmg_form="convex", dmg_scale=2.0))[5]
    N = 1 - 0.1
    assert r2 - r1 == pytest.approx(r1 - 1e-4 * N, rel=1e-9)


def test_unknown_form_is_refused():
    p = dict(core_rln.make_params(), dmg_form="sigmoid")
    with pytest.raises(KeyError):
        core_rln.rhs(1.0, np.ones(6) * 0.5, p)


def test_damage_stays_monotone_under_every_form():
    tg = np.arange(0, 730.0, 14.0)
    for form, extra in (("threshold", {"dmg_Ac": 0.1}), ("convex", {})):
        r = iv.run("cd19_depletion", 0.2, tgrid=tg, params=dict(dmg_form=form, dmg_scale=2.0, **extra))
        assert np.all(np.diff(r["states"][:, 5]) >= -1e-12), form
