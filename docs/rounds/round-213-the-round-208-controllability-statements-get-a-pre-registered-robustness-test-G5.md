# Round 213: the round-208 controllability statements get a pre-registered robustness test (G5)

Scheduled run 2026-12-07 09:23 UTC. The queue was empty (no PRIORITY, main or capability todo; W1 done today; W2
blocked by network), so rule 9 generated items.

**Decision this can change:** the `intervention` slot's evidence text in lumen/registry.py, which today says the
round-208 results hold at "one operating point", and the parking of gated delivery (rounds 208, 212).

## Rule-9 check
- Rejected: scoring the obexelimab SunStone trial from its press release (1 trial, below every look); a third
  transfer disease (G2/G4 already leave the drug_effect scope "untested / not shown"); re-opening C9 (needs >= 12
  plasma-cell cohorts).
- Kept: **G5**, a test of whether the three load-bearing round-208 statements survive the core's parameter
  uncertainty. A grep found only round 208's own caveat ("one operating point").

## What is pre-registered (experiments/g5-robust/PREREG-G5.md, fee8833)
- 64 parameter sets. Set 0 is the reference (positive control). The other 63 vary eight rates over x0.5 to x2,
  the long-lived share of antibody production over 0.3 to 0.9, and background suppression over 0.15 to 0.5. The core's
  steady state is kept.
- The three statements:
  - **R1**: a plasma-cell-directed effector needs a lower strength than a CD19-directed one at the 10% target.
  - **R3**: a one-year-later start loses at least a third of the benefit, in all four classes.
  - **R4**: no activity gate saves at least 10% of exposure while keeping damage within 1.25x of continuous delivery.
- Verdict per statement:
  - holds in >= 90% of sets: "robust";
  - 50-90%: "holds in X%";
  - < 50%: "operating-point only". If R4 is below 50%, gated delivery is un-parked.
- Procedural: the script is committed with the PREREG and has not been run. Analysis waits at least one hour (rule 12b).

No result yet. All later results will be Hypothetical (simulation, no patient data).

Next queue item: G5 analysis in the next run at least 1 h after the push.
