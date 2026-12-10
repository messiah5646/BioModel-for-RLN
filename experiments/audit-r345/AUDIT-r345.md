# Audit r345 (rounds 341-344): PASS, with one sensitivity note on BQ21 at m = 10

**New value:** independent recompute of the BQ21 verdict before the r339 amendment is finally dropped.

| check | result |
|---|---|
| r341 PREREG | a1dec8a at 09:24:04; rules fixed (CLASS-MATTERS: same best >= 5/6 and margin best <= 0.9 x second in >= 4/6; class enters a cell at >= 32/64 sets). PASS |
| r342 | 38915eb at 09:53:47: corrected audit r340 (S1R pool-held check r286 existed); PREREG disclosure only, no model/metric/rule/inclusion change, so the 1 h clock did not restart. PASS |
| r343 | scheduling slot, no-op. PASS |
| r344 timing | foreground start 10:53:31, 1 h 29 min after the PREREG (59 min after the disclosure, which needs no wait). PASS |
| r344 verdict | recomputed from bq21_result.json: margin cells 4 / 3 / 3 at m = 1 / 3 / 10; best-class counts match; m = 1 reproduces BQ19. ROBUST-NEUTRAL. PASS |
| r344 Part B | soc 0.34 (m 1), 0.94/0.95 (m 3), 1.00 (m 10); cd19@80 1.00 at m >= 3. S1R-CONFIRMED. sens_fl.json (r286) had no SOC arm, so the "S1 responds to SOC under fast turnover" point is new, not a duplicate. PASS |

**Sensitivity note (new, descriptive, does not change the pre-registered verdict):** at m = 10, CD19 depletion and activation
block enter some cells on a subset of sets (n 50-56 and 38 of 64, the sets where they can reach the 50% antibody target). In
S1-linear and S5-linear the second-best class is that subset-only CD19 arm. Head-to-head on all 64 sets, clearance vs plasma
targeting, clearance is ahead by >= 10% in 5/6 cells at m = 10 (S1-linear 0.61 vs 0.71, S5-linear 0.62 vs 0.72) and 3/6 at m = 3.
So the m = 10 "no margin" partly rests on comparing classes over different set subsets.

**Decision:** the ROBUST-NEUTRAL verdict stands as pre-registered; the r339 amendment stays dropped. The rule 8 wording adds:
"with very short-lived plasma cells (m = 10) antibody clearance leads plasma-cell targeting head-to-head (5/6 cells); not
pre-registered, so no class is named." Lesson: a margin rule should compare classes on the same sets (intersection), or say
why not. Hypothetical (simulation).

**Verdict:** PASS. Next: a new big question (queue has no [todo]; one [todo-candidate] on S1 default typing, now informed by BQ21).
