# Audit r295 (rounds 291-294): PASS with one wording correction

**New value:** checks the r293 withdrawal and the r294 lead before the control-arm calibration item is built on them.

| check | result |
|---|---|
| r292 PREREG before harvest | 71c54fe at 08:54:07; harvest at 09:56:38, a gap of 1 h 2 min 31 s. PASS |
| r293 model prediction fixed before harvest | 1c89922 at 09:24:54, before 09:56. PASS |
| r293 S1 numbers | treated-minus-control gap 0.438-0.344 = 0.094 at week 52 and 1.000-0.922 = 0.078 at week 104. Matches model_pred.json. PASS |
| r294 NOBILITY numbers | 22/63 = 0.349, 14/62 = 0.226, 26/63 = 0.413; DD = +0.063. Matches the abstract (35/23, 41/23). PASS |
| r294 screening | 10 unique records, all screened, no cap. REGENCY excluded (abstract has week 76 only). PASS |
| r294 "flat control vs model resolving" | **Wording correction** (below) |

## Correction to r294
- **The endpoints differ.** LUMEN's 'response' is UPCR falling to half or less of baseline, which is closer to partial renal response. NOBILITY's figure is CRR, a stricter, absolute endpoint. The levels (72% vs 23%) are not comparable. The 52->104-week trend (model rising, real CRR flat) is comparable only in direction, and only weakly.
- **Why the model's control resolves:** the reference parameters drive activity with a transient trigger (s_inf, tau_s = 45 days), and Y0 is a flare state. So the model's untreated course is a decaying flare by design. It is not a bug, but it has never been calibrated against placebo arms.
- **Condition for the queued control-arm calibration:** it must use a matched endpoint, i.e. the share with a 50% or greater UPCR fall, or partial or overall renal response in placebo or SOC arms, at weeks 24, 52 and 104.
- The r294 lead stays **Emerging (weak)**, framed as a question, not a mismatch.

Verdict: PASS. The decisions of r293 (104-week recommendation withdrawn) and r294 (BQ13 UNDERPOWERED) stand.

**Correction (r297):** the model's control arm already includes standard care (s_inf 0.3), so it is not 'untreated'. The DD <= 0 prediction holds only at s_inf 0.3. With weaker SOC (s_inf >= 0.6) the gap grows by week 104 (experiments/cac-control-arm/sens_sinf.json).
