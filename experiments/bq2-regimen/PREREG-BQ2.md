# PREREG-BQ2: which regimen, and which trial, would refractory LN need? (umbrella; rule 9f) - SIMULATION ONLY

2026-12-08 ~08:50 UTC, pushed before any regimen is simulated; parts >= 1 h later. Label ceiling Hypothetical.

## New value (9c/9e)
G12 (r236) tested only fixed pairs on one patient type; C13 (r237) added a kidney-local type. No round has searched regimens
(order, timing, dose) per refractory type or linked a regimen to the trial size it would need.

## Part A - regimen search (fixed)
Patient types: S1 reservoir, S4 local loop (C13 sketch), S5 severity tail (C13 definitions), each on the 64 G5 parameter sets
(type modifications applied on top of each set; S4 loop parameters as C13). Damage forms: linear, threshold 1x (G6 calibration).
Regimens: 4 single classes at 3 doses (20/40/80% of max); 6 pairs at 40%+40%; 12 sequences (A for days 0-90 then B to day 728);
for S4 also each of these + a 90-day kidney-local hit (C13 `local_hit` 2x). Horizon 104 weeks.
Score per regimen and set: damage_104w ratio to untreated (primary), exposure (effector-time) and harm (linear in exposure, C10).
A regimen is **dominated** if another has <= damage and <= exposure in that set.

## Part B - robustness (fixed)
Per type and damage form: rank regimens by median damage ratio among non-dominated ones. **Robust** = in the top 3 for every type
under both damage forms. **Type-specific** = top 1 for one type only.

## Part C - trial (fixed)
Best robust regimen (or best per type if none) vs standard care (background immunosuppression only, i.e. no effector), endpoint
"responder" = 52-week UPCR <= 0.5 x baseline AND <= 0.7 g/g-equivalent (core observe()). Patient population = the 64 sets x a type
mixture (BQ1 shares if available, else equal thirds). n per arm for 80% power, two-sided alpha 0.05, from the simulated responder
fractions (normal approximation); also with enrichment for the S4 discordance signature.
## Decision (Part D synthesis)
ROBUST REGIMEN EXISTS -> slot text + registry: "regimen X robust across types; trial n Y" (Hypothetical design guidance).
NONE -> "stratify first": the trial needs a type marker; registry H-04/H-10 link. Not clinical guidance.
