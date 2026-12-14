# RESULT-BQ4 part C: what a type marker's accuracy is worth in trial size (round 247)

Run 2026-12-08 11:54:22 UTC (PREREG-BQ4 1f19f0b 10:54:12; script dda5a5c committed before). Hypothetical (simulation on BQ2
outputs; Count: parameter sets). Output bq4c_result.json.

Population equal thirds S1/S4/S5. D1 all-comers (best systemic regimen vs SOC): n 38 (linear) / 43 (threshold) per arm.
D2 = enrol marker-negative only:
| Se (S4) | Sp | D2 n per arm (linear / threshold) | screened per arm | <= half of D1? |
|---|---|---|---|---|
| 0.6 | 0.7-1.0 | 21-26 / 23-28 | 27-47 | no |
| 0.7 | 0.9-1.0 | 18-19 / 20-21 | 24-31 | yes |
| 0.8 | 0.7-1.0 | 15-18 / 17-19 | 21-36 | yes |
| 1.0 | any | 10 / 10 | 15-22 | yes |
Halving region: **Se >= 0.8 at any Sp >= 0.7, or Se 0.7 with Sp >= 0.9.** The coordinator-relayed accuracy of the evidence pack
(sCD163 vs biopsy activity, ~0.75-0.87; commits b82fc02 / 14b1891, not yet scored under BQ4 part A) sits at the edge of this region.
D3 (marker-positive, systemic + 90-day local hit vs SOC): n 1-4 per arm - an artefact of the structural 0/64 vs 64/64 S4 switch
(normal approximation invalid at 100% response); read only as "the S4 arm effect, if the loop is real, is very large".

Caveats: the marker's accuracy against biopsy *activity* is not its accuracy for S4 vs S2 *after* serology clears (BQ4 part B asks
whether it was ever measured there). S1/S5 respond 100% to the best regimen in the core (structural). Part A (fixed queries) runs next.
