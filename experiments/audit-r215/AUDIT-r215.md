# Audit round 215 (rule 10) of rounds 211-214

Run 2026-12-07 ~11:25-12:05 UTC in clean `git worktree`s of 74899eb (A215 [doing] commit).

| Check | Result |
|---|---|
| `pytest` clean worktree | 180 passed; worktree stays clean |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK |
| V4-CODE-MD5 | harm.py, cli.py, registry.py, run_c10.py, run_g5.py, test_harm.py each match their v4.13/v4.14 row. power_c9.py (r211) had no row -> added in v4.15 (record completeness; it reproduces a committed result) |
| Script before result | C9 5bfc8c3 (07:27:38) < c3f6e5b (07:28:25); C10 tests 710c6b8 < code bc6c149 < result 5d21eb7 (code commit touches no test); G5 PREREG + script fee8833 09:25:02, unchanged since; run started 10:26:08 (1 h 01 m, rule 12b holds); result 4062d0e |
| Re-runs from committed code (results moved aside, write-once) | power_c9_result.json, c10_result.json, g5_result.json: 0 differences minus stamps each |
| r211 numbers vs JSON | 0.10 (1 cohort), 0.24 (3), 0.31 (5); 0.30 / 0.59 at k_P 20; 5x needs 12 (8 at tau^2 0.30); type I 0.02-0.04: all match |
| r212 numbers vs JSON | 0.80 exposure -> 0.80 / 0.83 harm; tau_rec 30-365 d 0.81-0.85; peak 0.78; plasma 0.54 / 0.54-0.55, damage 0.166 vs 0.017; reach harm 56 / 320 / 424 / 655: all match |
| r214 numbers vs JSON | 64/64 x3, several-fold 63/64, medians 4.98 / 0.454 / 2.04x, minima 1.95 / 0.382 / 1.34x: all match |
| Wording | r212 "gating is worth it only if harm per unit exposure is several times more costly than monotone kidney damage" was not computed (no common scale) -> corrected in the round doc (repo + project) to "only if the harm it saves (17-20%) is valued above the extra damage (2.1x); no common scale" |
| Labels | r211 Procedural/Count, r212 and r214 Hypothetical with Count: sets; no Supported/Established claim; nothing to downgrade |
| Comparisons | 1 pre-registered simulation test (G5, 3 statements) + 1 power pre-check; 0 on outcome data |

Verdict: PASS. One wording correction, one md5 row added. No verdict, label or slot change. Branch rounds-70-72 is ready to merge.
