"""CURE4 (round 174): reset_therapy design check reads the write-once simulation and never claims cure for open data."""
import json
from lumen.layers import reset_therapy as rt
from lumen import registry


def test_open_data_verdict_and_label():
    out = rt.check(23, 3.8, data="current-status")
    assert out["can_distinguish_pi"] == []
    assert "not identifiable" in out["open_data"] and "n 23" in out["open_data"]
    assert out["label"].startswith("Hypothetical")


def test_below_grid_cannot_distinguish():
    out = rt.check(10, 2)
    assert out["can_distinguish_pi"] == []


def test_check_matches_result_json():
    res = json.loads(rt.RESULT.read_text())
    crit = rt.chosen_criterion(res)
    out = rt.check(400, 15)
    if crit is None:
        assert out["can_distinguish_pi"] == []
    else:
        want = [float(p) for p in ("0.3", "0.5", "0.7") if res["designs"][crit][p]["n400_F15"]["separates"]]
        assert out["can_distinguish_pi"] == want


def test_rounds_down_to_grid():
    a, b = rt.check(399, 14.9), rt.check(200, 10)
    assert a.get("grid_design_used") == b.get("grid_design_used")


def test_registry_reset_therapy_not_shipped():
    m = [x for x in registry.REGISTRY if x.name == "reset_therapy.design_check"][0]
    assert m.status != "shipped" and "Hypothetical" in m.evidence


def test_least_favourable_weibull_caveat():
    """Audit r175: where R3's FP vs the closest-fitting Weibull exceeds 0.10, the verdict says so."""
    out = rt.check(400, 15)
    if out.get("can_distinguish_pi"):
        if out["fp_weib_lf_max"] > 0.10:
            assert "closest-fitting Weibull" in out["verdict"]
        assert "matched Weibull" in out["verdict"]
    small = rt.check(25, 10)
    if small.get("can_distinguish_pi") and small["fp_weib_lf_max"] <= 0.10:
        assert "closest-fitting Weibull" not in small["verdict"]
