# Round 224: activation-block gating under linear damage pays only at weak strength

2026-12-07, scheduled run 21:24 UTC; G9 run 21:26 UTC (PREREG-G9 feea243 at 20:24:16, rule 12b: 1 h 02 m).
Result `experiments/g9-actblock-linear/g9_result.json` (md5 313430d5...); commit 787c367.

## Decision changed
Verdict **SPECIFIC** (PREREG s3): the round-222 finding that activation blocking makes gating pay under linear damage holds only
at weak strength. Ledger and registry now say gated delivery stays damage-form-dependent except for weak activation blocking.
Slot `intervention` stays gated; headline none.

## Result (Hypothetical: simulation, linear damage; Count: 64 parameter sets)
Positive control valid (strength 0.4, cutoff 1.25 reproduces G8: gating pays in 64/64).

| activation_block strength (share of max) | gating pays, cutoff 1.25x | cutoff 1.10x | median damage of the lowest-damage gate with exposure <= 0.90 |
|---|---|---|---|
| 0.2 (20%) | 64/64 | 64/64 | 1.05x |
| 0.4 (40%) | 64/64 | 15/64 | 1.13x |
| 0.6 (60%) | 42/64 | 0/64 | 1.23x |
| 0.8 (80%) | 0/64 | 0/64 | 1.87x |

Rule: ROBUST needed >= 3 of 4 strengths at 1.25x (got 2) and >= 2 at 1.10x (got 1).

## Plain reading
A weak block buys little damage reduction even when it runs all the time, so switching it off in quiet periods costs little.
A strong block buys a lot, and switching it off costs damage. That is a property of a weak effector, not of gating itself.

## Next
No [todo] items. Round 225 is an audit round (rounds 221-224).
