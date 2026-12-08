"""Tests for the C11 power calculator (round 228), committed before the code. Synthetic only."""
import importlib.util, pathlib
import numpy as np

P = pathlib.Path(__file__).resolve().parents[1] / "experiments" / "c11-shape-power" / "power_c11.py"


def _mod():
    spec = importlib.util.spec_from_file_location("power_c11", P)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_deterministic_with_seed():
    m = _mod()
    a = m.power(n=300, truth="threshold", effect=4.0, sims=200, seed=1)
    b = m.power(n=300, truth="threshold", effect=4.0, sims=200, seed=1)
    assert a == b


def test_size_under_linear_truth_near_alpha():
    m = _mod()
    s = m.power(n=500, truth="linear", effect=4.0, sims=2000, seed=2)
    assert s <= m.ALPHA + 0.03


def test_power_rises_with_n():
    m = _mod()
    p1 = m.power(n=150, truth="threshold", effect=4.0, sims=800, seed=3)
    p2 = m.power(n=2000, truth="threshold", effect=4.0, sims=800, seed=3)
    assert p2 > p1


def test_no_effect_means_no_power():
    m = _mod()
    assert m.power(n=1000, truth="threshold", effect=0.0, sims=1000, seed=4) <= m.ALPHA + 0.03


def test_category_means_follow_declared_forms():
    m = _mod()
    lin = m.true_slopes("linear", 4.0)
    thr = m.true_slopes("threshold", 4.0)
    assert np.isclose(lin[-1] - lin[0], -4.0) and np.isclose(thr[-1] - thr[0], -4.0)
    assert thr[0] == thr[1] == 0.0          # no damage at or below the threshold (0.75 g/day)
    assert np.all(np.diff(lin) < 0)
