# RESULT-BQ2 parts A-C: regimen search per refractory type + trial size (round 242)

Run 2026-12-08 ~10:00 UTC; PREREG-BQ2 f7b1084 (08:45:52); script ddc7ce4 committed before running. Hypothetical (simulation;
Count: 64 G5 parameter sets per type, not patients). Controls: core match 6e-9 relative, zero-strength = untreated. All 384
set x type x form units calibrated. Outputs: bq2_result.json, bq2_analysis.json (analyse_bq2.py).

## Part A/B - best regimens (median damage_104w / untreated, among regimens non-dominated in >= 32/64 sets)
| Type | linear damage | threshold 1x damage |
|---|---|---|
| S1 reservoir | plasma + Ab-clearance 0.035; Ab-clearance then plasma 0.081; plasma 40% 0.106 | Ab-clearance 80% 0.024; Ab-clearance then plasma 0.032; Ab-clearance 40% 0.032 |
| S4 local loop (systemic only) | plasma + Ab-clearance 0.82; Ab-clearance then plasma 0.83; plasma 40% 0.84 | Ab-clearance 80% 0.078; 40% 0.10; 20% 0.16 |
| S4 + 90-day local hit | plasma + Ab-clearance + hit 0.054 (hit alone 0.84) | Ab-clearance 80% + hit 0.019 (hit alone 0.21) |
| S5 severity tail | plasma + Ab-clearance 0.045; Ab-clearance then plasma 0.095; plasma 40% 0.14 | Ab-clearance 80% 0.039; Ab-clearance then plasma 0.052; Ab-clearance 40% 0.052 |

**Robust regimen (top 3 for every type under both forms): NONE.** Nearest: Ab-clearance then plasma targeting (sequence) is top 3
in 5 of 6 cells (misses S4 threshold). The winner flips with the assumed damage form (linear -> plasma + clearance pair;
threshold -> clearance alone), the same dependence G6 found for gating.

## Part C - trial (responder: 52-week UPCR <= 0.5 x baseline; standard care = background suppression only)
| Population | SOC responders | Best regimen | n per arm (80%, alpha 0.05) |
|---|---|---|---|
| Equal thirds S1/S4/S5 | 36-38% | 67% | 38 (linear) / 43 (threshold) |
| S1 only / S5 only | 34% / 73-77% | 100% | 5 / 22-26 |
| S4 enriched (systemic regimen) | 0-2% | 0% | not testable |
| S4 enriched, regimen + 90-day local hit | 0% (hit alone 0/64) | 64/64 | tiny |
The trial ceiling in a mixed population is set by the S4 share: no systemic regimen moves S4 responders off 0/64.
**H-10 both-or-neither switch replicated on 64 sets:** local hit alone 0/64, systemic alone 0/64, both 64/64 (both forms).

## Verdict (PREREG decision): NONE robust -> "stratify first"
A trial of any systemic regimen in unselected refractory LN loses a third of its power to S4-type patients by construction; the
design needs a type marker (S4: kidney-local activity with cleared serology), and for S4 a kidney-directed arm.

## Limits
S4's response depends on the C13 loop that is declared, not fitted (the 0/64 is structural); G13 (r241) found the S4 signature
only in cases attributed to chronic damage. Exposure units differ by class, so dominance across classes is coarse. The PREREG's
absolute UPCR arm (<= 0.7) is not definable in core units (deviation, recorded in run_bq2.py before running).
