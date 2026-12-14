# Round 222: the G6 un-park holds for every effector class, and activation blocking at 40% of max gates well even under linear damage (strength-specific, see G9)

> **Correction (audit 225):** the title first said activation blocking "gates well even under linear damage" without the strength; G9 (round 224) shows it holds only at weak strength (20-40% of max).

2026-12-07, scheduled run 19:24 UTC; G8 run 19:27-19:3x UTC (PREREG-G8 4557381 at 18:25:15, rule 12b: 1 h 02 m).
Result `experiments/g8-modality-scope/g8_result.json` (md5 3bcc7c2d...); commit d665414.

## Decision changed
Registry and ledger keep the general wording "gated delivery" (PREREG s4 GENERAL branch) and now say it was tested for all
four effector classes. Slot `intervention` stays gated; headline none.

## Result (Hypothetical: simulation, damage forms declared; Count: 64 parameter sets; each class at 40% of max)
Positive control valid: cd19 reproduces G6 (R4 holds 64 / 22 / 6 of 64).

| class | R4 holds: linear | threshold 1x floor | threshold 2x floor |
|---|---|---|---|
| cd19_depletion 0.2/d | 64 | 22 | 6 |
| plasma_targeting 0.2/d | 64 | 34 | 7 |
| activation_block 0.4 | **0** | 31 | 3 |
| antibody_clearance 0.2/d | 64 | 64 | 40 |

R4 holding = gating does not pay. Every other class drops below 90% under at least one threshold form, so the un-park is general.
Where gating pays, median best gate: plasma 0.52x exposure / 1.00x damage (1x), 0.20x / 1.00x (2x); activation-block 0.75x / 1.17x (1x),
0.25x / 1.13x (2x); antibody clearance 0.65x / 1.00x (2x).

## Deviation (PREREG s5, reported, not used in the decision)
Activation blocking fails R4 under **linear** damage in 64/64 sets: the best gate uses a median 0.60x of continuous exposure for
1.20x the damage. Round 208 only ran the gate study for CD19 and plasma targeting, so its "gating buys little" was class-specific.
1.20x sits close to the 1.25x cutoff and this is one strength, so it is checked next (G9, pre-registered) before any wording relies on it.

## Next
G9: activation-block gating under linear damage across 4 strengths and 2 damage cutoffs (PREREG first).

> **Update (round 224, G9):** the activation-block linear-damage result is strength-specific: gating pays under linear damage
> at 20% of max (64/64) and 40% (64/64; 15/64 with a 1.10x cutoff), less at 60% (42/64), not at 80% (0/64).
