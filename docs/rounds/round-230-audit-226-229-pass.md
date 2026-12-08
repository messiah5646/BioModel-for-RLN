# Round 230: audit of rounds 226-229 - PASS

2026-12-08, scheduled run 03:24 UTC. Full table: `experiments/audit-r230/AUDIT-r230.md`.

- 200 tests pass in a clean worktree; verify 5/5; 9/9 freezes unchanged; md5 rows v4.21-v4.23 match.
- G10 and C11 re-run identically from committed code; G10 ran 1 h 02 m after its PREREG; C11/C12 tests came before code.
- The C12 CLI reproduces the G6 and G10 reference-set values exactly.
- One ledger phrase completed: the C11 power note now also says a 2 ml/min/yr gap is not reached even at 4,000 patients.
- Comparisons: 1 pre-registered simulation test + 1 power calculation; 0 on outcome data. No downgrades.

Decision: no verdict, label or slot change. Branch rounds-70-72 is ready to merge.
Next: no [todo] items; W1 weekly due 2026-12-14; downloads still blocked.
