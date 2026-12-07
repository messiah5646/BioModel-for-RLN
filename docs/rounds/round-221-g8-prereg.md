# Round 221: G8 pre-registered (does the G6 un-park hold beyond CD19 depletion?)

2026-12-07, scheduled run 18:24 UTC. Queue was empty, so rule 9 generated G8 (decision line in the queue). **No outcome seen.**

## Why
G6 (round 218) computed R4 only for cd19_depletion at 0.2/day, but the registry and ledger say "gated delivery" in general.
That wording is wider than the test.

## Done
- PREREG-G8 + run_g8.py (4557381, 18:25 UTC): the 64 G5 sets; linear, threshold 1x and 2x floor (G6 calibration); plasma_targeting 0.2,
  activation_block 0.4, antibody_clearance 0.2 (40% of max, as cd19); positive control = cd19 reproduces G6 (64/22/6 of 64).
- Decision rule fixed: NARROW (CD19-directed only) / GENERAL (wording stays) / NAMED (registry lists the classes).
- Rejected candidates this run: modality power calculator for the gated-delivery re-open condition (capability, kept for later).

## Next
Analysis at least 1 hour after the push (rule 12b): python experiments/g8-modality-scope/run_g8.py (about 10-15 min on 4 workers).
