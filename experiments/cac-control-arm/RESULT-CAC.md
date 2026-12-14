# RESULT-CAC (round 298): UNDERPOWERED (k 3, n 219). The descriptive signal is that the model's SOC arm over-resolves

**Harvest:** started 11:56 UTC, 1 h 2 min after the PREREG commit 13cf559. The fixed query returned 8 PubMed records, all screened. One record (42641035) could not be retrieved through the connector.

**Control (placebo + SOC) arms at week 48-52:**

| trial | responders | rate | endpoint | source |
|---|---|---|---|---|
| LUNAR | 33/72 | 0.46 | ORR | doi:10.1002/art.34359 |
| Voclosporin phase 3, UPCR >= 3 subgroup | 37/72 | 0.51 | PRR (>= 50% UPCR fall) | doi:10.2215/CJN.0000000000000297 |
| BELONG | 41/75 | 0.55 | ORR, week 48 | doi:10.1002/art.38037 |

BELONG's arm n is inferred, because 41/75 and 44/75 reproduce the reported 54.7% and 58.7% exactly.

**Pooled (DL):** 0.51 (95% CI 0.44-0.57), tau2 0. LUMEN 'none' type: 0.72 (type mix 0.61).

**Verdict: UNDERPOWERED**, because the rule needs 300 or more patients.

**Descriptive only (not a verdict):**
- The model's 0.72 is above the pooled upper bound of 0.57, so the direction is over-resolution, i.e. the model's SOC is too strong.
- The type mix (0.61) is also above it.
- Interpolating the r297 map, an ORR of 0.51 corresponds to s_inf of about 0.49. At that strength the model's week-52 drug gap would be about 2x the current one (r297 table), and the late (week 104) gap would be positive.
- This is Emerging (n 219, 3 arms). The recalibration is **not applied**, because the rule's power threshold was not met.

**Decision:**
- None by rule.
- The r297 flag stands: absolute effect sizes and trial sizes are provisional.
- Follow-up: re-run CAC with a broader pre-registered search (add CRR/ORR control arms from belimumab, voclosporin full trial, obinutuzumab and abatacept LN RCTs) to pass 300 patients.

**Sources:** PubMed. DOIs as listed above.

**Audit r300 correction:** at s_inf of about 0.49 the week-104 gap stays positive but is **smaller** than the week-52 gap (sens_sinf: 'none' 27 -> 6 points, S1 34 -> 28). It does not grow. Growth needs s_inf >= 0.6.


**R-20261209-2:** amendment f59a826 (verdict meanings) came 32 min before harvest. It is 12b-timed for the thresholds only; the amended meanings are not 12b-timed.
