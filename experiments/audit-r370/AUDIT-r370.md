# AUDIT r370 (2026-12-11 01:53 UTC): rounds 366-369. PASS with one pre-run fix.
- R- reviewer items: none open.
- r366 BQ27-F parked: reasoning checked (endpoint pooling adds ~2-4% precision at k 40/26). Stands.
- r367/r368 BQ28: the script re-run reproduces INCONCLUSIVE 1.374 [1.037, 1.847]. Run was 1 h 29 min after PREREG. Row
  selection (one arm per trial, closest to week 52, largest n) is as pre-registered. RESULT wording keeps the slope > 1 as
  descriptive and correction-dependent. Stands.
- r369 BQ29 PREREG: FAIL in the script, caught before any run. It summed responders across all visits (tables hold up to 6
  visits per arm). Fixed in addendum 1 (closest-to-week-52 visit, as in BQ26/28); clock restarts, run from 03:05 UTC.
  Lesson: check rows per (trial, arm) before writing any per-trial aggregation over these tables.
