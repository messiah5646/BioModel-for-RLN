"""Tests for `intervention.gate_check` and `lumen control --gate-check` (C12, round 229), committed before the code.
Parity: on the reference parameter set (G5 set 0 = default core) it must reproduce the committed G6 and G10 values exactly."""
import json, pathlib, subprocess, sys
import pytest
from lumen.layers import intervention as iv

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _g6():
    return json.loads((ROOT / "experiments/g6-damage-form/g6_result.json").read_text())["sets"][0]["forms"]


def _g10():
    return json.loads((ROOT / "experiments/g10-gate-delay/g10_result.json").read_text())["sets"][0]["forms"]


@pytest.mark.parametrize("form,mult,key", [("linear", None, "linear"), ("threshold", 1.0, "threshold_1x"),
                                           ("threshold", 2.0, "threshold_2x"), ("convex", None, "convex")])
def test_parity_with_g6_reference_set(form, mult, key):
    r = iv.gate_check("cd19_depletion", 0.2, damage_form=form, ac_mult=mult or 1.0, delay=0.0)
    ref = _g6()[key]
    assert r["R4_holds"] == ref["R4_holds"]
    for a, b in zip(r["gates"], ref["R4_gates"]):
        assert a["f"] == b["f"]
        assert a["exposure_ratio"] == pytest.approx(b["exposure_ratio"], abs=1e-9)
        assert a["damage_ratio"] == pytest.approx(b["damage_ratio"], abs=1e-9)
    if form != "linear":
        assert r["dmg_scale"] == pytest.approx(ref["dmg_scale"], abs=1e-12)


def test_parity_with_g10_delay():
    r = iv.gate_check("plasma_targeting", 0.2, damage_form="threshold", ac_mult=2.0, delay=91.0)
    ref = _g10()["threshold_2x"]["plasma_targeting@91"]
    assert r["R4_holds"] == ref["R4_holds"]
    for a, b in zip(r["gates"], ref["gates"]):
        assert a["damage_ratio"] == pytest.approx(b["damage_ratio"], abs=1e-9)


def test_unknown_form_refused():
    with pytest.raises(ValueError):
        iv.gate_check("cd19_depletion", 0.2, damage_form="sigmoid")


def test_cli_prints_label_and_verdict():
    out = subprocess.run([sys.executable, "-m", "lumen.cli", "control", "--gate-check", "--modality", "cd19_depletion",
                          "--strength", "0.2", "--damage-form", "threshold", "--ac-mult", "2", "--delay", "0"],
                         capture_output=True, text=True, cwd=ROOT, timeout=300)
    assert out.returncode == 0, out.stderr
    assert "Hypothetical" in out.stdout and "R4" in out.stdout
