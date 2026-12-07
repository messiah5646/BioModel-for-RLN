# Audit round 225 (rule 10) of rounds 221-224

Run 2026-12-07 22:24-22:50 UTC in a clean `git worktree` of 553c3f6 (A225 [doing] commit).

| Check | Result |
|---|---|
| `pytest` clean worktree | 188 passed; worktree stays clean |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK |
| V4-CODE-MD5 | registry.py at d665414 = v4.19 row (5523f52f); at 787c367 = v4.20 row (66dae15a, current); g8_result.json 3bcc7c2d, g9_result.json 313430d5 as recorded |
| Rule 9 generation | queue had 0 [todo] items at round 221; G8 decision line + grep cited before PREREG (95bd3ba 18:24:33 < 4557381 18:25:15) |
| PREREG before run | G8: PREREG 18:25:15, run started 19:27:00 (1 h 01 m 45 s); G9: PREREG 20:24:16, run started 21:26:00 (1 h 01 m 44 s). Rule 12b holds. Queue lines rounded to "1 h 02 m" |
| Scripts unchanged after PREREG | run_g8.py and run_g9.py: one commit each (4557381, feea243) |
| Re-runs from committed code | g8_result.json and g9_result.json identical minus stamps |
| Error branches | 0 errors in G6, G8, G9 results, so the opposite error conventions (G8 errors count for gating paying, G9 against) never applied |
| r222 numbers vs JSON | R4-holds 64/22/6 (cd19), 64/34/7 (plasma), 0/31/3 (activation-block), 64/64/40 (clearance); medians as stated: match |
| r224 numbers vs JSON | gating pays 64/64/42/0 (1.25x), 64/15/0/0 (1.10x); n strengths >= 90%: 2 and 1 -> SPECIFIC: match |
| Wording | r222 title said activation blocking "gates well even under linear damage" with no strength; G9 shows it is strength-specific -> title qualified (40% of max, see G9) with a correction line (repo + project). Registry/ledger already reworded in r224 |
| Labels | Hypothetical, Count: sets throughout; no Supported/Established claim; nothing to downgrade |
| Comparisons | 2 pre-registered simulation tests (G8, G9); 0 on outcome data |

Verdict: PASS. One title correction. No verdict, label or slot change. Branch rounds-70-72 is ready to merge.
