# RESULT-BQ19 (round 334, 2026-12-10 05:53 UTC): CLASS-NEUTRAL

New value: first class comparison at a matched antibody fall and matched schedule; separates class from duration.
Hypothetical (simulation; Count: 64 sets x 6 cells). Foreground run 05:53:34 (PREREG 16153fa at 04:24:14; 1 h 29 min).

Reached the target (antibody at day 180 = 50% of SOC, continuous) in calibrated rows: plasma_targeting 384/384,
antibody_clearance 384/384, cd19_depletion 8/384, activation_block 0/384. So only two classes enter the comparison.

Median damage ratio vs SOC / week-52 responder share:

| cell | plasma sus | plasma 6m | clearance sus | clearance 6m |
|---|---|---|---|---|
| S1 linear | 0.44/1.00 | 0.59/1.00 | 0.54/1.00 | 0.82/0.33 |
| S1 threshold | 0.35/1.00 | 0.35/1.00 | 0.17/1.00 | 0.58/0.31 |
| S4 linear | 0.91/0 | 0.93/0 | 0.91/0 | 0.96/0 |
| S4 threshold | 0.53/0 | 0.54/0 | 0.36/0 | 0.64/0 |
| S5 linear | 0.51/1.00 | 0.63/1.00 | 0.56/1.00 | 0.81/0.73 |
| S5 threshold | 0.45/1.00 | 0.46/1.00 | 0.26/1.00 | 0.57/0.73 |

- Best sustained class: plasma targeting in the 3 linear cells, antibody clearance in the 3 threshold cells (3/3 split; margin
  cells 4/6). Rule: no class best in >= 5/6 -> **CLASS-NEUTRAL**.
- The winning class flips with the damage form, which open data cannot tell apart (r219, C11). So LUMEN cannot name a class.
- Duration (descriptive): sustained beats the 6-month course in 6/6 cells for both classes (plasma's margin is tiny under threshold).
- Descriptive, not a PREREG rule: as a 6-month COURSE, plasma targeting beats clearance in 6/6 cells, and the clearance course
  loses the week-52 response (S1 0.31-0.33, S5 back to SOC 0.73), while the plasma course keeps it (1.00). In the model, a
  time-limited course needs to remove the antibody source, not just the antibody.
- Also descriptive: CD19 depletion and activation blocking cannot halve antibodies by 6 months in LUMEN (8/384, 0/384),
  because long-lived plasma cells keep making antibody (model assumption, r286-290 caveats apply).
- Action (per PREREG): rule 8 entry. LUMEN's ranking names only "sustained antibody lowering"; no drug class is named.

**Audit r335 correction:** for plasma targeting under threshold damage, sustained vs 6-month course differ by only 0.0003-0.005 (a tie). Duration matters for clearance in 6/6 cells, and for plasma targeting only under linear damage.
