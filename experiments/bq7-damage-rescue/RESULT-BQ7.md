# RESULT-BQ7: does kidney damage explain rescue failure in refractory LN? (round 261)

**Timing:** 12b-timed (connector data). PREREG 61b1012 committed 16:54:09 UTC. Fit code 8140eb1 was committed before the harvest and checked on synthetic data (true slope -0.4 recovered: A -0.28 [-0.52, -0.05], B -0.62 [-0.94, -0.36]). First search at 17:56:44 UTC.

**Screen:**
- 81 PMIDs (q1 74, q2 7), keyword-assisted on abstracts.
- 31 have PMC records; 15 primary cohorts or case series were opened as full text (2 returned no text) and searched for "chronicity".
- Within full texts, the only hits were confidence intervals; no cohort reported baseline chronicity.

| Part | Needed | Found | Status |
|---|---|---|---|
| A (cohorts with mean baseline CI and complete response) | >= 8 | 0 | UNDERPOWERED |
| B (patients with per-patient CI and response) | >= 30 | 0 | UNDERPOWERED |

**Verdict (pre-registered rule): UNDERPOWERED**, with 0 usable cohorts and 0 usable patients.

**Finding (Count, descriptive):** the open refractory-LN rescue literature does not record baseline chronicity.
- 0 of 15 open full texts (rituximab, belimumab, telitacicept, iguratimod, IL-2, CAR-T, multitarget) report the chronicity index of the biopsy before rescue.
- A 2026 systematic review of rituximab rescue (42806593, 445 patients) has no histology field in its extraction table; its subgroups are LN type, method and regimen.
- Only two old abstracts mention the direction, without numbers:
  - 3391988 (1988): a low chronicity index was associated with the good-responder subset, P = .048.
  - 21794337: MMF non-responders after cyclophosphamide failure had a higher chronicity index.

**What it means:** whether damage drives rescue failure is an open, unmeasured question, not a settled one. Any rescue trial or registry that records baseline CI could answer it. This is a concrete data-request item, and the same field would serve LUMEN's refractory-type mixture. BQ2 and BQ4 are unchanged.
