# RESULT G12 (round 236, 2026-12-08; PREREG 54a0c39 05:54:40 UTC, script e1e2581 06:54:05, run started 06:54:51 UTC)

Controls VALID (negative control and combinator control both |diff| = 0). g12_result.json md5 8a767f75.

## Primary: 104-week damage, linear damage form, 64 sets - no pair synergistic or antagonistic (verdict "additive or mixed" for all 6)
| Pair (40% of max each) | syn / add / ant (of 64) | median E_ab - Bliss | beats better single |
|---|---|---|---|
| cd19 + plasma | 0 / 59 / 5 | -0.012 | 64/64 |
| cd19 + activation block | 0 / 43 / 21 | -0.014 | 64/64 |
| cd19 + antibody clearance | 8 / 56 / 0 | +0.009 | 64/64 |
| plasma + activation block | 0 / 64 / 0 | -0.001 | 64/64 |
| plasma + antibody clearance | 0 / 64 / 0 | -0.000 | 64/64 |
| activation block + antibody clearance | 20 / 44 / 0 | +0.014 | 64/64 |

## Sensitivity (pre-declared): threshold damage, A_c = 1x untreated floor, calibrated (64/64 calibrated)
cd19 + activation block becomes **sub-additive (antagonistic on Bliss) in 62/64 sets** (median -0.082); cd19 + plasma 27/64,
plasma + activation block 10/64 antagonistic; no pair synergistic; every pair still beats its better single in 64/64.

## Secondary readouts
Autoantibody at 104 weeks: additive in 64/64 for every pair. Activity AUC: sub-additive (62-64/64) for every pair with a
B-lineage depletion class, i.e. the combined effect on activity saturates.

## Reading
Hypothetical (simulation; Count: sets, not patients). In this core, combining classes always helps (64/64 better than the
better single) but never more than independent action predicts; the only robust departure is the opposite (sub-additivity),
strongest for CD19 depletion + activation block when damage needs above-floor activity. Descriptive aside, not evidence: a
depletion-then-activation-block regimen (rituximab + cyclophosphamide then belimumab, PMID 32755035, screened in G11) is a real
trial design; this result gives a structural reason to expect its add-on gain to be smaller than independent action would
suggest, only under the threshold damage form. Partly by construction (kill rates add on overlapping compartments; PREREG s Known limits).

Erratum (audit r240, 2026-12-08): G12 gave both classes concurrently from day 0. The aside above compares it with a
sequential (depletion THEN activation block) regimen; this run does not test sequencing, so that link is unsupported here.
Sequencing is tested in BQ2 part B (12 sequences, PREREG-BQ2).
