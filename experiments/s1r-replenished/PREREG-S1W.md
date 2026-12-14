# PREREG-S1W: is LUMEN's reservoir type refractory, or just slow? Week-104 response under anti-CD19 (round 288)

**New value:**
- r287 showed that S1 non-response at week 52 swings from 56% to 5% as the plasma-cell half-life shortens from 1 year to 7 months. That suggests S1 might be a timing effect.
- This run checks whether S1 sets that fail at week 52 respond by week 104 at the default half-life. That decides how LUMEN labels S1, and what read-out time it recommends for trials of CD19-directed agents.

**Design (run_s1w.py, committed with this PREREG and run no earlier than 1 h + 2 min later):**
- The same 64 G5 sets, S1 typing at the default d_Pl, both damage forms (threshold1x calibrated as in run_bq2).
- Regimen cd19_depletion@80, continuous over 104 weeks as in BQ2.
- UPCR ratio at week 52 and week 104. Responder means ratio <= 0.5.
- Among the sets that do not respond at week 52 (expected 36 of 64), count those that respond at week 104.

**Decision rule:**
- **SLOW:** at least 80% of week-52 non-responders respond by week 104, in both forms. LUMEN relabels S1 as "slow responder (plasma-cell half-life)", and BQ2 adds a recommendation: CD19-agent trials in refractory LN should read out at 104 weeks, or the 52-week read-out under-counts S1 responders.
- **REFRACTORY:** 20% or fewer respond by week 104. The S1 label stays.
- **MIXED:** anything else. Report the fraction.

**Declared:** simulation only (Hypothetical). The count is in parameter sets, not patients. No literature data.
