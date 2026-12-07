# Round 214: the round-208 controllability statements hold in all 64 sampled parameter sets - "one operating point" becomes "robust"

Scheduled run 2026-12-07 10:23 UTC. Item: G5 analysis. PREREG-G5 (fee8833) was pushed at 09:25 UTC; the run started
at 10:26 UTC, after the one-hour wait (rule 12b). The script was unchanged since the PREREG commit.

**Decision this can change:** the `intervention` slot's evidence text in lumen/registry.py ("one operating point")
and the parking of gated delivery (rounds 208 and 212).

## Result (Hypothetical: simulation on the six-state core, no patient data; Count: parameter sets, not patients)
- **Positive control valid.** Set 0, the reference, reproduces round 208 (R1 strength ratio 5.73).
- **R1 robust, 64/64 sets.** A plasma-cell-directed effector needs a lower strength than a CD19-directed one to hold
  the 10% activity target. The ratio is several-fold (>= 2) in 63/64 sets. Median 4.98, 10th-90th percentile
  2.84-26.5, minimum 1.95. In one set CD19 cannot reach the target at all.
- **R3 robust, 64/64.** A one-year-later start loses at least a third of the achievable benefit in all four classes.
  The worst class's loss has median 0.454 (10th percentile 0.395, minimum 0.382).
- **R4 robust, 64/64.** No activity gate saves >= 10% of exposure while keeping damage within 1.25x of continuous
  delivery. Among gates that save >= 10%, the best damage ratio has median 2.04x (10th percentile 1.48x, minimum 1.34x).
- Separation (Spearman) is not computable, because no set failed any statement.

**Verdict per PREREG s8: R1, R3 and R4 are "robust".**

## Decision changed
- The registry evidence for `intervention` (module and slot) now says the three statements hold in 64/64 sampled
  parameter sets (G5). The magnitudes stay reference-point values. The slot stays **gated** with headline none.
- **Gated delivery stays parked** (R4 >= 50%). *(Corrected in round 216, reviewer R-20261207-1:)* the R4 verdict is robust to the sampled rates (x0.5-x2), conditional on the untested assumption that damage accrues linearly in activity with no threshold; G5 did not vary the damage form. (Earlier wording, withdrawn: "rest on a robust structural reason".) Not one
  parameter set.
- Caveat: robustness covers the sampled ranges (x0.5 to x2 on eight rates; long-lived share 0.3 to 0.9; background
  suppression 0.15 to 0.5) and the core's two commitments: a non-depletable CD19-negative pool, and monotone damage.
  It says nothing about whether the core describes patients; its predictive slot is FAILED.

Sources: experiments/g5-robust/PREREG-G5.md, run_g5.py, g5_result.json (4062d0e); lumen/registry.py.

Next queue item: none gated. W1 is due 2026-12-14 and W2 is blocked, so the next run applies rule 9 / 9b. Round 215 is
an audit round (rounds 211-214).
