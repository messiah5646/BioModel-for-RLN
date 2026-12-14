# RESULT-CAC2 (round 301): UNDERPOWERED (k 4, n 287, short of 300). The signal points the same way again

**Harvest:** started 13:26 UTC, 1 h 2 min after the PREREG commit 40fa7b7. The four fixed searches (38/16/2/11 hits, about 60 unique) were all screened (screen_cac2.tsv).
- **The limiting fact:** big recent LN RCTs (AURORA 1, AURA-LV, BLISS-LN, TULIP-LN, SELUNE, NOBILITY) report only CRR, or only week 104, in their abstracts. Placebo-arm ORR or PRR at week 52 sits in full texts or supplements that the connector does not provide.
- **New arm:** one, the BLISS-LN East Asian prespecified subgroup. Placebo PERR at week 52 was 25/68 (0.37). It is flagged as PERR (UPCR <= 0.7 g/g, an absolute threshold, stricter than a 50% fall). doi:10.1053/j.ajkd.2022.06.013.

**Pooled (DL, 4 arms):** 0.47 (95% CI 0.40-0.55), tau2 0.04. Model 'none' type: 0.72; type mix: 0.61.
- Sensitivity without the PERR arm: the CAC result, 0.51 (0.44-0.57).
- New arms only: k 1.

**Verdict: UNDERPOWERED**, because n 287 is below 300.

**Descriptive:**
- Every pooled estimate, and every single arm (0.37-0.55), is below the model's 0.72.
- Two harvests with the same direction is Emerging (n 287). The rule threshold was not met, so no recalibration is applied.

**Decision:**
- None by rule. Absolute drug-effect sizes and trial sizes stay provisional.
- Further abstract searches are unlikely to add arms. A third search would also be a forking-paths risk.
- **Parked** with a re-open condition: a full-text source for AURORA 1 or BLISS-LN placebo ORR at week 52, or T decides that the 287-patient descriptive evidence is enough to recalibrate (see docs/TODO-for-Thomas.md).

Sources: PubMed; DOIs in arms_cac2.tsv / RESULT-CAC.md.
