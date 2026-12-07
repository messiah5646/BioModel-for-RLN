# Round 211: a refractoriness state cannot be justified on open data - the one discriminating test has power 0.10 with the one plasma-cell cohort that exists, so C9 is parked

Scheduled run 2026-12-07 07:24 UTC. Item: C9 (rule 9b capability item from round 208): a refractoriness state in the
six-state core.

**Decision this can change:** whether `core_rln` gains a refractoriness state, and in which form. If open
refractory-LN cohort data can detect the class difference that the reservoir reading predicts (power >= 0.80 at a
3-fold CR odds ratio, with cohort numbers open data plausibly hold) -> pre-register that class-contrast test next run
(rule 12b); if not -> park C9 with this pre-check, add no state (round-79 stop rule holds), and say which readings the
existing core can already express.

## What "refractory" could mean (experiments/c9-refractory/STRUCTURES-C9.md)
Five readings, with what each uniquely predicts:
- **S1 reservoir**: a large CD19-negative long-lived plasma-cell share. The core can already express it as a parameter
  regime. Unique prediction: in refractory patients, plasma-cell-directed drugs beat anti-CD20.
- **S2 damage-dominant**: proteinuria is chronic damage. Expressible as a regime (high starting damage). Testing it
  needs per-biopsy chronicity, which is not public (round 108).
- **S3 drug-specific escape** (exposure, anti-drug antibodies, incomplete depletion): not structural; needs
  patient-level drug levels (not open).
- **S4 a non-B driver** (myeloid, complement, interferon): would need a new compartment; the evidence is Emerging only
  (round 113, n 9 vs 24 kidneys). The round-79 stop rule forbids adding it without evidence.
- **S5 null**: refractory = the severe tail.

Only S1 vs S5 has a class-level test that open data could run.

## Power pre-check (simulation; script 5bfc8c3 committed before the run, result write-once c3f6e5b)
Inputs are round-88 numbers already committed: 5 anti-CD20 refractory-LN cohorts (94 patients, CR 0.23),
between-cohort tau^2 0.58, plasma-cell cohort size 12. 4000 simulations per cell, random-effects meta-regression,
Hartung-Knapp test (primary).
- Procedural: with the **1** plasma-cell cohort round 88 found, power to detect a 3-fold CR odds ratio is **0.10**
  (0.24 with 3 cohorts, 0.31 with 5).
- Procedural: at tau^2 0.58, 80% power is **never reached for a 2- or 3-fold** ratio, even with 20 plasma-cell cohorts
  (0.30 and 0.59). A 5-fold ratio needs 12 cohorts (8 at tau^2 0.30).
- Count: a PubMed search (refractory lupus nephritis AND daratumumab/bortezomib/BCMA/plasma cell, 2026-12-07) returns
  31 records of every type, mostly reviews and case reports. Round 88 found 1 poolable cohort. Type-I rate under the
  null is 0.02-0.04 (conservative).

## Result
- **Verdict: UNDERPOWERED. C9 is parked** with this pre-check (POW1 lesson). No state is added to the core.
- Hypothetical: refractoriness stays an inclusion label. The core can already represent the two open-data-compatible
  readings (S1, S2) as parameter regimes for structural (controllability) questions, which is the only use the
  `intervention` slot allows.
- **Decision changed: none** to slot statuses or labels. The C9 route is closed until a new data type appears:
  >= 12 refractory-LN plasma-cell-directed cohorts, or open per-patient autoantibody kinetics after CD19/CD20 depletion
  (the P6 condition, round 118).

Sources: experiments/c9-refractory/power_c9.py, power_c9_result.json, STRUCTURES-C9.md;
experiments/rln-evidence/RESULT-r88.md; PubMed search (query above).

Next queue item: C10 toxicity / exposure-harm axis (W2 weekly is blocked: GEO and CELLxGENE are unreachable).
