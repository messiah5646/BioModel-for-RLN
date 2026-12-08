# RESULT-BQ8: plasma-cell-targeted vs anti-CD20 rescue in refractory LN (round 268)

**Timing:** 12b-timed (connector data). PREREG c3acc7e committed 20:24:21 UTC. Fit code f94a1a3 was committed before the harvest. First search at 21:26:30 UTC.

**Screen:** 49 unique PMIDs (q1 40, q2 28). Most are reviews, mouse studies, myeloma or transplant cases, or fewer than 3 LN patients. One more was opened as full text (34659263, Swedish bortezomib, 12 SLE): it gives no per-patient renal response counts and was excluded.

| Study | Agent | n | Responders | Definition |
|---|---|---|---|---|
| 31865857 | bortezomib + dexamethasone | 12 | 11 | complete 8.3% + partial 83.4% |
| 37563241 | daratumumab monotherapy | 6 | 5 | 1 no improvement; 5 improved (proteinuria 5.6 -> 0.8 g/d) |
| 28059023 | bortezomib + glucocorticoids | 5 | 4 | partial remission after 2-4 cycles |

**Pooled plasma-cell-targeted response:** 0.82 (95% CI 0.62-0.93), k 3, n 23, tau2 0. Compared with anti-CD20 0.70 (0.51-0.86), the difference is **+0.12 (-0.11 to +0.35)**.
**Verdict (pre-registered rule): UNRESOLVED.** The interval contains both 0 and the predicted +0.22, as the r267 power check expected.
- Sensitivity with 12/12 for 31865857: +0.13 (-0.12 to +0.37), still UNRESOLVED.
- Excluding cohorts under 6 patients: k 2, UNDERPOWERED.

**Descriptive, post hoc (not in the PREREG): the two rescue classes together locate the damage-only (S2) share.**
- The model predicts responder rate = (1 - S2) x 0.664 for anti-CD20 and (1 - S2) x 1.00 for plasma-cell targeting.
- Matching each observed 95% CI: anti-CD20 needs S2 <= 0.23; plasma-cell targeting needs S2 between 0.07 and 0.38.
- Joint range: **S2 0.07-0.23**. Intersected with BQ6's repeat-biopsy CI (0.14-0.67), this gives **0.14-0.23**.
- So three independent open sources are consistent with a damage-only share of about 1 in 5 among rescue-eligible refractory patients. That is lower than BQ6's point estimate (0.36).
- Caveats: this assumes the model's per-type response rates and declared S2 = no response. Rescue cohorts include relapsing patients, and the analysis is post hoc. Label: Hypothetical.

**Decision changed:**
- BQ2's plasma-cell regimens keep their rank, but unvalidated: the point gap is +0.12, about half the predicted gap; it is not significant.
- For trial sizing, the working S2 share moves from 0.36 to the 0.14-0.23 band. In the r263 grid, S2 = 0.14 gives all-comers 19-20/arm and activity enrichment 13-14/arm, with no S4.

**Audit r270 correction:** the S2 band assumed a 1:1 mix of S1 and S5 and no S4. Across mixes that fit, the non-responsive share S2 + S4 is 0.14-0.38 (with BQ6), not 0.14-0.23. The trial-sizing change (about 20 per arm as the central figure) is withdrawn; it is now the optimistic end. See experiments/audit-r270/AUDIT-r270.md.
