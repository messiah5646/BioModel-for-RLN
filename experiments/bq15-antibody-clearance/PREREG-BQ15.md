# PREREG-BQ15: is LUMEN's top-ranked component, antibody clearance, borne out in patients? (round 312)

**New value:**
- After r308 and r311, LUMEN's only output is a ranking whose top regimens all contain antibody_clearance (BQ14: 120/120 cell-draws).
- This is the first patient-data test of that output. Not a repeat: no earlier item tested antibody clearance (plasmapheresis or immunoadsorption) against data. Grep "plasma exchange|plasmapheresis|immunoadsorption" in PREREGs: none.

**Model prediction (fixed now; model_rr.py, model_rr.json; 64 sets, s_inf 0.3):**

| type | antibody_clearance@80 week-52 responder share | SOC | RR |
|---|---|---|---|
| none | 1.00 | 0.72 | 1.39 |
| S1 | 1.00 | 0.34 | 2.91 |
| S5 | 1.00 | 0.73 | 1.36 |
| S4 | 0.00 | 0.00 | n/a |

LUMEN predicts that essentially every non-S4 patient responds (UPCR halves) to antibody clearance.

**Power pre-check (rule 9(iv) as amended in r306):**
- (a) A comparative RR test vs RR 1.39 needs n > ~140 for 50% power.
- The known LN plasmapheresis RCTs total about 100 (declared prior knowledge: the NEJM 1992 Lewis trial n 86, null). So the comparative test is **not run**; power is < 0.5.
- (b) The primary test is instead one-arm: the treated-arm responder share.
- If the true share is <= 0.7, n >= 30 gives power > 0.9 to put the upper 95% bound below 0.9.

**Data:**
- Treated arms (plasmapheresis, plasma exchange or immunoadsorption, with or without SOC) in LN.
- RCT arms or prospective cohorts, n >= 5 per study.
- Renal response (complete + partial, or remission, or >= 50% proteinuria fall) at 3-12 months, from PubMed abstracts.

**Search (fixed, max 60):** `"lupus nephritis" AND (plasmapheresis OR "plasma exchange" OR immunoadsorption)`

**Analysis:** DL logit pool of the treated-arm response (pool_bq6.dl_pool). fit_bq15.py is committed now.

**Verdict:**
- UNDERPOWERED: fewer than 2 studies or n < 30.
- **CONTRADICTED:** pooled upper 95% bound < 0.90. The patient data reject the model's near-universal response. BQ2's top regimen is flagged "component contradicted by patient data", and the BQ2 recommendation is withdrawn (rule 8 entry).
- **CONSISTENT:** pooled lower bound >= 0.80. This is the first patient support for the ranking (Emerging).
- UNRESOLVED: otherwise.

**Declared:**
- From training I know plasmapheresis showed no benefit over SOC in the 1992 RCT, and that immunoadsorption series report variable responses. Numbers come only from the fixed search.

**Timing:** harvest no earlier than 1 h + 2 min after this commit.
