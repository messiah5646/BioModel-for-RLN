# Round 227: gated delivery tolerates a quarterly readout lag only if damage needs clearly above-floor activity

2026-12-08, scheduled run 00:24 UTC; G10 run 00:26 UTC (PREREG-G10 9ff3c94 at 23:24:24, rule 12b: 1 h 02 m).
Result `experiments/g10-gate-delay/g10_result.json` (md5 fb26c3dc...); commit 6d750c6.

## Decision changed
Pre-registered verdict for both cd19_depletion and plasma_targeting: **"quarterly-visit readout (91 d) suffices"** (s3: the largest
lag at which R4 holds in < 90% of sets under at least one threshold form). Ledger and registry now add the condition that matters:
this holds only for the threshold at 2x the floor. Slot `intervention` stays gated; headline none.

## Result (Hypothetical: simulation, damage forms declared; Count: 64 parameter sets; 0.2/day; R4 holds = gating does not pay)
Positive control valid: delay 0 reproduces G8 (cd19 22/6, plasma 34/7). 0 error branches.

| readout lag | thr 1x: cd19 | thr 1x: plasma | thr 2x: cd19 | thr 2x: plasma |
|---|---|---|---|---|
| 0 d | 22 | 34 | 6 | 7 |
| 28 d | 58 | 64 | 11 | 35 |
| 91 d | 62 | 64 | 14 | 41 |

Where gating pays at 91 d (thr 2x): cd19 median 0.30x exposure for 1.05x damage (n 50 sets); plasma 0.15x for 1.00x (n 23).

## Plain reading
If kidney damage needs activity well above the untreated floor, a gate read at quarterly visits still saves most of the drug.
If the damage threshold sits at the floor, even a 28-day lag erases the benefit: by the time the gate reacts, the damaging
stretch is over. The pre-registered rule took the best case across the two threshold forms, so the verdict line alone
overstates how general this is; the table is the result.

## Next
No [todo] items. Round 230 is the next audit.
