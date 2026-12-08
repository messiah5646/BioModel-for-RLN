# Audit round 250 (rule 10) of rounds 246-249 (+ H-11 result)

Run 2026-12-08 12:02-12:06 UTC.
| Check | Result |
|---|---|
| Code | no change to lumen/ or tests/ since audit 245 (200 passed there); registry md5 v4.24 unchanged |
| 12b | BQ4 PREREG 10:54:12 -> part C run 11:54:22, part A queries ~11:55, part B ~11:58 (all >= 1 h); H-11 PREREG 11:01:20 -> run 12:01:57 |
| Controls | BQ4 C reuses bq2_result.json (bit-identical in audit 245); H-11 tau 0 = BQ2 counts 6/6 |
| r248 numbers vs abstracts | TWEAK r_AI 0.825, CI n.s. (22719208); usCD163 AUC 0.74-0.77, not with CI (40943921); kappa 1.0 n 19 (32300067): match |
| Wording | **Corrected:** eval_bq4a.py labels any seen marker "CANDIDATE" (looser than PREREG); disclosed in RESULT-BQ4-A, table applies PREREG wording. r247 message said "realistic accuracy" for the evidence-pack figure: it is vs biopsy activity, not S4 vs S2 - stated in r247 doc and message |
| Overlap | BQ4 part A used the fixed queries, not the parallel evidence pack; pack cited only as cross-check |
| Labels | H-11 GENERATED (T2), BQ4 Emerging / Hypothetical: nothing to downgrade |
Verdict: PASS.
