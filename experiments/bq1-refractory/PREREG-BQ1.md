# PREREG-BQ1: what makes lupus nephritis refractory? (umbrella; rule 9f)

2026-12-08 ~08:50 UTC, pushed BEFORE any part B/C data are extracted. Parts run >= 1 h after this push (rule 12b), across slots.
Part A is G13 (PREREG-G13, a5f5540), unchanged.

## New value (9c/9e)
C9 (r211) parked refractoriness because the only class-level test had power 0.10. No round has used per-patient trajectories
after deep B-lineage therapy, a data type that can separate the explanations directly (C13 signatures, r237).

## Competing explanations (registry): S1 plasma-cell reservoir (H-01), S2 damage-only (H-05), S4 kidney-local loop (H-04/H-10),
S5 severity tail.

## Part B - extraction (fixed)
Sources: G13's 5 queries + `lupus nephritis rituximab refractory` + `lupus nephritis refractory case series`, 2010-2026, <= 30
each; PMC open full text via the connector for any source with per-patient tables or text. A patient is **eligible** if refractory
or relapsing LN was treated with a B-lineage therapy (rituximab, obinutuzumab, CD19/BCMA CAR-T, daratumumab, BCMA) and >= 2
post-therapy time points of BOTH serology (anti-dsDNA or C3) and proteinuria are given. Recorded: therapy class (CD19/CD20 vs
plasma-directed), time, anti-dsDNA, C3, proteinuria, eGFR, repeat biopsy activity/chronicity. Duplicate cohorts counted once.

## Part C - comparison (fixed)
Per patient, last post-therapy point >= 3 months: serology ratio s = anti-dsDNA/baseline (or C3 baseline/C3 if no dsDNA),
proteinuria ratio q. Two per-patient models of log q over time points: M-track (log q = a + b*log s; proteinuria follows serology,
S1/S5) and M-floor (q = floor + c*s, floor > 0; proteinuria keeps a serology-independent part, S2/S4); compared by BIC
(M-floor needs >= 3 points, else the patient is classified by the rule below only).
Rule classes: concordant responder (s <= 0.5 and q <= 0.5); discordant (s <= 0.5, q > 0.5) -> S4 if a repeat biopsy shows activity
(AI >= 2 or "active lesions"), S2 if only chronicity, S2/S4 otherwise; serology non-responder under CD19/CD20 that responds after a
plasma-directed agent -> S1; serology and proteinuria both non-responding -> S5/escape.

## Decision (fixed)
n_assess = eligible patients. If n_assess < 10 -> **UNDERPOWERED** (parked with the count and the data needed).
Otherwise the type share with 95% Wilson CI is reported, and:
- **ONE DOMINANT** if one class (S1, S2/S4 discordant, S5) holds >= 60% with CI lower bound > 1/3 -> LUMEN gets a refractoriness
  specification of that kind (C9 re-opens; a structural addition needs its own PREREG).
- **MIXTURE** if >= 2 classes each >= 20% -> a patient-type rule (signature table) is added to the registry and BQ2 runs per type.
- **NOT SEPARABLE** otherwise.
Label ceiling: Emerging (published, selected case series).

## Part D - synthesis round: registry H-01/H-04/H-05/H-10 status, ledger row, decision above.
