# Round 370 (2026-12-11): audit of rounds 366-369. PASS, one fix before a run
New value: checks the BQ28 result and the BQ29 plan before it runs.
- BQ28 re-runs to the same numbers (INCONCLUSIVE, no ceiling). Stands.
- BQ29's script would have added up the same patients several times (the tables list up to 6 visits per arm). Fixed before any run by keeping the visit closest to week 52. The 1-hour clock restarts, so BQ29 runs from 03:05 UTC.
