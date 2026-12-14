# Round 263: with BQ6's damage-only share, trials need an activity filter more than an S4 marker

**New value:** puts the first empirical input (BQ6: 36% of non-responders lack histological activity) into the BQ2 trial-size model, which until now assumed no damage-only patients.

**Result (Hypothetical; descriptive sensitivity on committed BQ2 output, no new core runs; experiments/bq2-regimen/s2_s4_grid.json):**
- At damage-only share 0.36, an all-comers refractory trial needs 42-45 patients per arm even with no S4 patients (previously 10). It needs 71-79 if a quarter of active patients are S4.
- Enrolling only active patients (keeping 80% of active and 30% of damage-only) brings this to 22-23 (about half) and 45-49 (about 37% fewer; corrected by audit r265, which found 'about half' held only with no S4).
- An S4-specific marker saves at most a third.

**Decision changed:** BQ2's design guidance moves from "stratify by S4" to **"enrich for activity first"** (any activity measure: repeat-biopsy AI, or a validated urine marker such as the usCD163 candidate). BQ4's activity-vs-chronicity criterion is therefore the right one. BQ4-C's "S4 marker halves n" is superseded at the BQ6 estimate. All of this is Hypothetical: the S2 = no-response assumption is declared, and BQ6 is UNDERPOWERED (n 36).

**Next:** W1 weekly 2026-12-14; audit r265.
