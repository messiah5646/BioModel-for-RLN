# RESULT-BQ12: relapse after CD19-class vs BCMA-class CAR-T in SLE (round 283)

**Timing:** 12b-timed. PREREG eb30b77 was committed at 03:54:16 UTC; the first search ran at 04:56:39 UTC. 4 of the 5 included sources had been read before the PREREG, and that was declared in it.

**Screen:** 83 unique PMIDs. q1 returned 60 of its 120 hits (connector cap, no paging; disclosed); q2 returned 46. Per-paper decisions are in screen.tsv.

| Class | Cohorts | Patients | Relapses | Pooled (DL, continuity-corrected) |
|---|---|---|---|---|
| CD19 / CD19-22 | 4 (40906188, 41935952, 40866583, 41541778) | 35 | 3 | 0.14 (0.06-0.29) |
| BCMA-containing | 1 (41612420) | 11 | 0 | 0.04 (0.00-0.42) |

**Verdict (pre-registered rule): UNDERPOWERED.** Only 1 BCMA-class cohort and 11 patients. The difference is +0.09 (-0.15 to +0.34). The unseen-only sensitivity analysis has 1 cohort.

**Descriptive:** 3 relapses in 35 CD19-class patients (raw 0.09) over 6 months to 2.5 years. CD19-only CAR-T remissions are mostly durable.

**External mechanistic evidence found in the screen (not part of the verdict):**
- 43072371 (Cell, Nov 2026, mouse models plus patient clone tracing) reports four things:
  - autoantibody-producing plasma cells in lupus are short-lived and continuously replenished from B-cell precursors;
  - both CD19 and BCMA CAR-T eliminate anti-DNA antibodies;
  - recurrent autoantibodies after CD19 CAR-T come only from newly generated B cells;
  - after BCMA CAR-T, recurrent autoantibodies can also come from treatment-resistant clones.
- This argues against LUMEN's assumption that relapse or refractoriness after CD19-only depletion is driven by CD19-negative long-lived plasma cells (S1 reservoir, plasma_targeting lever).
- It fits three earlier findings:
  - BQ8: the plasma-cell advantage was about half the predicted size (+0.12 vs +0.22);
  - P6 (r118): the reservoir could not be identified from titre curves;
  - here: CD19-only remissions are mostly durable.

**Decision changed:**
- None formal (UNDERPOWERED).
- Registry flag: LUMEN's S1 long-lived plasma-cell reservoir is challenged by external mechanistic evidence (Emerging, 1 study). It is not a refutation; clinical durability data are too thin.
- Next model step, if it is taken: make the S1 reservoir a replenished pool (B-cell-fed), not a long-lived one. That would shrink the plasma_targeting advantage towards the BQ8 point estimate.
- Re-open BQ12 when 3 or more BCMA-class cohorts report relapse counts.
\n**Audit r285:** 43072371's molecular tagging was done in mouse models. The abstract does not name the species for the recurrence-origin finding; perivascular plasma-cell enrichment was seen in patients. The label is unchanged.\n