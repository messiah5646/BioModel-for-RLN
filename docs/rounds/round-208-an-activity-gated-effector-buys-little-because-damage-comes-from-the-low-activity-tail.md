# Round 208 — C8: a controllability layer, and why an activity-gated effector buys little

> **Process note (round 216, reviewer R-20261207-2).** R1-R5 and the parking decision are a C-item outcome, not pre-registered; G5 (r214) is the pre-registered check, with reference values known when its cut-offs were set.

**Run:** live, 2026-12-07, at Thomas's request ("build a better bio model to test ways to control SLE, especially
RLN or other methods like optogenetics on the immunity, and body").
**Item:** C8 (rule 9b capability item), opened and finished this round.
**Code:** `lumen/layers/core_rln.py`, `lumen/layers/intervention.py`, `lumen control`,
`experiments/control/run_c8.py`, `experiments/control/c8_result.json`, `tests/test_intervention.py` (17 checks).

**Equips:** the project had no way to ask what an intervention *can* reach, only how a trial would score. This
layer asks the structural question on the existing six-state core: where an effector acts, what strength holds a
target, what the timing costs in irreversible damage, and whether conditional (gated) delivery helps.

**Decision this can change:** whether LUMEN gains an `intervention` slot and, inside it, whether a *gated*
(conditionally activated) effector — the control structure a light- or logic-gated cell therapy would have — is
worth modelling further. If gating saves exposure at little damage cost → the slot keeps a gated module and the
next item pre-registers a test of it. If gating pays away the benefit → the slot ships structural reachability
only, and gated designs are parked with a stated reason.
**Result: the second branch.** The slot exists, status `gated`, label Hypothetical; gated delivery is parked.

---

## What was built (Procedural)

1. **`core_rln.py`** — copy-forward of `experiments/rln-identifiability/model.py` (the rounds 40–61 six-state core:
   B cells, short-lived and CD19-negative long-lived plasma cells, autoantibody, reversible activity, monotone
   damage) with exactly one addition: an effector hook `p['u'] -> (kill_b, kill_pl, block, clear)`. With the hook
   unset every term is *bit-identical* to the original, checked term-by-term at atol 0 against the file in
   `experiments/` (`test_core_is_a_faithful_copy_forward_with_no_effector`, 40 random states × 2 feedback
   settings) and trajectory-wise through the legacy depletion window. **The model was extended, not rebuilt.**
2. **Four effector classes**, defined by *where* they act, not by product name:
   `cd19_depletion` (B, Ps), `plasma_targeting` (B, Ps and the CD19-negative pool), `activation_block`
   (a multiplier on autoreactive B-cell activation), `antibody_clearance` (removal of the product, not the producer).
3. **Two delivery modes:** continuous, and **gated** — the effector is on only while a measured proxy of activity
   is above a threshold, with an actuation delay. This is the control structure of a conditionally activated
   therapy (an AND-gated or externally switched construct) and of a treat-to-target clinical rule. The layer models
   the gate's *control* properties — exposure, threshold placement, delay tolerance — not construct chemistry or
   photophysics. Strengths are rates in the model, never doses.
4. **`lumen control`** prints reachability per class and target; `intervention` is registered as a **gated** slot
   with label Hypothetical and headline `none` (rule 14 map still complete, 170 tests pass).

Targets are stated as a fraction of the **untreated arm's** activity in the hold window (days 364–728), because
that arm already carries background immunosuppression and falls to ~0.10 of the drug-free steady state by itself.
Any target above that floor is met by doing nothing — the trivial baseline is built into the question.

## What it says

**R1. Every class can hold every target here, so the interesting difference is the strength needed, not
reachability (Hypothetical, simulation).** To hold activity at 10% of the untreated arm's level across weeks
52–104: `plasma_targeting` 0.038/day, `cd19_depletion` 0.220/day — a **5.7× higher rate for the CD19-directed
class**, rising to 10× at the 50% target. That gap is the long-lived CD19-negative pool, which a CD19-directed
effector reaches only by cutting off influx (rounds 47, 49). No impossibility result at the activity level: the
earlier "structural zero" results were about *identifiability*, and this is a *controllability* question — they do
not transfer.

**R2. At a matched activity target, the route barely matters for damage (Hypothetical).** Holding the 10% target
gives damage at 104 weeks of 0.093 (CD19), 0.094 (plasma), 0.100 (activation block), 0.068 (antibody clearance),
against 0.459 untreated. **How deep and how early activity is held sets the damage; which compartment the effector
hits sets only the rate required to hold it.**

**R3. Timing dominates (Hypothetical).** Same class, same strength, later start — damage at 104 weeks as a share
of untreated: `plasma_targeting` 0.016 (day 0) → 0.117 (day 91) → 0.247 (day 182) → 0.491 (day 364);
`cd19_depletion` 0.137 → 0.203 → 0.299 → 0.521. A year's delay throws away roughly half the achievable benefit for
every class. This follows from monotone damage, which is a load-bearing commitment of the core, not a tuned
parameter.

**R4 (the decision). An activity-gated effector buys little, and no threshold placement fixes it
(Hypothetical).** Against a continuous arm at the same strength (damage 0.098, untreated 0.459):

| gate threshold | exposure vs continuous | damage at 104 w |
|---|---|---|
| 0.30 | 0.13 | 0.444 |
| 0.15 | 0.21 | 0.427 |
| 0.10 (≈ the untreated floor) | 0.48 | 0.329 |
| 0.05 | 0.63 | 0.269 |
| 0.02 | 0.80 | **0.202** |

The best point still spends 80% of the continuous exposure and pays **2.1× the damage**. The reason is structural:
damage accrues in proportion to activity at every instant and never reverses, and most of the 728 days are spent
in the low-activity tail, not in the early peak. A gate set anywhere near the clinically visible peak treats the
part of the trajectory that contributes least. **So a conditionally activated effector should not be justified by
exposure saving in this structure; if it is worth building, the argument has to be about toxicity per unit
exposure or about reaching a compartment a continuous agent cannot — neither of which this core represents.**
Gated delivery is parked with that reason, not because it is uninteresting.

**R5. Actuation delay is hysteresis, not lost control (Hypothetical).** 0 → 60 days of delay: exposure
11.2 → 22.4, activity AUC 155.0 → 140.8. A delayed threshold controller acts on stale high readings, so the
effector stays on past the crossing. The cost of delay is exposure, not control.

## Deviations, declared

`tests/test_intervention.py` was committed before the code (951d447). One of its 17 checks encoded the **wrong**
expectation — that a delayed gate can only cost control — and the first run falsified it (R5). The test was
rewritten in the direction the mechanism actually has, *after* seeing the numbers, and says so in its docstring.
Nothing else in the test file changed after the first run. No other assertion was relaxed.

## Honest limits

- **One operating point, synthetic.** No patient data. The core's predictive slot is **FAILED** (it loses to a
  0–1 parameter rule out of sample, rounds 50, 53, 61, 78, 82, 83, 85), so nothing here is a forecast for a
  patient or a trial. These are statements about what the *structure* permits.
- Every claim above is **Hypothetical** under rule 3 and may not headline (`lumen status`: slot `intervention`,
  gated, headline none).
- R1–R2 depend on the core's parameterisation; R3–R4 depend only on monotone damage and on damage tracking
  activity, which are structural.
- `activation_block` at full strength drives activity to 0 (printed as −0.0): a bound of the model, not a result.
- Nothing about optogenetic hardware is modelled or claimed — only the gate's control behaviour. Round 42 already
  retracted a novelty claim about pulse scheduling; this round makes no novelty claim at all.

## Re-open condition for the slot

An open data type that measures the targeted compartment under a stated intervention (e.g. paired pre/post
long-lived-plasma-cell or autoantibody kinetics, n ≥ 10 patients), pre-registered against carry-forward. Until
then the layer is structural only.

*Research and simulation only. Not clinical or drug-development guidance.*
