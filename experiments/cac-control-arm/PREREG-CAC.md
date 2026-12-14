# PREREG-CAC: is LUMEN's untreated course calibrated against real control arms? (round 296)

**New value:**
- Every LUMEN drug-effect estimate is a treated-minus-untreated difference: BQ2 ranks, trial sizing, and BQ13's prediction.
- The untreated course (a flare decaying with tau_s 45 d) has never been checked against data. This is the first calibration of the model's baseline.
- Not a repeat: grep for "placebo arm" or "control arm" calibration in the PREREGs finds none.

**Decision line:**
- If LUMEN's untreated responder share exceeds what real standard-of-care control arms achieve, the model's flare decays too fast. Then the trigger decay (s_inf, tau_s) must be recalibrated before any further drug-effect or trial-size claim, and BQ2 or sizing outputs are flagged as provisional.
- If the share is below the SOC arms, the baseline is plausible, because untreated should do worse than SOC.

**Prior knowledge, declared:** I know from training that placebo plus SOC arms in recent LN RCTs reach roughly 30-50% overall (complete plus partial) renal response at week 52. Numbers will come only from sources found by the fixed search.

**Model side (computed in this commit, before harvest):** model_ctrl.py gives the share with UPCR ratio <= 0.5 when untreated, at weeks 24, 52 and 104.
- Primary: 'none' type, linear form, 64 G5 sets.
- Sensitivity: type mix none 0.70 / S1 0.15 / S4 0.075 / S5 0.075.

**Data:**
- Control (placebo + SOC) arms of randomised LN trials. Any add-on drug is accepted.
- Endpoint: overall renal response (ORR = complete + partial), or a >=50% UPCR reduction, at week 52 (+/- 4 weeks). This endpoint matches LUMEN's response, per audit r295.
- Source: PubMed abstracts, or full text where the connector provides it.
- Search (fixed): `"lupus nephritis" AND randomized AND placebo AND ("overall renal response" OR "partial renal response")`, max 60.

**Analysis:** fit_cac.py (committed now). DerSimonian-Laird logit pool of the control-arm ORR (experiments/bq6-s4-share/pool_bq6.dl_pool).

**Verdict at week 52:**
- UNDERPOWERED: fewer than 3 arms or fewer than 300 patients.
- **OVER-RESOLVES:** model 'none' share > upper 95% bound of the pooled SOC ORR.
- **PLAUSIBLE:** model share < lower 95% bound.
- INSIDE: otherwise. The model's untreated course equals SOC, which is too optimistic for untreated but not decisive.

**Caveat:** untreated is not SOC. Real patients all get SOC, so the test is one-sided by design. A model untreated share at or above SOC is the problem signal.

**Timing:** harvest no earlier than 1 h + 2 min after this commit.

## Addendum (round 297, before harvest)
**Correction of framing.**
- LUMEN's "untreated" arm is not untreated. The core applies background MMF/steroid-like immunosuppression, s(t) = s_inf + (1 - s_inf)·exp(-t/tau_s), with s_inf 0.3 (core_rln.py lines 66-67). So the model's control arm IS a standard-of-care arm.
- The comparison is therefore like-for-like, and the caveat above ("untreated is not SOC") is withdrawn.
- Verdict meanings: OVER-RESOLVES = the model's SOC is too strong. PLAUSIBLE becomes "the model's SOC is too weak". INSIDE = calibrated.

**Recalibration map (sens_sinf.py, 64 sets, 'none' type, week-52 control share):**

| s_inf | 0.3 | 0.45 | 0.6 | 0.8 |
|---|---|---|---|---|
| control share at week 52 | 0.75 | 0.61 | 0.22 | 0.00 |

If the verdict is not INSIDE, s_inf will be re-set by interpolating this map at the pooled ORR. That is a post-verdict step and is labelled as such.
