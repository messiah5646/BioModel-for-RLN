# AUDIT-r275 (rounds 271-274)

**New value:** checks the evidence for r271's headline claim ("all 3 CAR-T non-responders were damage-only") against the source wording, before r273 and r274 build on it.

## Finding 1 (material): r271 over-attributed the IM19 non-responders
- 41612420 (full text) attributes P6's non-response to "irreversible chronic renal damage rather than active inflammation". This is a per-patient attribution. Correct.
- 41644365 (abstract only) says repeat biopsies "showed no B-cell infiltration, but dominant chronic changes and podocytopathies" and that chronic changes, podocytopathy and ageing "were associated with suboptimal therapeutic outcome".
  - That is a group-level association across the cohort.
  - It does not say that each of the 2 non-responders was damage-only. We have no per-patient biopsy data for that cohort.
- **Corrected statement:** 1 non-responder is explicitly attributed to chronic damage. In a second cohort (n 6, 2 non-responders), the authors associate suboptimal outcome with chronic changes and podocytopathy.
- **Corrected label:** Emerging (weak). It supports the existence of damage-only non-response after deep reset, but rests on 1 explicit case plus 1 group-level association.
- **Not affected:**
  - BQ9's verdict (UNDERPOWERED, pool 0.78).
  - r273's joint fit, which uses response counts, not attributions.

## Finding 2 (minor): r274 arithmetic
- The new-onset PERR gain in BLISS-LN is 46.6 - 37.2 = **9.4** points, not 9.5. CRR is 9.5, as stated.
- The predicted damage-only gain becomes 9.4 x 0.71 = 6.7. That was already stated, so the conclusion is unchanged.

## Other checks
- 12b timing: PASS for both harvests.
  - BQ9: PREREG 21:54:43, harvest 22:57.
  - BQ10: PREREG 23:24:25, harvest 00:26:35.
- Disclosures present:
  - BQ9 q1 returned 60 of 61 hits.
  - BQ10: one PMID's metadata was not returned (42641035).
- r273 was labelled post hoc and Hypothetical, with its selection-bias direction stated (biases u downwards). PASS.
- r273 treats CD19-only CAR-T (IM19) as a full reset, and the caveat is stated. Without the IM19 cohort (4/6), deep-therapy non-response would be 5/36. That would move u lower, so the stated bound is conservative. PASS.

**Verdict:** PASS with one material wording correction (Finding 1). It is applied to RESULT-BQ9, the r271 round doc, BIG-QUESTIONS, DISCOVERY-REGISTRY and DECISION_LOG.
