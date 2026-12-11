# AUDIT r375 (2026-12-11 06:23 UTC): rounds 371-374. PASS with one pre-run fix.
- R- reviewer items: none open.
- r371 BQ29: re-run reproduces INCONCLUSIVE, OR per decade 0.994 (0.783-1.262). The printed year range 2007-2024 is the
  rounded fractional year (first trial started 2006-12); disclosed in RESULT. Stands.
- r372/r373 BQ30: re-run reproduces SMALLER-IN-US, OR 0.523 (0.304-0.899), p 0.0189. Run 1 h 29 min after PREREG. The rows
  are the BQ29 rows. Stands as Emerging.
  Multiplicity note (new): tonight's real-data tests BQ26-BQ30 are 5 primary tests; one p < 0.05 among 5 nulls happens about
  23% of the time. This is a further reason the BQ30 lead must pass BQ30-F before anything changes. Wording unchanged.
- r374 BQ30F PREREG: FAIL in the script, caught before any run. Training used sort order, so same-month trials could leak
  into training (start dates are month-resolution; 4 tied months in SRI-4, 3 in BICLA). Fixed in addendum 1 (strictly earlier
  start month); clock restarts, run from 07:35 UTC.
