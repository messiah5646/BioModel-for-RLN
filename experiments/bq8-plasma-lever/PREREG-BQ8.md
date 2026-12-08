# PREREG-BQ8: is LUMEN's plasma-cell lever too strong? Plasma-cell-targeted vs anti-CD20 rescue in refractory LN (round 266)

**New value:** BQ2's best regimens (plasma_targeting+antibody_clearance, linear form) rest on the plasma-cell lever. In LUMEN,
plasma_targeting@80 gives a 52-week responder rate of 1.00 in active types S1/S5, against 0.66 for cd19_depletion@80. Nothing
has checked this lever against patients. Rescue cohorts with plasma-cell-targeted drugs (bortezomib, daratumumab or other
anti-CD38, other proteasome inhibitors) give an external check. Not a repeat: r264 checked only the CD20 class, post hoc.

## Prediction (fixed now; from committed bq2_result.json)
Gap in responder rate (plasma-cell-targeted minus anti-CD20) = 0.336 x (1 - S2 share). At the BQ6 S2 share of 0.36 that is
**+0.22**; at S2 = 0 it is +0.34. A competing reading (the lever is miscalibrated; the S1 reservoir is not plasma-cell driven
in patients) predicts a gap near 0.

## Data (open only; harvest >= 1 h after this push, rule 12b)
- Comparator, fixed now: anti-CD20 rescue ORR at 12 months = 0.70 (95% CI 0.51-0.86) from the 2026 systematic review
  PMID 42806593 (n 445). This value was seen in r261/r264, before this PREREG.
- Plasma-cell-targeted arm: PubMed via the connector, queries fixed now:
  1. "lupus nephritis" AND (bortezomib OR daratumumab OR "anti-CD38" OR ixazomib OR carfilzomib OR felzartamab)
  2. "systemic lupus erythematosus" AND (bortezomib OR daratumumab) AND (renal OR nephritis)
- Inclusion: >= 3 LN patients refractory or relapsing on standard therapy, given a plasma-cell-targeted agent as rescue (alone or
  added on), with renal response (complete + partial, or >= 50% proteinuria fall) reported at 3-12 months.
- Earlier look disclosed: r261 saw the TITLES of two bortezomib papers (31865857, 28059023), not their response numbers.

## Analysis
Pool the plasma-cell-targeted response with the same DerSimonian-Laird logit pool as BQ6 (pool_bq6.dl_pool). Difference vs 0.70 with
a 95% CI from the two independent CIs (normal approximation on the probability scale). Sensitivity: exclude cohorts < 5;
exclude CAR-T/BCMA (not plasma-cell drugs in this sense: excluded a priori).

## Decision rule
- < 3 cohorts or < 20 patients -> UNDERPOWERED.
- Difference 95% CI excludes 0 AND contains +0.22 -> LEVER SUPPORTED (Emerging, n): BQ2's plasma-cell regimens keep their rank.
- Upper 95% bound < +0.11 (less than half the predicted gap) -> LEVER TOO STRONG: BQ2's plasma-cell regimens are flagged
  miscalibrated, and the next model step is to recalibrate plasma_targeting efficacy or the S1 share.
- Otherwise UNRESOLVED.
Not clinical guidance.
