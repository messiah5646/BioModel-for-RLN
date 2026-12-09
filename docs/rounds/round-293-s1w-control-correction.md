# Round 293: S1W had no untreated control, and LUMEN predicts the drug's benefit does not grow by year 2

**New value:**
- This fixes LUMEN's quantitative prediction for BQ13 before any data are seen.
- Building it exposed a missing control in r291.

**Finding (model, Hypothetical; 64 sets x 2 forms):**
- In the model, untreated S1 patients also resolve: 34% respond by week 52 and 92% by week 104.
- So r291's "slow responders to CD19 depletion" is mostly spontaneous flare resolution. The drug-minus-control gap is 9 points at week 52 and 8 points at week 104.
- For every type except S4 (kidney-locked), the gap shrinks by week 104.

**Decision changed:** r291's recommendation of a 104-week read-out for CD19-agent RLN trials is **withdrawn** on the model side. The S1 label "slow responder" stays descriptive only.

**Prediction for BQ13 (fixed in the PREREG addendum before harvest):** DD <= 0 for any mix not dominated by S4.

**Caveat:** the model has no standard-of-care arm. Untreated control is not the same as a trial's SOC control.

**Next:** BQ13 harvest from 09:57 UTC.
