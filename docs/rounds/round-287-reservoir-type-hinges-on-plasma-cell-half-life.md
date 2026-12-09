# Round 287: the reservoir type hinges on one unmeasured number, the plasma-cell half-life

**New value:** shows how fragile LUMEN's reservoir (S1) type is before anyone decides whether to keep it in the default model. Descriptive simulation, post hoc, no verdict.

| Long-lived plasma-cell half-life | S1 patients responding to anti-CD19 by week 52 |
|---|---|
| 365 days (LUMEN default) | 44% |
| 332 days | 52% |
| 304 days | 61% |
| 243 days | 78% |
| 208 days | 95% |
| 182 days or less | 98-100% |

64 parameter sets; both damage forms give identical results (experiments/s1r-replenished/threshold_m.json).

- **Reading (Hypothetical):**
  - Every 10% shortening of the half-life moves about 8 points of S1 patients from non-responder to responder. The core's own comment notes that this half-life can only be identified from the depletion nadir, which open data do not provide (P6, r118).
  - So S1's refractoriness may be largely a timing effect: with a 1-year half-life, antibody simply has not fallen by the 52-week read-out. The patients would be slow responders, not non-responders. This is untested, because the run only reports week-52 response.
- **Decision (recommendation, not a model change):** treat S1 as conditional ("exists only if plasma-cell half-life is about 8 months or more"). Report BQ2 results that depend on S1 only as conditional. The default typing stays unchanged until a decision line and data justify a change.
- **Follow-up candidate:** check S1 response at week 104. If most S1 sets respond by then, S1 is "slow", not "refractory", and LUMEN should say so.

**Next:** W1 weekly on 2026-12-14.
