# PREREG-BQ18 (round 326, 2026-12-10): does the one FcRn-blocker LN trial support LUMEN's delivered-strength leader?

**New value:** BQ16/BQ17 (+ audit r325) left LUMEN naming sustained antibody lowering as its leading component at strengths
real drugs reach (Hypothetical, simulation only). NCT05810948 (efgartigimod IV vs placebo, on top of glucocorticoid + MMF
induction, active class III/IV +/- V LN, n 73, 24-week treatment, completed 2025-07) is the only randomized patient test of
sustained IgG lowering in LN. No LUMEN claim has yet been checked against it.

**Decision line (rule 7):** decides whether LUMEN's delivered-strength leader carries a patient-data caveat (rule 8 entry) or
stays simulation-only with one supporting/neutral RCT.

**Prior knowledge declared:** design fields from CT.gov read in r317/r326 (no results posted; has_results false today). No
publication, abstract, press release or results for this trial have been read. LUMEN reports rankings only (rule 8 entry r308),
so the prediction is directional: efgartigimod + SOC beats SOC (fcrn arms beat SOC in every non-S4 cell, BQ16/BQ17).

**Harvest (fixed):** (1) CT.gov results for NCT05810948 (connector); (2) PubMed: `efgartigimod AND "lupus nephritis"` (all hits);
(3) one web search: `efgartigimod lupus nephritis ZL-1103-013 results`. Use the first full results source in that order;
conference abstracts and company releases count if they give the primary endpoint with a comparison.

**Endpoints and rules:**
- Manipulation check: total IgG reduction in the efgartigimod arm >= 50% at any reported visit. If reported and < 50% -> NOT-A-TEST
  (the trial did not deliver sustained lowering). If not reported, proceed and say so.
- Primary: week-24 UPCR change, efgartigimod vs placebo (ratio or difference, as reported).
  - SUPPORTS: benefit for efgartigimod with 95% CI or p < 0.05 excluding no effect.
  - CONTRADICTED: point estimate shows no benefit (equal or favouring placebo).
  - INCONCLUSIVE: benefit direction, but CI includes no effect.
- If no results are public in any of the three sources: UNAVAILABLE (watch; re-check at W1 weekly).
- Secondary (descriptive only): week-24 CRR proportions.
- Action: CONTRADICTED -> rule 8 entry: the delivered-strength leader is flagged "no benefit at 24 weeks in the one LN RCT (n 73)".
  SUPPORTS/INCONCLUSIVE -> leader stays Hypothetical with "one RCT, direction consistent". Never upgrades beyond Emerging (n 73, 24 w).

**Power (rule 9(iv)):** the evidence is the trial's own estimate, not a new sample test; with n 73 a non-significant result is
likely (INCONCLUSIVE), which is stated now. Harvest proceeds because CONTRADICTED (no-benefit point estimate) is decision-relevant
regardless of power.

**Timing:** harvest no earlier than 1 h 2 min after this commit.
