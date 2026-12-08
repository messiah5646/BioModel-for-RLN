# AUDIT round 265 (rule 10) of rounds 261-264

**New value:** checks the BQ7 verdict, the data-needs power numbers and the two descriptive BQ2 amendments before they guide design.

## Verdict: PASS with one wording correction (overstatement in r263) and one count clarification (r261)
- No change under lumen/ or tests/ since r260.
- r261: fit_bq7.py re-run gives UNDERPOWERED (0 cohorts / 0 patients). Fit code (8140eb1) was committed before the first search (17:56:44; PREREG 16:54:09 + 1 h 2 min). The round doc said "15 open full texts"; corrected to "15 requested, 13 returned text, one being the 2026 SR". RESULT-BQ7 already stated this correctly.
- r262: power_bq7b.py re-run reproduces every cell (n 30 -> 0.47 at OR 0.75).
- r263: s2_s4_grid.py re-run is identical minus stamps. **Correction:** "activity enrichment about halves n whenever S4 is 0-25% of the active patients" was true only with no S4 (42 -> 22). At S4 = 1/4 it is 71 -> 45, about -37%. Fixed in the round doc, RESULT-BQ2-AC Amendment 2, DISCOVERY-REGISTRY, BIG-QUESTIONS and DECISION_LOG. The ranking (activity > S4 marker) stands.
- r264: rescue_consistency.py re-run is identical minus stamps. It was correctly labelled post hoc, and the population caveat (relapsing + refractory) was stated.
- r263 and r264 are descriptive sensitivity analyses on committed BQ2 output. They make no outcome-data test claims, so no PREREG was needed. Both are labelled Hypothetical / post hoc.
