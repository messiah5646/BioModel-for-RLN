# Round 297: LUMEN's drug effects depend strongly on how strong its built-in standard care is

**New value:**
- Before the CAC harvest, this shows which model outputs hinge on the control-arm calibration.
- It also corrects a framing error in r293 and r295.

**Correction:**
- LUMEN's "untreated" arm already contains standard care: background MMF/steroid-like suppression to 30% of the drive (s_inf 0.3).
- r293 and r295 called it untreated and said "the model has no SOC arm". That is wrong. The model's control is a SOC arm, so the comparisons with trial placebo + SOC arms are like-for-like.

**Finding (model, Hypothetical; 64 sets, CD19 depletion at 80%):**

| SOC strength (s_inf) | control responders at wk 52 | drug gap at wk 52 | drug gap at wk 104 |
|---|---|---|---|
| 0.3 (current) | 75% | 14 pts | 0 |
| 0.45 | 61% | 27 | 6 |
| 0.6 | 22% | 66 | 30 |
| 0.8 | 0% | 84 | 100 |

- The drug-minus-control gap changes about sixfold across plausible SOC strengths.
- With weaker SOC (s_inf 0.6 or above in S1), the benefit **grows** from week 52 to week 104. That is the direction NOBILITY showed.
- So r293's prediction (DD <= 0) holds only at the current, uncalibrated SOC strength.

**Decision:**
- LUMEN's absolute drug-effect sizes and trial sizes are provisional until CAC pins s_inf. Regimen rankings are less affected but are not checked here.
- The r293 withdrawal of the 104-week recommendation is now itself conditional on CAC.

**Next:** CAC harvest from about 11:57 UTC.
