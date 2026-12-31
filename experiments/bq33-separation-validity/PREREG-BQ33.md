# PREREG-BQ33 — does "separated from the corpus mean" predict later development outcome, where pairwise rank does not?

Written 2026-12-31, after BQ31/BQ32, **before** ascertaining development outcomes for the separated
molecules. Pre-registered under rule 12b; **not 12b-timed** (no 1-hour gap, interactive request).

## Why (new value, rule 9c)

BQ31 found two things that look contradictory: the corpus cannot order molecules against each other
(2 of 846 pairs rank-distinguishable), yet 3-6 molecules per endpoint family *do* separate from the
pooled corpus mean at |z| > 1.96. BQ33 asks whether that weaker signal — **separation from the mean,
with a sign** — carries real information about what happened next. If it does, LUMEN has a defensible
ranking primitive (a sign test per molecule) even though it has no league table. No round has tested
this; W1 was built to score *frozen forecasts* against *trial results*, not to score the corpus's own
separation structure against *development outcomes*.

## Trigger observation (declared, and it is why this is not blind)

While checking late-stage status for T's ranking I learned that **obinutuzumab**, the top
positively-separated molecule in both SLE tables and the top CD20 agent in the LN table, won the
phase 3 ALLEGORY trial (n 303, SRI-4 treatment effect +23.2 points, NEJM 2026) and was **FDA-approved
for SLE on 4 December 2026**, after the corpus snapshot. I also already knew voclosporin and
belimumab are approved and that secukinumab failed in LN (SELUNE). So I know the outcome for 4 of the
separated molecules before pre-registering. **I do not know the current status of: acazicolcept,
lulizumab, efavaleukin, vobarilizumab, PF-04236921, ALXN2050, deucravacitinib.** Those 7 are the
blind part of this test, and the primary analysis below is restricted to the full set with the known
4 flagged, plus a pre-registered blind-only sensitivity analysis on the 7.

## Outcome coding, fixed before ascertainment

For each molecule that separated from its corpus mean in any endpoint family, code the **development
outcome as of 2026-12-31** from public sources (company releases, FDA, ClinicalTrials.gov status,
peer-reviewed reports) into exactly one of:

- **ADVANCED** = approved for SLE or LN, or a positive phase 3 read-out in SLE/LN.
- **STOPPED** = development in SLE/LN discontinued, or a failed phase 3, or no active SLE/LN trial and
  no sponsor commitment for >= 3 years.
- **PENDING** = still in active SLE/LN development with no pivotal read-out yet.

Coding is on the molecule's **SLE/LN programme only** (a molecule thriving in psoriasis is STOPPED
here if its lupus programme stopped). Ambiguous cases are recorded as PENDING and listed, never
pushed to the convenient side. Every coding decision gets a cited source in `outcomes.tsv`.

## Primary pre-registered test

Among separated molecules with a non-PENDING outcome, is the **sign of separation** concordant with
the outcome (positive separation -> ADVANCED, negative separation -> STOPPED)?

- Statistic: concordant / total, with an exact binomial test against 0.5.
- **Prediction: concordance >= 0.75.**
- Negative controls, pre-registered: the same concordance computed for the *non-separated* molecules
  using the sign of their raw pooled log OR. **Prediction: non-separated concordance is lower, and
  does not differ from 0.5 at p < 0.05.** If the non-separated set is just as concordant, separation
  adds nothing and the result is NULL regardless of the first number.

## Sensitivity analyses, fixed now

1. **Blind-only:** repeat the primary test on the 7 molecules whose outcome I did not know
   (acazicolcept, lulizumab, efavaleukin, vobarilizumab, PF-04236921, ALXN2050, deucravacitinib).
2. Exclude obinutuzumab (the trigger observation) and re-run.

## Conclusion rule, fixed now

- **SUPPORTED (Emerging)** — primary concordance >= 0.75 with binomial p < 0.05, the negative control
  is lower, **and** the blind-only sensitivity keeps concordance >= 0.6.
- **INCONCLUSIVE** — concordance >= 0.75 but the blind-only set or the negative control does not
  behave as predicted, or too few non-PENDING outcomes for p < 0.05.
- **REFUTED** — concordance < 0.6, or the non-separated negative control matches or beats it.

## Known confound, declared and not removable

Development outcome is **not** independent of the corpus: a sponsor reads its own phase 2 and decides
whether to continue, so a molecule with a poor phase 2 effect is stopped *because of* that effect.
This test therefore cannot show that separation predicts *biology*; at most it shows that separation
recovers the same judgement the field made with far more information. That is still useful for
ranking (it is a calibration check on the statistic), but it must not be reported as prediction of
clinical truth. **This is the main reason an ADVANCED verdict for a drug with a positive phase 3
(obinutuzumab, voclosporin, belimumab) is more informative than a STOPPED verdict.**

## Power

At most ~15 separated molecules, likely ~10-12 non-PENDING. Concordance 0.75 at n 12 gives binomial
p ~0.07 — i.e. **this test is underpowered to reach p < 0.05 even if the prediction is exactly right**,
so INCONCLUSIVE is the likeliest honest verdict. Declared before ascertainment.

## Deviations

1. **Trial NCT07138898 excluded from the active-trial sweep.** It matched six corpus molecules
   (abatacept, ustekinumab, guselkumab, secukinumab, rituximab, belimumab) but is a perioperative
   immunosuppressant-management study in rheumatic disease at NYU Langone, not an SLE/LN efficacy
   trial of those agents. Counting it would have coded four stopped lupus programmes as PENDING.
   Decided on inspection of the record, before computing any concordance.
2. **Added statistic, not in the original plan:** "positive separation as a screen for ADVANCED"
   (precision vs corpus base rate, Fisher one-sided). Added because the pre-registered negative
   control turned out to be dominated by a base-rate artefact - the corpus mean is positive, so
   nearly every non-separated molecule carries a positive sign while nearly every programme stops,
   which makes the negative control's 7/30 structurally low rather than informative. The screen
   statistic is reported alongside, not instead of, the pre-registered numbers. Post hoc.
3. `deucravacitinib` coded PENDING (met primary in 1 of 2 phase 3 trials). This is the unfavourable
   call: coding it ADVANCED would have made the primary concordance 10/11.

*Research and simulation only. Not clinical guidance.*
