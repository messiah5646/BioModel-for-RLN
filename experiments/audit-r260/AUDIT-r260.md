# AUDIT round 260 (rule 10) of rounds 256-259

**New value:** checks that the BQ6 verdict and BQ7 pre-registration hold before more work rests on them.

## Verdict: PASS, with two wording/disclosure fixes (no verdict change)
- No change under lumen/ or tests/ since r255 (git diff 7f18789..HEAD empty).
- r256: analyse_bq2.py output stamping; the re-run was identical minus stamps (as recorded in r256).
- r257: pool_bq6.py re-run, bq6_power.json identical minus stamps. All five round-doc ranges match the JSON (e.g. all-comers 0.58 at k5, tau 0.5, p 0.1; wrong-direction max 0.057).
- r258: the pool recomputed from included.tsv gives p 0.637 (0.334-0.860), tau2 0.74, k 3, n 36, matching bq6_result.json. UNDERPOWERED is correct (n < 40).
  - **12b timing:** PREREG commit 15:24:24, push within seconds, first search 16:24:39, so the margin was about 15 s. The order holds, but future runs should leave a 2-minute margin.
  - **Fix 1:** "verifiably 12b-timed" changed to "12b-timed" (connector data, no fetch.sh manifest).
  - **Fix 2:** disclosed that screening was keyword-assisted (3 studies is a floor), and that 42044932 uses AI > 0 (sensitivity without it: 0.74, 0.38-0.93, n 30). Neither fix changes the verdict.
- r259: PREREG-BQ7 (61b1012, 16:54:09) pushed before any BQ7 search. No BQ7 data touched. Harvest allowed from 17:56 UTC.
- Root files: DECISION_LOG has the r258 line; CURRENT_PRIORITIES lacked BQ6/BQ7 and is updated in this round.
