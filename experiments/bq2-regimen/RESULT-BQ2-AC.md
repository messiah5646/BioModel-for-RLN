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

**Robust regimen (top 3 for every type under both forms): NONE.** (Verdict "stratify first" conditional on S4 share >= ~0.25-0.3; see amendment.) Nearest: Ab-clearance then plasma targeting (sequence) is top 3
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
**H-10 both-or-neither switch reproduced by construction on 64 sets (declared C13 loop; not evidence):** local hit alone 0/64, systemic alone 0/64, both 64/64 (both forms).

## Verdict (PREREG decision): NONE robust -> "stratify first"
A trial of any systemic regimen in unselected refractory LN loses a third of its power to S4-type patients by construction; the
design needs a type marker (S4: kidney-local activity with cleared serology), and for S4 a kidney-directed arm.

## Limits
S4's response depends on the C13 loop that is declared, not fitted (the 0/64 is structural); G13 (r241) found the S4 signature
only in cases attributed to chronic damage. Exposure units differ by class, so dominance across classes is coarse. The PREREG's
absolute UPCR arm (<= 0.7) is not definable in core units (deviation, recorded in run_bq2.py before running).

## Amendment (audit r255, reviewer R-20261208-1; descriptive-only, post hoc, on committed bq2_result.json; s4_share_sweep.py)
All trial sizes above assume the PREREG fallback mix of equal thirds. No S4 case is confirmed in open data (G13 r241: 3 discordant,
all attributed to damage; BQ1 r243: 0 S4 in 6). n per arm, all-comers (D1) vs marker-excluded at Se 0.8 / Sp 0.7 (D2):
| S4 share | 0 | 0.05 | 0.1 | 0.2 | 0.25 | 0.3 | 1/3 |
|---|---|---|---|---|---|---|---|
| linear D1 / D2 | 10/10 | 13/11 | 16/11 | 24/14 | 29/15 | 34/17 | 38/18 |
| threshold D1 / D2 | 10/10 | 14/11 | 17/12 | 26/15 | 32/16 | 38/18 | 43/19 |
The marker halves the trial only at S4 share >= 0.3 (linear) / >= 0.25 (threshold). **'Stratify first' is conditional on a
material S4 share; at S4 share 0 the all-comers trial needs ~10 per arm and stratification adds nothing.**

## Amendment 2 (round 263; descriptive-only, post hoc, not pre-registered): damage-only share from BQ6
BQ6 (r258, n 36) found 36% (14-67%) of non-responders without histological activity. Script s2_s4_grid.py (s2_s4_grid.json) adds these damage-only (S2) patients, declared to respond to nothing, on top of the r255 S4 sweep. Results are n per arm for linear / threshold damage:

| S2 share | S4 fraction of active | D1 all-comers | D2 S4 marker | D3 activity marker |
|---|---|---|---|---|
| 0 | 0 | 10 / 10 | 10 / 10 | 10 / 10 |
| 0.36 | 0 | 42 / 45 | 42 / 45 | 22 / 23 |
| 0.36 | 0.25 | 71 / 79 | 58 / 63 | 45 / 49 |
| 0.36 | 0.5 | 130 / 153 | 90 / 99 | 91 / 106 |
| 0.67 | 0.25 | 183 / 203 | 169 / 184 | 86 / 96 |

**Reading:** at the BQ6 central estimate, the damage-only share sets trial size more than the S4 share does.
- An activity marker (D3: keeps 80% of active patients and 30% of damage-only) about halves n when there are no S4 patients, and cuts it by about 37% when S4 is 25% of the active (audit r265 correction).
- An S4-specific marker (D2) saves at most a third.
- So the useful enrolment filter is "active vs chronic", which is exactly BQ4's pre-registered marker criterion. It is not "S4 vs other".
**Label:** Hypothetical.

## Amendment 3 (round 264; post-hoc, not pre-registered): consistency with observed rituximab rescue
Model with CD19 depletion predicts responder rate 0.43 at damage-only share 0.36 (0.66 with none). Observed 12-month ORR in the 2026 SR (PMID 42806593, n 445) is 0.70 (0.51-0.86). So Amendment 2's trial sizes are an upper bound; the D3 > D2 ranking stands. See rescue_consistency.json.
