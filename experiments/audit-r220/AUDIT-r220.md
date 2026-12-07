# Audit round 220 (rule 10) of rounds 216-219

Run 2026-12-07 17:24-17:55 UTC in a clean `git worktree` of 956e9d9 (A220 [doing] commit).

| Check | Result |
|---|---|
| `pytest` clean worktree | 188 passed; worktree stays clean |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK |
| V4-CODE-MD5 | core_rln.py = v4.17 row (4157ebb5); registry.py = v4.18 row (024dbeac); g6_result.json = 2ddc8ee8 as recorded |
| Tests before code | tests c67d9fd 14:24:40 < switch ac6dffa 14:28:52 (switch commit touches no test) |
| PREREG before run | PREREG-G6 + run_g6.py f62f06d 14:29:51; run started 15:30:00 (1 h 00 m 09 s, rule 12b holds); result 181e21d |
| Post-PREREG change | b5eed3c (15:24, before any run) moved the per-set loop into `one_set()` and added a 4-process pool. Diff of the per-set body, indentation ignored: identical except `sets.append(row)` -> `return row`; sets are pre-drawn serially from the same rng stream. Execution-only: no model, metric, pass rule or inclusion change, so the 1-h clock is not restarted (rule from round 144) |
| G6 re-run from committed code | g6_result.json: identical minus stamps (run_utc, git_head); summary and decision identical |
| r218 numbers vs JSON | R4 64/63/22/6/47 of 64; medians 0.63/1.12 (1x), 0.26/1.03 (2x), 0.68/1.20 (convex), 0.86/1.02 (0.5x, n 1): all match |
| r219 count | 4 queries, 16 PMIDs, protocol 8d1211e committed before result 68e875d; table in COUNT-RESULT.md consistent with abstracts |
| Wording | r218 "cut drug exposure by a third to three quarters at almost no extra damage" (and the round-218 message "for about the same damage"): at A_c = 1x the median cost is 1.12x damage, not negligible -> corrected in the round doc (repo + project). Ledger r219 phrase "0 of 16 ... report graded proteinuria categories" contradicted the best-case cohort -> reworded |
| Labels | r217 Established (switch bit-identical; test, 20 states + 188-test suite); r218 Hypothetical, Count: sets; r219 Supported (n 13 cohorts, protocol committed first) for a reporting-pattern statement only. No claim rests on n < 10 patients; nothing to downgrade |
| Comparisons | 1 pre-registered simulation test (G6: 5 forms x R4, R1/R3 secondary) + 1 count pre-check; 0 on outcome data |

Verdict: PASS. One wording correction (r218) and one ledger rewording. No verdict, label or slot change.
Branch rounds-70-72 is ready to merge.
