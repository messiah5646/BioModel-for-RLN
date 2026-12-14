# Audit r315 (rounds 311-314): PASS with one wording correction

**New value:** checks BQ14 and BQ15 before a new big question builds on the "rankings only" status.

| check | result |
|---|---|
| r311 timing | PREREG-BQ14 1d3772e at 17:24:44; run stamped done 18:34:30 (about 7.5 min run, so started after 18:27). PASS |
| r311 verdict | 5/6 cells 20/20, S4-threshold 12/20 (tie between two antibody-clearance regimens); ROBUST per PREREG. PASS |
| r312 model side | model_rr.json stamped 18:53:53, before PREREG 5848125 (18:54:26): none/S1/S5 treated 1.0, S4 0. PASS |
| r314 timing | harvest 19:56:31, 1 h 2 min after the PREREG. PASS |
| r314 screen | 60/356 cap disclosed; Stummvoll 21617196 6/11 re-read from abstract (5 without remission after 1 y). Wilson 0.28-0.79 recomputed. Exclusions reasoned. PASS |
| r314 endpoint | **Correction:** the included endpoint (remission, proteinuria <= 1.0 g/d from a mean 9.2 g/d) is stricter than the model's response (UPCR halved). The same abstract gives a mean fall of 9.2 -> 2.3 g/d (75%) within 1 y, so the share with a halving is likely above 6/11. 0.55 is a lower bound for the matched endpoint, and r314's "direction against the model" is overstated: it is not informative. Verdict (UNDERPOWERED) unchanged. |

**Verdict:** PASS after the correction. Decisions stand: rankings only (rule 8 entry); BQ15 parked. Lesson: check endpoint strictness against the model's response definition before reading a descriptive gap.
