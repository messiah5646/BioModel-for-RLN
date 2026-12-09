# RESULT-S1W (round 291): LUMEN's reservoir type is slow, not refractory

**Timing:** PREREG and script ef90394 were committed at 07:24:00 UTC; the run was at 08:26:18 UTC. Control: the week-52 ratio matches run_bq2's simulate exactly (maximum difference 0.0).

| Form | Sets | Respond by week 52 | Do not respond by week 52 | Of those, respond by week 104 |
|---|---|---|---|---|
| linear | 64 | 28 | 36 | **36 (100%)** |
| threshold1x | 64 | 28 | 36 | **36 (100%)** |

**Verdict (pre-registered rule): SLOW.**
- Every S1 parameter set that failed anti-CD19 at week 52 responded by week 104, at the default plasma-cell half-life (1 year).

**Decision (per PREREG, Hypothetical, simulation):**
- LUMEN relabels S1 from "reservoir refractory" to **"slow responder (plasma-cell half-life)"**.
- BQ2 adds a recommendation: in refractory-LN trials of CD19-directed agents, a 52-week read-out under-counts responders in the model. Read out at 104 weeks, or report both.
- Together with r286 and r287: LUMEN's S1 type is not a mechanism of true refractoriness under any plasma-cell lifespan tested. True non-response in the model comes from S2 (damage), S4 (kidney-locked) and part of S5.
- Caveat: real-world week-52 "non-responders" may be switched to another therapy before week 104, so slow responders can be misclassified as refractory in practice. This is a design point for trials, not clinical advice.
