"""F1 step a (round 178): synthetic acceptance tests for `lumen simulate`.

Written and committed BEFORE lumen/layers/simulate.py exists (the tests are the pass rule). No real trial outcome is used:
every check is a simulated trial against a closed-form answer. Pass rule for shipping the simulator: all tests pass.
Tolerances are >= 4 Monte Carlo standard errors at the stated n_sims.
"""
import importlib.util, json, math, subprocess, sys
import pytest
from scipy.stats import norm

sim = pytest.importorskip("lumen.layers.simulate")
from lumen.provenance import REPO


def _frozen_se_ant2():
    spec = importlib.util.spec_from_file_location("freeze_rec1_t", REPO / "experiments/lumen-v3/freeze_rec1.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.se_ant2


def test_se2_ant_is_the_frozen_rec1_formula():
    f = _frozen_se_ant2()
    for n, p0, m in ((50, 0.2, 0.0), (150, 0.3, 0.32), (400, 0.55, -0.4)):
        assert abs(sim.se2_ant(n, p0, m) - f(n, p0, m)) < 1e-12


def test_null_power_is_one_sided_alpha():
    got = sim.power(0.0, 200, 0.3, n_sims=40000, seed=1)
    assert 0.015 <= got <= 0.035          # one-sided 0.025; 0.5 correction may make it slightly conservative


@pytest.mark.parametrize("eff", [0.4, 0.7])
def test_power_matches_normal_approximation(eff):
    n, p0 = 200, 0.3
    want = norm.cdf(eff / math.sqrt(sim.se2_ant(n, p0, eff)) - 1.96)
    assert abs(sim.power(eff, n, p0, n_sims=40000, seed=2) - want) < 0.03


def test_power_increases_with_n():
    ps = [sim.power(0.5, n, 0.3, n_sims=20000, seed=4) for n in (50, 100, 200, 400)]
    assert all(a < b for a, b in zip(ps, ps[1:]))


def test_assurance_matches_frozen_w3_formula_at_fixed_control_rate():
    m, sd, n, p0 = 0.32, 0.31, 150, 0.3
    got = sim.simulate_arms(m, sd, n, [p0], n_sims=60000, seed=3)["assurance"]
    se = math.sqrt(sim.se2_ant(n, p0, m))
    want = norm.cdf((m - 1.96 * se) / math.sqrt(sd ** 2 + se ** 2))      # freeze_w3.assurance
    assert abs(got - want) < 0.03


def test_sd_zero_assurance_equals_power():
    a = sim.simulate_arms(0.6, 0.0, 120, [0.35], n_sims=40000, seed=5)["assurance"]
    p = sim.power(0.6, 120, 0.35, n_sims=40000, seed=6)
    assert abs(a - p) < 0.02


def test_seed_reproducible():
    a = sim.simulate_arms(0.3, 0.3, 100, [0.2, 0.3, 0.4], n_sims=5000, seed=9)
    b = sim.simulate_arms(0.3, 0.3, 100, [0.2, 0.3, 0.4], n_sims=5000, seed=9)
    assert a == b


def test_cli_prints_labelled_assurance_and_no_p_benefit():
    out = subprocess.check_output([sys.executable, "-m", "lumen.cli", "simulate", "obinutuzumab", "CD20",
                                   "--n-per-arm", "150", "--sims", "4000"], cwd=REPO, text=True)
    d = json.loads(out)
    assert "P_benefit" not in d
    assert "prospective check pending" in d["assurance"]["label"] and "n 50" in d["assurance"]["label"]
    assert 0.0 <= d["assurance"]["value"] <= 1.0
    assert "historical_success_rate_H2" in d and d["historical_success_rate_H2"]["n_arms"] > 0
    assert d["conditional_power"] and all(0 <= r["power"] <= 1 for r in d["conditional_power"])
    assert d["layer"]["status"] != "shipped" or "n " in d["layer"]["evidence"]


def test_registry_lists_simulate_with_reopen_condition():
    from lumen import registry
    m = [x for x in registry.REGISTRY if x.name.startswith("simulate")]
    assert len(m) == 1 and "50" in m[0].reopen_if
