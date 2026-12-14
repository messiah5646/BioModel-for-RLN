# Round 264: observed rituximab-rescue response says LUMEN's refractory mix is too pessimistic

**New value:** the first external check of the BQ2 refractory-mixture model against an observed rescue response rate. It shows the r263 trial sizes are an upper bound.

**Result (post-hoc consistency check, not pre-registered; the observed value was read in r261; experiments/bq2-regimen/rescue_consistency.json):**
- Observed: the 2026 systematic review of rituximab rescue in relapsing/refractory LN (PubMed 42806593, n 445) reports 12-month overall renal response 0.70 (95% CI 0.51-0.86).
- Model, with CD19 depletion and "damage-only patients respond to nothing" (declared in r263):
  - BQ6 damage-only share 0.36 predicts 0.43 (0.32 if a quarter of active patients are S4);
  - only damage-only share <= 0.23 with no S4 reaches the observed lower bound 0.51;
  - with no damage-only and no S4 patients the model gives 0.66.

**Reading (Hypothetical):** the model and the observation disagree at BQ6's central estimate. Three explanations, none decidable on open data:
1. Rescue cohorts hold fewer damage-only patients than repeat-biopsied non-responders. They also include relapsing patients, who respond better.
2. "Damage-only patients respond to nothing" is too strict: proteinuria can halve without immune activity, e.g. through RAAS blockade.
3. The model's S1 response to CD19 depletion (0.44) is too low.

**Decision changed:** the r263 trial sizes (42-45/arm at damage-only share 0.36) are flagged as an UPPER bound. The ranking "activity enrichment beats an S4 marker" does not depend on this, because both designs shift together. Next model step, if data allow: a non-zero response probability for damage-only patients. That would need patient-level proteinuria by baseline CI (DATA-NEEDS.md, field 1+3).

**Next:** audit r265.
