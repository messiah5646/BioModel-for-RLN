# Audit r320 (rounds 316-319): PASS with one wording refinement

**New value:** checks BQ16 before its rule 8 entry shapes LUMEN's only output (rankings).

| check | result |
|---|---|
| r316 PREREG | ce6d740 at 20:55:17; only an import check before commit (regimen names, no simulation). PASS |
| r317 catalogue | CT.gov status fields only; NCT05810948 hasResults false re-checked in r317; no results search. PASS |
| r318 claim | said the run "is set to start by itself"; it did not run (process reaped). Disclosed in r319 and memory. PASS (process note: never rely on a background start across turns) |
| r319 timing | foreground start 22:23:45, 1 h 28 min after the PREREG. PASS |
| r319 verdict | recomputed from bq16_result.json: plex_once worse 6/6, fcrn60 5/6, fcrn75 3/6 -> IMPLAUSIBLE-STRENGTH per PREREG rules. PASS |
| r319 numbers | plex course removal 1-exp(-0.15x14) = 0.878 (PREREG "about 88%"). PASS |
| r316/r319 wording | **Refinement:** "@80 = about 92% sustained lowering" holds at the reference set (d_Ab 0.033). Across the 64 sets d_Ab is 0.017-0.064, so @80 gives 86-96% lowering. The conclusion (beyond any known agent; FcRn gives about 60-75%) is unchanged. |
| r319 nuance | the verdict is on damage. On week-52 response, fcrn60 equals plasma@40 (1.00) in the four non-S4 cells; r319 said "ties or trails", which covers this. Noted for readers. |

**Verdict:** PASS. Decisions stand: the BQ16 rule 8 entry, rankings only. Candidate next question BQ17 (plausibility of plasma_targeting@40).
