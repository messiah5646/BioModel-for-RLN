# PREREG-BQ23 (round 348, 2026-12-10 ~13:00 UTC): does LUMEN's class ranking match observed LN RCT class effects?

New value: the first real-trial check of LUMEN's BQ2/BQ14 class ranking, which is LUMEN's only reported output (rule 8, r308) and has never been compared with patient trials. Rule 9g, real data.
Decision: the ranking is kept and labelled "consistent with LN RCTs (k stated)" or labelled "contradicted by LN RCTs". If NOT-DISCRIMINATING, no label changes and that fact is recorded.

**Disclosure:** the headline outcomes of these trials are known to the project (experiments/lumen-bench/resp_table_plus_pub.csv, committed earlier). This is therefore not a blind test. Its value is that LUMEN's ranking and the test rule are fixed here, from committed model outputs, before the pooled comparison is computed.

**Part A (count pre-check, n only, done before this PREREG):**
- Map LUMEN classes to trial targets: cd19_depletion = CD20 (LUNAR, BELONG, NOBILITY, REGENCY; k 4); activation_block = CD80/86 or CD40 (ACCESS, ALLURE, BMS-LN, BI655064, CFZ533; k 5).
- plasma_targeting: PALIZADE only (immunoproteasome; k 1, descriptive). antibody_clearance: k 0.
- Excluded as off-core (LUMEN has no such class): BAFF, IFNAR, IL-23, IL-17A, C5, factor D, TWEAK, calcineurin. BAFF (k 2) is reported descriptively under both mappings.
- One row per trial: the drug-vs-control row at the timepoint nearest week 52; ties go to the first listed row. Trials with several rows at that week use the first listed row.

**Part B (fixed LUMEN ranking, from committed experiments/bq2-regimen/bq2_result.json, 384 calibrated rows; Hypothetical):**
- Week-52 responder gain vs SOC: cd19_depletion@40 0.076, activation_block@40 0.026 (@80: 0.076 vs 0.068); plasma_targeting and antibody_clearance 0.299.
- Predicted order: B-cell depletion > activation block (this is the testable pair). The model's absolute gaps are not used (rule 8).

**Part C (test, run_bq23.py):**
- Per class, DerSimonian-Laird random-effects pooled risk difference (drug minus control). diff = cd19_depletion minus activation_block, SE = sqrt(var_B + var_A).
- CONSISTENT if diff > 0 with one-sided p < 0.05.
- CONTRADICTED if diff < 0 with one-sided p < 0.05.
- NOT-DISCRIMINATING otherwise.
- Power (n only, p 0.35 assumed): 0.66 (tau 0) to 0.50 (tau 0.05) for a clinically meaningful between-class difference of 0.10. Power for LUMEN's own @40 gap (0.05) would be only 0.20-0.27, but rule 8 bars using LUMEN magnitudes. Rule 9(iv) is met at 0.10, and the low power for small gaps is stated.
- Secondary (descriptive): a fixed-effect version; leave-one-trial-out; BAFF mapped to each class; PALIZADE.
- Harvest from 14:05 UTC.
