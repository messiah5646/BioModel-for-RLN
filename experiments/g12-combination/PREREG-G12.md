# PREREG-G12: do two effector classes combine synergistically, additively or antagonistically in the RLN core?

Round 234, 2026-12-08 ~06:00 UTC. Written and pushed BEFORE any combination is simulated (rule 12b: analysis >= 1 h later).
Simulation only; label ceiling Hypothetical.

## New value (rules 9c / 9e; Part 0.13 s9)
No combination of effector classes has ever been run on the core (grep "combin|synerg" over experiments/control, g5, g8,
rounds 208-229 and lumen/layers/intervention.py: only "no combined benefit-harm score" in C10). Part 0.13 s9 asks for synergy,
antagonism and compensation. Combinations are how refractory LN is treated in practice (CD19 + BCMA CAR-T; rituximab then
belimumab, i.e. depletion + activation block; depletion + plasma exchange), so the intervention slot cannot currently say
anything about them. Duplicate check for registry H-07 (T-cell help) done in the same round: a lumped T-help block acts on
s_B exactly as the existing activation_block class (G8/G9), so a lumped H-07 pre-check has no new value and is not run.

## Decision at stake
Adds one statement (R6) per class pair to the `intervention` slot text and registry (class C, Hypothetical):
"synergistic" / "antagonistic" / "additive or mixed" across the 64 G5 parameter sets. If any pair is synergistic in
>= 48/64 sets, registry gets a C-class entry naming that pair as the combination worth testing first in refractory-LN data;
if all pairs are additive or sub-additive, the slot records that the core gives no structural reason to combine.

## Design (fixed)
- Parameter sets: the 64 sets of run_g5.draw (seed 20261207; set 0 = reference), default core, linear damage (no dmg_form).
- Classes at the G8 strengths (40% of each class's max): cd19_depletion 0.2, plasma_targeting 0.2, activation_block 0.4,
  antibody_clearance 0.2. Continuous from day 0, no gate, 104 weeks, intervention.DEFAULT_GRID.
- Combination effector: kill_b and kill_pl add, block multiplies, clear adds (the four effector channels of the core).
  Implemented in the experiment script, not in lumen/ (no frozen code changes).
- All 6 pairs of the 4 classes.
- Effect of a regimen on readout X: E = 1 - X_regimen / X_untreated, for X in {damage_104w (PRIMARY), autoantibody_104w,
  activity AUC}.
- Bliss reference: E_bliss = E_a + E_b - E_a*E_b. Per set and pair: synergistic if E_ab > E_bliss + 0.02; antagonistic if
  E_ab < E_bliss - 0.02; else additive. Also recorded: E_ab vs max(E_a, E_b) ("better than the better single").
- Pair verdict (primary readout): synergistic if >= 48/64 sets synergistic; antagonistic if >= 48/64 antagonistic;
  else additive or mixed.

## Controls (must pass before the verdict is read; else the run is INVALID)
- Negative control: combining a class with strength 0 of another reproduces the single-class run (|diff| <= 1e-9 in damage).
- Combinator control: cd19 0.1 + cd19 0.1 reproduces cd19 0.2 exactly (|diff| <= 1e-9), i.e. channels add as declared.

## Known limits, declared now
Kill rates on the same compartment add linearly, so pairs acting on overlapping compartments (cd19 + plasma) are expected to
saturate (sub-additive on Bliss) partly by construction. Pairs acting on different steps (production block x product
clearance) are the informative ones. Results hold for the declared core and damage form only; G6 showed damage form changes
gating verdicts, so the threshold form (A_c = 1x floor, G6 calibration) is a pre-declared SENSITIVITY on the primary readout.
