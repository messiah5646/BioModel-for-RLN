# Round 225: audit of rounds 221-224 - PASS

2026-12-07, scheduled run 22:24 UTC. Full table: `experiments/audit-r225/AUDIT-r225.md`.

- 188 tests pass in a clean worktree; verify 5/5; 9/9 freezes unchanged; md5 rows v4.19/v4.20 match.
- G8 and G9 re-run identically from committed code; both started more than 1 h after their PREREG (rule 12b); 0 error branches hit.
- Correction: round 222's title said activation blocking "gates well even under linear damage" without the strength;
  G9 shows this holds only at weak strength. Title qualified (repo + project).
- Comparisons: 2 pre-registered simulation tests; 0 on outcome data. No downgrades.

Decision: no verdict, label or slot change. Branch rounds-70-72 is ready to merge.
Next: no [todo] items; W1 weekly due 2026-12-14; W2 blocked (downloads).
