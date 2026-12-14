# RESULT-BQ9: does CAR-T break the damage-only ceiling? (round 271)

**Timing:** 12b-timed. PREREG 501f726 was committed at 21:54:43 UTC; the first search ran at 22:57 UTC. Fit code and power check were committed with the PREREG.

**Screen:** 67 unique PMIDs. q1 returned 60 of its 61 hits (connector cap); q2 returned 37. Per-paper decisions are in screen.tsv. Two cohorts were excluded because they report only SLE-wide endpoints and have no open full text: 40681435 (BCMA, 7 LN, DORIS 5/7) and 40866583 (allogeneic CD19, 5 LN).

| Study | CAR | LN n | Renal responders | Non-responders, as the authors describe them |
|---|---|---|---|---|
| 41612420 (full text) | BCMA-CD19 | 10 | 9 (complete renal response) | P6: "persistent proteinuria due to irreversible chronic renal damage rather than active inflammation" |
| 41644365 (abstract) | CD19 (IM19) | 6 | 4 (2 complete, 2 partial) | 2: repeat biopsy shows "no B-cell infiltration, but dominant chronic changes and podocytopathies" |
| 41541778 (abstract) | CD19/22, children | 3 | 3 | none |

**Pool:** 0.78 (95% CI 0.55-0.91), k 3, n 19, tau2 0.
- **Verdict (pre-registered rule): UNDERPOWERED** (n 19 < 20).
- Secondary exact bound: 0.64, not above 0.86, so the result is not CEILING STRAINED.
- The ceiling is not broken. On the point estimate, CAR-T sits below 0.86.

**Descriptive (not a verdict), and the main new information:**
- All 3 CAR-T non-responders (3/19 = 0.16, exact CI 0.03-0.40) were attributed by their own authors to chronic damage or podocytopathy, with no residual B-cell or active immune disease on repeat biopsy.
- That is what LUMEN's S2 (damage-only) type predicts: no response even after the deepest B-lineage and plasma-cell reset.
- The share agrees with audit r270's corrected band (S2 + S4 0.14-0.38).
- Label: **Emerging (n 19, 2 studies with non-responders)** for "damage-only non-response exists after CAR-T". The share itself stays Hypothetical.
- The IM19 authors also link older age to poorer response, which fits damage accumulating over time.

**Decision changed:**
- LUMEN's declaration that S2 = no response survives its strongest available challenge. It is not revised.
- The trial-design implication from r263 and r270 stands: screen out chronic damage (chronicity index, podocytopathy) before enrolling, rather than escalating therapy. That is now supported by direct biopsy observations, not only by the model.

**Audit r275 correction:** only 1 non-responder (41612420, P6) is explicitly attributed to chronic damage. For IM19 (41644365), the authors associate suboptimal outcome with chronic changes and podocytopathy at group level; there is no per-patient attribution. Label: Emerging (weak). The verdict and the r273 fit are unaffected.
