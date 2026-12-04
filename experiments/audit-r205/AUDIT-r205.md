# Audit round 205 (rule 10): rounds 201-204

Scheduled run 2026-12-04. Clean scratch worktree at c93a607 (branch rounds-70-72), removed after use. Claim commit c93a607.

Decision this can change: whether the C2 G1-detectability numbers (round 201) and the C4 gate-ETA projections (round 203), which tell W1 how to read and when to expect re-open looks, stand or are corrected, and whether rounds-70-72 stays ready to merge. If a load-bearing number fails to reproduce or a tests-before-code claim is false -> correct or re-label; if all reproduce -> they stand and the branch stays ready.

Window: 201 C2 (G1 detectability simulation), 202 C3 (`lumen repro`), 203 C4 (`lumen gates --eta`), 204 C5 (`lumen score rec1|g1`). All four are capability items (rule 9b): Procedural/Count only, no evidence label, no slot change.

## Checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 113 passed |
| `python3 -m lumen.cli verify` | 5/5 md5 true |
| FROZEN-MD5.tsv | 9/9 freezes match |
| docs/V4-CODE-MD5.tsv | 41 of 44 base rows match; the 3 that differ (`lumen/cli.py`, `lumen/registry.py`, `tests/test_frozen_write_once.py`) each equal their latest v4.x row (cli.py 8e7dd146 = v4.9; registry.py 539846fb = v4.5; test_frozen_write_once.py 31187ea8 = v4.3). New files gates.py, test_gates.py, repro.py, test_repro.py, gate_eta.py, test_gate_eta.py, score.py, test_score.py all equal their v4.6-v4.9 rows. |
| `lumen repro --save` (16 offline decision results, fresh worktree of c93a607) | **16/16 reproduce** (rt1, rt3, rt4, g2, g4 OK_OVERWRITE = write-once rerun identical minus stamps; rt2 OK_FLOAT as in r202; others byte-identical). Includes `g1_power` = the C2 result. Report `experiments/repro/repro_2026-12-04_c93a607.json` (write-once, md5 d27f4a82). cure_ident and cure4 not re-run: reproduced byte-identical at c8a24fd (r202 addendum) and their code is unchanged since (v4 md5 rows match). |
| C2 numbers vs result JSON | Round-201 doc matches power_g1_result.json: spread L 0.42-0.96 / LP 0.38-0.97, mean abs dev 0.084/0.083; ratio at lambda 1 = 0.932; P(ADD) at ratio 0.8 (L) 0.50/0.77/0.89; FAIL at ratio 1.1 0.50-0.52; false FAIL at tie 0.18/0.10/0.06. Note: the n 50 look is 36 trials + 14 resampled (stated in r201). |
| C4 re-run from committed raw | `lumen gates --eta --json --raw experiments/gates/raw-eta-2026-12-04` in the worktree: **identical to eta_2026-12-04.json except run_utc / git_head** (history n 502; every gate's P and median). |
| C4 wording vs its own numbers | Round-203 title "most ... cannot arrive before 2030" and body "looks needing >= 20 or >= 50 trials are out of reach before 2030" overstate the table. Only the >= 50 looks (CAL1/O1/O3, G1 final) cannot be reached with the current frozen sets (38 and 36 trials < 50: P never by 2030 = 1.00). The >= 20 looks are unlikely, not impossible: P(by 2030) O2 0.14, G1 decision 0.08; W1-SLE 0.37, REC1 SWITCH 0.46. **Wording fixed** in the round-203 project doc (correction box + title line); the file name keeps the old wording (paths cannot be renamed). Decision content unchanged. |
| C2 wording | Title "G1 can almost never ADD" is right for a well-calibrated or exactly-right forecaster (P(ADD) <= 0.11) but not for a right, strongly under-confident one (true ratio 0.8: P(ADD) 0.50-0.89). The body says this; a one-line qualifier was added to the round-201 doc. |
| Tests before code (rule 9b) | C3: 2e3e933 13:26:23Z tests < baa3980 13:27:41Z code; float-noise test 7346ab5 < 5498034; aside test 01eb1a5 < 4c42a76. C4: 44e35f7 15:25:49Z < cda086e 15:27:45Z. C5: efb72d5 16:28:00Z < 58f59ef 16:30:14Z. C2: script 26b0280 12:25:17Z < result e7215bf 12:28:14Z. Order is shown by commit order only (gaps 25 s to 3 min; the code may have existed locally). |
| C5 fixture change 91577c1 (after the test commit, 25 s before the code commit) | Checked against PREREG-REC1 s9: SWITCH-eligible requires abs(g(X)) < abs(g(B)); the original fixtures set B exactly calibrated (g(B) = 0), so no competitor could ever be eligible and the tests expected a branch the PREREG forbids. The fix (B 0.6 / 0.5) aligns the tests with the PREREG; it does not weaken a check. Disclosed in r204. |
| C5 rules vs PREREG text | score.py lines 223-236 (REC1 FAIL >= 1.10x B or gap +0.10; SWITCH-eligible 0.90x B, bootstrap upper < 0, abs gap < B's, < D, <= C05; SWITCH at >= 10, tie order c,b,a; CLOSE all FAIL) and 295-309 (G1 best = lower of P1/B; ADD 0.90x best + CI < 0; FAIL >= 1.10x min(B, C05); < 20 UNDERPOWERED; final >= 50) match the rules in PREREG-REC1 s9 and PREREG-G1 s7-s8. No outcome exists; nothing scored. |
| Untracked inputs (CSV lesson) | `git status --ignored`: nothing ignored besides caches/.reruns. The fresh-worktree repro (16/16) and the C4 raw re-run show every input they need is in git. |
| 12b timing | No PREREG and no outcome data in rounds 201-204; nothing to time. |
| Comparisons | 0 new comparisons on outcome data in rounds 201-204 (1 simulation, 3 tools); this audit 0. |
| Labels | No Supported/Established claim added in the window; nothing rests on n < 10; no downgrades. |
| where-this-stands (project) | Was "after round 200"; its Next list still named C2 as queued and its architecture listed 6 commands / 71 tests. **Refreshed through round 205** (rounds 201-205 table, `repro`/`score`/`gates --eta`, 113 tests, v4.7-v4.9, Next). |

## Verdict
**PASS on code and numbers.** Everything in rounds 201-204 reproduces from git alone (16/16 offline decision results, the C2 simulation, the C4 ETA table). Two wording fixes (r203 "cannot / out of reach" -> only the >= 50 looks are impossible with current sets, the >= 20 looks unlikely; r201 title qualifier). No verdict, label or slot change. Branch rounds-70-72 is ready to merge.
