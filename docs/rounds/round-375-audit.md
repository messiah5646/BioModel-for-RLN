# Round 375 (2026-12-11): audit of rounds 371-374. PASS, one fix before a run
New value: checks BQ29/BQ30 and the BQ30-F plan before it runs.
- BQ29 and BQ30 re-run to the same numbers. BQ30 stays Emerging. Five tests were run tonight, so one "significant" result is not surprising by itself.
- BQ30-F's script could have trained on a trial that started the same month as the one being predicted. Fixed before any run; it now runs from 07:35 UTC.
