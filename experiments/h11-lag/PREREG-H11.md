# PREREG-H11: does a months-long proteinuria repair lag change BQ2's trial size? (rule 9 (iv) pre-check)

2026-12-08 ~11:03 UTC, pushed before any lagged run; runs >= 1 h later (rule 12b). Hypothetical (simulation).

## New value (9c)
H-11 (r246) says proteinuria may lag immunological remission by months (membranous nephropathy, PMID 21784898). The core lets UPCR
follow activity within weeks. Derivation (no run needed): damage_104w does not depend on a UPCR lag, so BQ2's regimen RANKINGS
(parts A-B) cannot change; only responder fractions and trial n (part C) can. This pre-check measures that.

## Method (fixed)
Same 64 G5 sets, types S1/S4/S5, both damage forms, BQ2's best regimens (linear: plasma_targeting+antibody_clearance; threshold:
antibody_clearance@80), SOC, and S4 + local hit. Lagged proteinuria Q: dQ/dt = (UPCR_instant(t) - Q)/tau, Q(0) = UPCR_instant(0),
tau in {30, 90, 180} days (tau -> 0 reproduces BQ2: control, must match BQ2 responder counts exactly).
Responder: Q(364)/Q(0) <= 0.5. Recompute BQ2 part C n per arm (equal thirds; S4-enriched with hit).
## Decision (fixed)
- If at tau = 90 the mixed-thirds n per arm changes by > 25% vs BQ2 under either damage form -> **LAG MATTERS**: trial-design
  layer gets a repair-lag parameter (own PREREG), and BQ2's trial n is reported as a range over tau.
- Otherwise -> **PARK H-11** (lag real or not, it does not change the design numbers at a 52-week endpoint).
