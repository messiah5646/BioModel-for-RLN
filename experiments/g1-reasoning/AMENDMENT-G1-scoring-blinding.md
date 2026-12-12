# AMENDMENT-G1: scoring-time blinding check (2026-12-12)

Written before any G1 trial has posted results or been scored. It changes no frozen forecast, prompt, metric or decision
rule in PREREG-G1; it adds one exclusion applied at scoring time.

**Why.** The freeze-time screen (`topline_screen_2026-12-03.md`, PubMed re-check 2026-12-04) covered ClinicalTrials.gov
results status, PubMed and sponsor press releases. It did not cover conference abstracts or company results reports, and
the forecasting model's no-web instruction could not be enforced (PREREG s10(a)). A trial whose topline was public before
the freeze could have been known to the model.

**Rule.** When a G1 trial is scored, first search for any public efficacy topline for that trial dated on or before
2026-12-04 (the freeze commit date): ClinicalTrials.gov results, PubMed, congress abstracts (rheumatology, nephrology and
immunology meetings), sponsor press releases, and company quarterly or annual results reports. A trial with such a topline
is excluded from the G1 decision and reported in a separate descriptive line. The search terms, sources and dates are
written to a committed file before that trial's outcome is scored.

**Disclosure.** The forecasting model is the same model family as the agent that runs this project
[name and version as recorded in DEVIATIONS-G1-freeze.md].
