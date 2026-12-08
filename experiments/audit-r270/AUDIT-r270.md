# AUDIT-r270 (rounds 266-269)

**New value:** checks whether r268's headline ("about 1 in 5 damage-only", trial sizing of about 20 per arm) survives its own assumptions before BQ9 tests it.

## Finding 1 (material): r268's S2 band depends on an unstated assumption about the mix of active types
- r268 used an anti-CD20 model rate of 0.664. That is the mean of the cd19_depletion@80 rates for S1 (0.4375) and S5 (0.8906), so it assumes a 1:1 mix of S1 and S5 among active refractory patients. It also assumes no S4.
- With S4 > 0, the bounds apply to the whole non-responsive share u = S2 + S4, not to S2 alone.
- The upper bound on u from anti-CD20 rescue (lower CI bound 0.51) moves with f, the S1 fraction among active types:

| S1 fraction f | anti-CD20 model rate | u upper bound | joint band with plasma-cell rescue (u >= 0.07) |
|---|---|---|---|
| 0 | 0.89 | 0.43 | 0.07-0.38 |
| 0.25 | 0.78 | 0.34 | 0.07-0.34 |
| 0.5 (used in r268) | 0.66 | 0.23 | 0.07-0.23 |
| 0.75 | 0.55 | 0.07 | about 0.07 |
| 1 | 0.44 | none | no fit |

- **Corrected statement:** across mixes that fit, u = S2 + S4 lies in 0.07-0.38. With BQ6's lower bound on the inactive share (0.14), u lies in **0.14-0.38**. The 0.14-0.23 band holds only at a 1:1 mix with no S4.
- **New side result (Hypothetical):** LUMEN fits observed anti-CD20 rescue only if S1 makes up less than about 3/4 of active refractory patients. Under the model, a reservoir-dominated refractory population is inconsistent with 70% anti-CD20 rescue.

## Consequences
- The r268 trial-sizing change is withdrawn. At S2 = 0.14 with no S4, the grid gives 19-20 per arm (all-comers) and 13-14 (activity-enriched). That is now the optimistic end, not the central figure. At u around 0.36 (BQ6's point estimate), r263's 42-45 per arm still applies. Grid values were checked against s2_s4_grid.json.
- BQ8's verdict (UNRESOLVED) is unaffected, because it used the PREREG comparison.
- BQ9 still stands. Its ceiling of 0.86 comes from BQ6's lower bound of 0.14, which does not depend on the mix. Its 0.77 floor (the split between CONSISTENT and BELOW CEILING) came from the 1:1 band. So a BELOW CEILING result means only that the response is below the most optimistic ceiling, not that LUMEN is falsified. The PREREG rule is not changed.

## Other checks
- r269 12b timing: PREREG 501f726 was committed at 21:54:43 UTC, so the earliest harvest is 22:56:43 UTC, and the round doc states this. PASS.
- The r268 grid numbers match s2_s4_grid.json (linear 19/13, threshold1x 20/14). PASS.
- BQ8 cohort counts were not re-extracted in this audit (the sources were open full texts and abstracts). The bortezomib 11/12 sensitivity case was already reported.

**Verdict:** PASS with one material correction (Finding 1), applied to RESULT-BQ8, the r268 round doc, BIG-QUESTIONS, DECISION_LOG and DISCOVERY-REGISTRY.
