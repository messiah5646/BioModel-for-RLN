# r273 synthesis (post hoc, Hypothetical): three rescue classes give a post hoc estimate of the non-responsive share, about 0.15

**New value:**
- Audit r270 widened r268's band to 0.14-0.38. That came from intersecting confidence intervals from two classes, before the CAR-T data (r271) existed.
- Here one joint likelihood over u (= S2 + S4, the non-responsive share) and f (the S1 fraction among active types) uses all three classes. No new outcome data are used.

| Inputs | u median (95%) | P(u < 0.23) | P(u > 0.36) | f median (95%) |
|---|---|---|---|---|
| anti-CD20 + plasma-cell + CAR-T | **0.15 (0.07-0.26)** | 0.93 | <0.001 | 0.26 (0.01-0.75) |
| without CAR-T (r268 inputs) | 0.14 (0.04-0.28) | 0.91 | 0.002 | 0.27 |
| without plasma-cell | 0.16 (0.05-0.31) | 0.84 | 0.006 | 0.25 |

**Why u barely depends on the mix f:** LUMEN gives plasma-cell targeting and a full CAR-T reset a 100% response in active types, so their non-response (7/42) estimates u directly. The mix f only enters through anti-CD20.

**A model-light bound:** if deep therapies actually work in fewer than 100% of active patients, the true u is lower still. So "u is at most about 0.26" needs only two assumptions: S2 and S4 patients do not respond, and the cohorts are representative.

**Caveats:**
- Early CAR-T and plasma-cell cohorts are selected (small, single-centre), which biases u downwards.
- Response definitions vary between studies.
- Grouping CD19-only CAR-T (IM19) as a full reset is generous.
- BQ6's 0.36 is the inactive share among standard-therapy non-responders, a different population.

**Decision changed (Hypothetical):**
- r270's "u = 0.14-0.38" is narrowed to **u = 0.07-0.26** now that CAR-T counts are in. u = 0.36 (the r263 scenario of 42-45 per arm) is disfavoured.
- Trial sizing goes back to the S2 = 0.14 rows of the r263 grid: 19-20 per arm with no S4, rising to 27-45 if a quarter of the remainder is S4.
- r270's main point still holds: the r268 calculation hid its assumptions. This run makes them explicit.


**R-20261209-1 (r306):** wording changed from 'pins' and 'robust' to 'post hoc estimate, conditional on the model's uncalibrated per-type response probabilities'.
