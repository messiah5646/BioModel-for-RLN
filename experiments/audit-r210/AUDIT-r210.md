# Audit round 210 (rule 10) of rounds 206-209

Run 2026-12-07 ~06:25-06:45 UTC, clean `git worktree` of 1c9668c (A210 [doing] commit). Procedural audit: 0 outcome
comparisons were made in rounds 206-209 (206 C6 and 207 C7 are tools tested on synthetic tables; 208 C8 is a
simulation with no patient data; 209 is a status count).

| Check | Result |
|---|---|
| `pytest` in a clean worktree | 170 passed, worktree stays clean |
| `lumen verify` | 5/5 true |
| FROZEN-MD5.tsv | 9/9 OK |
| V4-CODE-MD5 | rows through v4.11 match; **round 208 changed lumen/cli.py, lumen/registry.py, tests/test_status_map.py, pyproject.toml and added lumen/layers/core_rln.py, lumen/layers/intervention.py, experiments/control/run_c8.py without a v4.x row -> v4.12 row added** (same record error as A190 found for r187) |
| Tests before code | C6 9bd843d < 923de8f; C7 39c023f < 03008a4; C8 951d447 < 251fa50. C6/C7 code commits touch no test file. C8 code commit rewrites one test (gate delay: the pre-committed assertion was the wrong direction); declared in the round-208 doc and in the test docstring, so not hidden. Commit order only |
| r208 study re-run (`run_c8.py`) | c8_result.json identical to the committed file minus run_utc/git_head (0 numeric differences at 1e-9) |
| r208 load-bearing numbers vs result | R1 plasma_targeting 0.03838/day vs cd19_depletion 0.21977/day at the 10% target (5.73x) - matches; R2 damage at matched 10% target 0.068-0.100 of untreated 0.459 - matches; R3 a 364-day later start loses 44.6-48.3% of achievable benefit across the four classes ("about half") - matches; R4 best gate threshold 0.02 spends 0.798 of continuous exposure for damage 0.202 vs 0.098 (2.06x) - matches; R5 lives in the test, passes |
| r208 equivalence claim (hook unset == rounds-40-61 core at atol 0) | asserted by tests/test_intervention.py; passes in clean worktree |
| `lumen repro --only rt1 o1 o2 o3 cal1` | 5/5 reproduce in fresh worktrees |
| Untracked / ignored inputs | none: `git ls-files -o` empty; run_c8.py reads no file |
| r209 counts | 0/38 frozen results-posted from the CT.gov connector with a positive control (45 LN results-posted trials); not reproducible by `lumen gates` this session because the shell cannot reach clinicaltrials.gov |
| Labels | r208 claims are Hypothetical (simulation) and the slot is gated with headline none; r206/r207 Procedural; r209 Count. No claim rests on n < 10 patients, so nothing to downgrade |

Corrections applied: V4-CODE-MD5 v4.12 row. where-this-stands (project) refreshed through round 210: slot map now
9 slots, Count: 1 shipped, 3 gated (adds `intervention`), 5 failed.

Not done: G2b/G4 design-gate re-counts and the W3 re-pull (need fetch.sh; shell egress to clinicaltrials.gov refused).

Verdict: PASS. One record error fixed. No verdict or label change. Branch rounds-70-72 is ready to merge.
