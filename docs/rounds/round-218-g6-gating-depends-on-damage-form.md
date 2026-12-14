# Round 218: gated delivery is un-parked - the verdict depends on how kidney damage builds up

2026-12-07, scheduled run 15:24 UTC; G6 run 15:30-15:54 UTC (>= 1 h after PREREG push f62f06d at 14:29, rule 12b).
Queue item RT-20261207-1. Pre-registration: `experiments/g6-damage-form/PREREG-G6.md` (round 217).
Result: `experiments/g6-damage-form/g6_result.json` (md5 2ddc8ee8...); commit 181e21d.

## Decision changed
Gated delivery goes from "PARKED - conditional on damage form (untested)" to **UN-PARKED: worth it only if LN damage
accrues above an activity threshold** (PREREG s6 UN-PARK branch). Slot `intervention` stays gated; headline none.

## Result (Hypothetical: simulation, damage forms declared not fitted; Count: 64 parameter sets, not patients)
Positive control valid: the linear form reproduces G5 (R4 64/64). All forms calibrated in 64/64 sets.

| damage form | R4 holds (gating not worth it) | where R4 fails: best gate, median exposure / damage vs continuous |
|---|---|---|
| linear (control) | 64/64 | - |
| threshold, A_c = 0.5x floor | 63/64 | 0.86 / 1.02 (n = 1) |
| threshold, A_c = 1x floor | 22/64 | 0.63 / 1.12 (n = 42) |
| threshold, A_c = 2x floor | 6/64 | 0.26 / 1.03 (n = 58) |
| convex (A^2) | 47/64 | 0.68 / 1.20 (n = 17) |

R1 and R3 (secondary) hold 64/64 under every form, so the strength ranking and the late-start penalty do not depend on damage form.

## What this means, plainly
If kidney damage only builds while disease activity is above roughly the level it settles at untreated, then
treating through the long quiet tail buys nothing. A gate that treats only during flares can then cut drug exposure
by about a third (A_c = 1x floor: median 0.63x exposure for 1.12x damage) to three quarters (A_c = 2x: 0.26x for 1.03x).

> **Correction (audit 220):** this line first said "at almost no extra damage", and the round-218 message said "for about
> the same damage". At A_c = 1x the median damage cost is 12% (1.12x), not negligible; at 2x it is 3%. If damage builds at any activity level (the current core's
assumption), gating does not pay.

## Caveat (read before citing)
Part of this is by construction: a threshold at or above the floor declares tail activity harmless, so stopping
in the tail must cost nothing. The finding is therefore "the gating verdict is decided by the damage form", not
"gating works". Which form holds in human LN is untested. That is the next item.

## Next
RT-20261207-2: count open published LN cohorts reporting long-term eGFR outcome by proteinuria category, to see if
open data can tell threshold from linear damage. Execution note: run_g6.py got an execution-only change (pre-draw
sets, 4-process pool) in b5eed3c, before any run; per-set logic and decision rule unchanged from f62f06d.
