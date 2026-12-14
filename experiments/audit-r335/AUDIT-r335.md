# Audit r335 (rounds 331-334): PASS with one wording correction

**New value:** checks BQ19 before its rule 8 entry fixes what LUMEN's ranking may name.

| check | result |
|---|---|
| r331 PREREG | 16153fa at 04:24:14; import check only. PASS |
| r332/r333 | no-ops (1 h rule). PASS |
| r334 timing | foreground start 05:53:34, 1 h 29 min after the PREREG. PASS |
| r334 verdict | recomputed: best sustained plasma 3/6 (linear), clearance 3/6 (threshold); margin cells 4/6; no class >= 5/6 -> CLASS-NEUTRAL. PASS |
| r334 entry rule | cd19 (8/384) and activation_block (0/384) below the >= 32/64 per-cell entry, so excluded as the PREREG says. PASS |
| r334 duration line | **Correction:** "sustained beats the 6-month course in 6/6 cells for both classes" is literally true, but for plasma targeting under threshold damage the gap is 0.0003-0.005 (a tie). Correct reading: for clearance, duration matters in 6/6 (gap 0.05-0.40); for plasma targeting only under linear damage (0.02-0.15) and not under threshold damage. This strengthens the descriptive course finding (a plasma course is close to sustained plasma under threshold damage). |

**Verdict:** PASS after the correction. Decisions stand: rule 8 entry (ranking names only "sustained antibody lowering"). Next: new big question; BQ18 re-run at W1 2026-12-14.
