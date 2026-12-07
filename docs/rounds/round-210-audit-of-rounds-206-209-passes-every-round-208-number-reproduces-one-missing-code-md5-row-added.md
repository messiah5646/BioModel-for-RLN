# Round 210: audit of rounds 206-209 passes - every round-208 number reproduces, one missing code-md5 row added

Scheduled run 2026-12-07 06:23 UTC. Audit round (rule 10) of rounds 206 (C6 W1 scorer), 207 (C7 CT.gov extractor),
208 (C8 controllability layer) and 209 (W1 weekly).

**Decision this can change:** whether the round-208 `intervention` numbers (and the parking of gated delivery) and the
round-206/207 tool claims stand or are corrected, and whether branch rounds-70-72 stays ready to merge.

## Result
- Procedural: 170 tests pass in a clean worktree, which stays clean; `lumen verify` 5/5; 9/9 frozen forecasts match
  their first-commit md5; `lumen repro` 5/5 on an offline subset (rt1, o1, o2, o3, cal1).
- Procedural: re-running `experiments/control/run_c8.py` gives c8_result.json identical to the committed file apart
  from run time and git head. Every round-208 headline number matches it: plasma-cell-directed effector 0.038/day vs
  CD19-directed 0.220/day at the 10% target (5.7x); a one-year-later start loses 45-48% of achievable benefit in all
  four classes; the best activity gate spends 80% of continuous exposure for 2.06x the damage (0.202 vs 0.098).
  These remain **Hypothetical** (simulation on the six-state core, one operating point, no patient data).
- Procedural: tests were committed before code in all three capability rounds (commit order only). Round 208's code
  commit rewrote one pre-committed test whose direction was wrong; this was declared in the round doc and the test.
- **Record error fixed:** round 208 changed lumen/cli.py, lumen/registry.py, tests and pyproject.toml and added two
  layer files without a V4-CODE-MD5 row. A v4.12 row is now added (same kind of error audit 190 found for round 187).
- Count: 0 outcome comparisons in rounds 206-209; no claim rests on n < 10 patients; nothing downgraded.
- where-this-stands (project) refreshed through round 210: Count: 1 shipped, 3 gated, 5 failed slots
  (`intervention` added as gated).

**Verdict: PASS. No verdict, label or slot change. Branch rounds-70-72 is ready to merge.**

Not done: the design-gate re-counts and the W3 re-pull, because the shell cannot reach clinicaltrials.gov (see round 209).

Sources: experiments/audit-r210/AUDIT-r210.md; experiments/control/c8_result.json; docs/V4-CODE-MD5.tsv (v4.12).

Next queue item: W2 weekly (due, blocked while GEO/CELLxGENE are unreachable), then C9 refractoriness state.
