"""F3 (round 181): acceptance tests for the complete L3 registry map and `lumen status`.

Written and committed BEFORE the slot map exists in lumen/registry.py (the tests are the pass rule). No outcome data:
these are checks on what LUMEN is allowed to say. Pass rule for F3: all tests pass.
  * every L3 slot (rule 14 list) has a status in {shipped, failed, gated}, an evidence label (rule 3) with n where the
    label is Supported/Established (rule 12), and a non-empty re-open condition;
  * a slot is 'shipped' iff it has a shipped module; only shipped slots may name a headline;
  * no CLI command prints a headline from a module that is not shipped; every layer block matches the registry;
  * `lumen status` prints the map as text; `lumen status --json` prints slots and modules.
"""
import json, subprocess, sys
import pytest
from lumen import registry

L3 = ("drug_effect", "reset_therapy", "simulate", "control_rate", "patient_state", "cell_state", "flare",
      "mechanistic", "intervention")   # `intervention` added in round 208 (C8)
LABELS = ("Established", "Supported", "Emerging", "Hypothetical", "Count:", "Procedural:")


def _slots():
    assert hasattr(registry, "SLOTS"), "registry.SLOTS (the L3 map) does not exist yet"
    return {s.name: s for s in registry.SLOTS}


def test_every_l3_slot_is_present_once():
    names = [s.name for s in registry.SLOTS]
    assert sorted(names) == sorted(L3) and len(names) == len(set(names))


@pytest.mark.parametrize("name", L3)
def test_slot_has_status_label_n_and_reopen(name):
    s = _slots()[name]
    assert s.status in ("shipped", "failed", "gated")
    assert s.label.startswith(LABELS), s.label
    if s.label.startswith(("Supported", "Established")):
        assert "n " in s.label, f"{name}: Supported/Established without n (rule 12)"
    assert s.reopen_if.strip()
    assert s.modules and all(m in {x.name for x in registry.REGISTRY} for m in s.modules)


@pytest.mark.parametrize("name", L3)
def test_shipped_iff_shipped_module_and_only_shipped_headlines(name):
    s = _slots()[name]
    mods = {m.name: m for m in registry.REGISTRY}
    has_shipped = any(mods[m].status == "shipped" for m in s.modules)
    assert (s.status == "shipped") == has_shipped
    if s.status != "shipped":
        assert s.headline == "none"


def test_final_form_check_passes_and_only_drug_effect_ships():
    assert registry.final_form_ok() == []
    assert [s.name for s in registry.SLOTS if s.status == "shipped"] == ["drug_effect"]


def test_every_module_belongs_to_exactly_one_slot():
    owned = [m for s in registry.SLOTS for m in s.modules]
    assert sorted(owned) == sorted(m.name for m in registry.REGISTRY)


def _cli(*a):
    r = subprocess.run([sys.executable, "-m", "lumen.cli", *a], capture_output=True, text=True, check=True)
    return r.stdout


CMDS = [("forecast", "voclosporin", "calcineurin"),
        ("forecast", "voclosporin", "calcineurin", "--early", "24", "30", "100", "20", "100"),
        ("simulate", "obinutuzumab", "CD20", "--n-per-arm", "100", "--sims", "2000"),
        ("reset-check", "100", "10")]


@pytest.mark.parametrize("cmd", CMDS, ids=lambda c: " ".join(c[:2]))
def test_cli_headline_only_from_shipped_and_layer_matches_registry(cmd):
    out = json.loads(_cli(*cmd))
    assert "layer" in out, f"{cmd[0]}: output has no layer block"
    m = {x.name: x for x in registry.REGISTRY}
    st = registry.status_of(out["layer"]["name"])
    assert out["layer"]["status"] == st
    h = out.get("headline")
    if h is not None and not str(h).startswith("NONE"):
        assert st == "shipped"
    if st != "shipped":
        assert h is None or str(h).startswith("NONE")


def test_status_text_map_and_json():
    txt = _cli("status")
    for name in L3:
        assert name in txt
    assert "shipped" in txt and "re-open" in txt.lower()
    js = json.loads(_cli("status", "--json"))
    assert {s["name"] for s in js["slots"]} == set(L3) and len(js["modules"]) == len(registry.REGISTRY)
    assert js["final_form_problems"] == []
