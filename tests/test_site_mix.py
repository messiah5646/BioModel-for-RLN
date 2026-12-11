import pytest
from lumen.layers import drug_effect, site_mix


def test_fit_reproduces_bq30():
    a = site_mix.adjusted(0.3)
    assert a["k_trials"] == 40
    assert a["OR_all_US_vs_none"] == pytest.approx(0.523, abs=0.002)


def test_direction_and_label():
    lo, hi = site_mix.adjusted(1.0), site_mix.adjusted(0.0)
    assert lo["OR"] < hi["OR"]
    assert lo["label"].startswith("EXPLORATORY") and "Bonferroni" in lo["label"]


def test_off_by_default_and_headline_unchanged():
    base = drug_effect.forecast("belimumab", "BAFF", table_name="sri4")
    adj = drug_effect.forecast("belimumab", "BAFF", table_name="sri4", us_site_share=0.5, exploratory=True)
    with pytest.raises(ValueError):
        drug_effect.forecast("belimumab", "BAFF", table_name="sri4", us_site_share=0.5)
    assert "site_EXPLORATORY" not in base
    assert adj["OR"] == base["OR"] and adj["OR_95"] == base["OR_95"]
    assert adj["site_EXPLORATORY"]["us_site_share"] == 0.5


def test_other_tables_not_available():
    out = drug_effect.forecast("belimumab", "BAFF", table_name="bicla", us_site_share=0.5, exploratory=True)
    assert out["site_EXPLORATORY"]["available"] is False


def test_bounds():
    with pytest.raises(ValueError):
        site_mix.adjusted(1.5)
