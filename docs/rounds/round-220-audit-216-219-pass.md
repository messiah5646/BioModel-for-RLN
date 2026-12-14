# Round 220: audit of rounds 216-219 - PASS

2026-12-07, scheduled run 17:24 UTC. Full table: `experiments/audit-r220/AUDIT-r220.md`.

- 188 tests pass in a clean worktree; verify 5/5; 9/9 freezes unchanged; md5 rows v4.17/v4.18 match.
- Order holds: tests before the damage-form switch; PREREG-G6 pushed 14:29:51, run 15:30:00 (rule 12b).
- The post-PREREG change to run_g6.py (b5eed3c) is execution-only: per-set code identical, same rng stream.
- G6 re-runs identically from committed code (minus stamps); round-218 numbers match the JSON.
- Correction: round 218 said gating cuts exposure "at almost no extra damage". At a threshold at the untreated floor
  the median gate costs 1.12x the damage (3% at twice the floor). Round doc corrected; ledger r219 phrase reworded.
- Comparisons: 1 pre-registered simulation test + 1 count pre-check; 0 on outcome data. No downgrades.

Decision: no verdict, label or slot change. Branch rounds-70-72 is ready to merge.
Next: no [todo] items; W1 weekly is due 2026-12-14; W2 blocked (downloads).
