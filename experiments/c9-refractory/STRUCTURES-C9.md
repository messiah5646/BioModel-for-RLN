# C9 (round 211): what "refractory" could mean in the six-state core, and what each reading uniquely predicts

Grep before starting (2026-12-07): 'refractor' in AUTONOMOUS-QUEUE.md, docs/, experiments/ hits r20/r68 literature maps,
r88 (refractory-LN cohorts pooled by mechanism), D7 (responsive vs refractory), P6 (plasma-cell reservoir, not open),
r110/r118 (long-lived plasma cells as the reservoir; not identifiable on open data). No round adds a state.

Core states: B (CD19+ B), Ps (CD19+ short-lived plasmablasts), Pl (CD19- long-lived plasma cells), Ab, activity, damage.

| # | Structure | Already expressible in the core? | Unique prediction (what the others do not predict) | Open data that could test it |
|---|---|---|---|---|
| S1 | Reservoir: refractory = large CD19- Pl share | yes, a parameter regime (high Pl source / long Pl life) | after CD19/CD20 depletion, autoantibody persists; a plasma-cell-directed class beats anti-CD20 in refractory patients (class x refractory interaction) | refractory-LN cohorts by class (r88): anti-CD20 k 5, plasma-cell k 1 |
| S2 | Damage-dominant: proteinuria is chronic damage, not activity | yes, a regime (high initial damage) | serology and activity respond, proteinuria does not, under every class alike | per-biopsy chronicity: not public (r108) |
| S3 | Drug-specific escape (exposure, anti-drug antibodies, incomplete depletion) | no, and not structural | switching to any other class recovers first-line response rates | patient-level drug levels: not open |
| S4 | A non-B driver the drug does not touch (myeloid / complement / IFN) | no, needs a new compartment (forbidden by the r79 stop rule without evidence) | response to a mechanism-different class, not to deeper B-lineage depletion | kidney myeloid programme Emerging only (r113, n 9 vs 24) |
| S5 | Null: refractory = the severe tail | yes (baseline severity) | CR falls smoothly with severity; no class-specific effect | r106: severity is a lower ceiling (one cohort) |

Only S1 has an open, class-level discriminating test (S1 vs S5): a plasma-cell-directed vs anti-CD20 CR contrast in
refractory-LN cohorts. power_c9.py sizes it.
