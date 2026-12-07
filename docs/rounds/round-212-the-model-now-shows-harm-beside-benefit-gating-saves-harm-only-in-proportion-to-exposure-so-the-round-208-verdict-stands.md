# Round 212: the model now shows harm beside benefit - with harm declared linear in exposure, harm saved equals exposure saved (by construction); the gating verdict is conditional on the damage form

> **Correction (round 216, reviewer R-20261207-1).** With harm declared linear in exposure, harm saved equals exposure saved *by construction*; this round could not have found otherwise. The parking of gated delivery also rests on the core's untested assumption that kidney damage accrues linearly in activity with no threshold. Status: PARKED - conditional on damage form (untested); re-open condition = the RT-20261207-1 (G6) damage-form test.


Scheduled run 2026-12-07 08:23 UTC. Item: C10 (rule 9b capability item from round 208): a toxicity / exposure-harm
axis.

Equips: round 208 R4. Gated or dose-sparing delivery could not be judged while the core represented benefit but not
harm. Done when: an exposure-harm term with sources sits behind a flag, its parameters are declared as assumptions,
and `lumen control` reports exposure and harm side by side. No empirical claim beyond Hypothetical.

## What was built (tests first: 710c6b8; code bc6c149; result 5d21eb7)
- `lumen/layers/harm.py`: a harm READOUT computed from the effector trace of a run. It never feeds back into the
  six-state core, so the core and every round-208 number stay bit-identical (tested).
- Two declared forms, **not fitted**:
  - **cumulative**: harm = k x normalised exposure. This is irreversible, like a cumulative steroid dose; its shape
    follows Tarr 2017, where higher cumulative glucocorticoid dose went with higher SLICC damage in SLE (n 357)
    [doi 10.1007/s10067-016-3492-6].
  - **reversible**: a suppression load that builds with exposure and recovers with time constant tau_rec (180 days by
    default). Its shape follows Barmettler 2018, where severe infections rose after rituximab (17.2% to 21.7%, n 4479),
    with hypogammaglobulinaemia [doi 10.1001/jamanetworkopen.2018.4169].
- The sources justify only the shape, never the size. The coefficient k is the same for every effector class,
  because no open data rank the classes.
- `lumen control --harm cumulative|reversible` puts exposure, harm and damage side by side. No combined benefit-harm
  score is computed.
- 10 new tests; 180 pass.

## What it shows (Hypothetical; simulation on the six-state core, one operating point, harm assumed)
- **With harm declared linear in exposure, harm saved equals exposure saved (by construction).** At the best round-208 gate threshold (CD19-directed, 0.2/day),
  gating spends 0.80 of continuous exposure.
  - Cumulative form: it pays 0.80 of the harm.
  - Reversible form: it pays 0.83 of the harm (0.81 to 0.85 across tau_rec 30 to 365 days). The peak load falls more,
    to 0.78.
  - Either way, damage at 104 weeks doubles (0.202 vs 0.098).
  - The plasma-cell-directed class shows the same pattern: 0.54 of exposure and 0.54 to 0.55 of harm, for damage
    0.166 vs 0.017.
- So within this model, gating is worth it only if the harm it saves (17-20% of continuous at the best gate) is
  valued above the extra kidney damage it causes (2.1x). The model has no common scale for the two, so it cannot weigh
  them. *(Corrected in audit 215: the earlier wording "several times more costly" was not computed.)* **Round 208's parking of gated delivery stands**, and the
  reason is now explicit and visible in the output.
- At a matched 10% activity target, under the equal-k assumption, normalised harm is lowest for the
  plasma-cell-directed class: 56, against 320 for CD19-directed, 424 for antibody clearance and 655 for activation
  block. This only restates the round-208 strength ratio (5.7x), because k is equal across classes. It is not a safety
  ranking.

## Result
- Procedural: built and tested. **Decision changed: none.** Gated delivery stays parked (round 208), now with the
  harm trade shown. No slot status or label changed; the `intervention` slot stays gated with headline none.
- V4-CODE-MD5 v4.13 row added in this round (audit 210 lesson).

Sources: lumen/layers/harm.py, tests/test_harm.py, experiments/control/run_c10.py, c10_result.json; PubMed records
30646343 and 27889859 (DOIs above).

Next queue item: none gated. W1 is due again 2026-12-14; W2 is blocked while GEO and CELLxGENE are unreachable. The
next run applies rule 9 / 9b.
