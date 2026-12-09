# RESULT-BQ13 (round 294): UNDERPOWERED. Only one trial has both week 52 and week 104 (n 125)

**New value:** the first real-trial check of the r291/r293 question of whether the B-cell-depletion benefit grows by year 2.

**Harvest:** started 09:56 UTC, which is 1 h 2 min after the PREREG commit 71c54fe. Searches q1 and q2 gave 10 unique PubMed records, all screened (screen.tsv).
- Only NOBILITY (PMID 34615636, doi:10.1136/annrheumdis-2021-220920) reports CRR per arm at both week 52 and week 104.
- REGENCY (39927615) reports week 76 only in its abstract.

**Data:** NOBILITY CRR.

| | obinutuzumab | placebo |
|---|---|---|
| week 52 | 22/63 | 14/62 |
| week 104 | 26/63 | 14/62 |

**Result:** DD = +0.063 (95% CI -0.16 to +0.29), k 1, n 125.
- **Verdict: UNDERPOWERED**, because the rule needs at least 2 trials and 200 patients.
- The sensitivity analysis without NOBILITY has k 0.

**Descriptive only:**
- The point estimate is above LUMEN's fixed prediction (DD <= 0), but the CI includes it.
- The real control arm (standard care) stayed flat (23% -> 23%), while LUMEN's untreated control resolves (72% -> 100% for the 'none' type).
- This points at the model's control dynamics, possibly the missing SOC arm or flare resolution that is too fast, rather than at S1. It is Emerging (weak, n 125, one trial), and it was already known from training.

**Decision:**
- r291's 104-week read-out recommendation stays withdrawn (r293).
- New queue candidate: check LUMEN's untreated or SOC control-arm trajectory against placebo arms of LN RCTs (control-arm calibration).
- Re-open BQ13 when a second B-cell-depletion RCT publishes CRR at both week 52 and week 104 (e.g. REGENCY full text, or a rituximab/ocrelizumab long-term report).

**Audit r295 note:** LUMEN's response (a 50% or greater UPCR fall) is not CRR, so the "72% vs 23%" levels are not comparable. Only the trend direction is, and weakly. The control-arm calibration must use a matched endpoint.

**Correction (r297):** the model's control arm already includes standard care (s_inf 0.3), so it is not 'untreated'. The DD <= 0 prediction holds only at s_inf 0.3. With weaker SOC (s_inf >= 0.6) the gap grows by week 104 (experiments/cac-control-arm/sens_sinf.json).
