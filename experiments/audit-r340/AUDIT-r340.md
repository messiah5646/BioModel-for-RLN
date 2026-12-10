# Audit r340 (rounds 336-339): PASS on process, FAIL on one model premise (BQ20 and S1R confounded)

**New value:** checks BQ20 before its rule 8 amendment names a drug class.

| check | result |
|---|---|
| r336 PREREG | 30e72bd at 06:54:19; import check only. PASS |
| r337/r338 | no-ops (1 h rule). PASS |
| r339 timing | foreground start 08:23:36, 1 h 29 min after the PREREG. PASS |
| r339 verdict | recomputed: clearance best 6/6 at m 3 and 10; margin 4/6 and 5/6 -> CLASS-MATTERS at both -> CONDITIONAL. PASS |
| **premise** | **FAIL.** In core_rln.rhs the long-lived pool is dPl = f_l*s*B - d_Pl*Pl, with f_l = d_Pl at baseline so Pl* = 1. BQ20 (and S1R, r284-286, which BQ20 copied) multiplied d_Pl by m but left f_l unchanged. That does not model "shorter-lived plasma cells fed by B cells"; it models a plasma-cell pool that SHRINKS to 1/m of its size and starts out of balance, so antibody falls on its own in every arm, SOC included. The r339 caveat ("initial state not re-equilibrated") understated this. |

**Consequences (decided now):**
- BQ20 CONDITIONAL and the r339 rule 8 amendment are SUSPENDED (marked provisional-confounded) until re-run with the pool size held (f_l x m alongside d_Pl x m).
- S1R RECONCILES (r286) carries the same confound; its conclusion ("S1 becomes CD19-responsive with short-lived plasma cells") is also provisional. Its S1W/BQ13 follow-ons depend on S1R only for framing.
- BQ19 (m = 1) is unaffected; the r334 entry (no class named) stands.
- Queued: [todo] BQ21: re-run BQ20 and the S1R key cell with f_l x m (pool size held, faster turnover), PREREG first.

**Verdict:** process PASS; premise FAIL with the actions above. Lesson: when changing a rate in a steady-state model, hold the
steady state (or state that it moves) and check the untreated arm before comparing treatments.

**Correction (round 342):** audit r340 missed that r286 already ran a declared post hoc sensitivity with f_l x m alongside d_Pl x m
(experiments/s1r-replenished/sens_fl.py, sens_fl.json): S1 cd19@80 responder share 1.00 at m = 3, 10, 30 in both forms, the
same as the confounded run. So S1R's conclusion was already shown to survive the pool-held fix (post hoc, not pre-registered).
S1R is not "provisional" on this account; the r340 wording is withdrawn. BQ20 remains suspended (it had no such check).
