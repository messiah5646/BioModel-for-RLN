# PREREG-G9: activation-block gating under linear damage - robust or a near-cutoff artefact?

Queue item G9 (from the G8 s5 deviation, round 222). Written and pushed in round 223, 2026-12-07, **before** any G9 run.
Analysis in a later scheduled run, at least 1 hour after this push (rule 12b). Label: Hypothetical (simulation); Count: sets.

## 1. Question
In G8, activation_block at 0.4 failed R4 under linear damage in 64/64 sets (best gate 0.60x exposure, 1.20x damage).
1.20x is close to the 1.25x cutoff and only one strength was run. Is it robust?

## 2. Design
- The 64 G5 sets (`run_g5.draw`, seed 20261207). Linear damage only (core unchanged, no dmg_form key).
- activation_block at strengths 0.2, 0.4, 0.6, 0.8 (20/40/60/80% of max 1.0).
- Gate thresholds f x untreated activity_end, f in {0.2,0.5,0.8,1.0,1.5,3.0}, delay 0 (as G5/G6/G8).
- R4 fails (gating pays) if some gate has exposure <= 0.90 of continuous and damage <= cutoff x continuous; cutoff 1.25 (as before)
  and 1.10 (stricter).
- A run that errors counts as R4 holding (gating not shown to pay), the conservative side for this question.

## 3. Decision rule (fixed now)
- R4 fails in >= 90% of sets at >= 3 of 4 strengths with cutoff 1.25 AND at >= 2 of 4 strengths with cutoff 1.10 -> **ROBUST**:
  ledger and registry say activation-block gating pays under every damage form tested.
- Otherwise -> **SPECIFIC**: they say the linear-damage pass is strength/cutoff-specific, and gated delivery stays
  damage-form-dependent for every class.

## 4. Positive control
Strength 0.4 with cutoff 1.25 must reproduce G8 (R4 fails 64/64). Otherwise INVALID, no decision.

## 5. Trivial baseline
CD19 at 0.2 under linear damage (R4 holds 64/64, G5/G6/G8) is the "gating does not pay" reference; it is not re-run.

## 6. What this cannot tell
Whether activation blocking in people behaves like the model's s_B block, or which damage form is true for human LN.
