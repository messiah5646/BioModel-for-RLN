# PREREG-RT1: calibrate SOC strength on the CAC arms, then validate on the rituximab-rescue rate (round 306; reviewer route RT-20261209-1)

**New value:**
- This is the first calibrate-then-validate test of LUMEN's absolute outputs.
- It decides whether absolute drug gaps and trial sizes lose the PROVISIONAL tag (R-20261209-1), or whether LUMEN stops printing them and reports rankings only.

**No new harvest.**
- Calibration data: experiments/cac-control-arm/arms.tsv only (k 3, n 219; pooled 0.507, DL 95% CI 0.441-0.572).
- Validation target: PMID 42806593 rituximab-rescue ORR at 12 months, 0.70 (0.51-0.86), n 445 (r264).
- Both values are already seen. The test is out-of-sample only in the sense that s_inf is fitted without the rescue value. Declared.

**Step 1 (fit):**
- Grid s_inf in {0.30, 0.35, ..., 0.80}. For each, compute the 'none'-type SOC (no effector) responder share at week 52 (UPCR ratio <= 0.5) over the 64 G5 sets, with s_inf fixed for all sets.
- Choose the grid value closest to 0.507.
- **Stop rule:** if no grid value gives a share inside 0.441-0.572, report FIT FAILED and add no parameters.

**Step 2 (validate, no refit):**
- Re-run run_bq2 at the fitted s_inf. Compute the r264 rescue prediction with the r264 formula, primary scenario linear form, S2 = 0.36, S4frac = 0 (r264's headline).
- Secondary: all of r264's (S2, S4frac) grid.

**Verdict:**
- **CALIBRATED-VALIDATED:** the prediction lies in 0.51-0.86 AND |pred - 0.70| < |0.507 - 0.70| = 0.193. The trivial baseline is the pooled observed SOC rate.
  - Then the trial sizes lose PROVISIONAL and carry "calibrated on k 3, validated on n 445" (Emerging).
- **NOT VALIDATED:** anything else.
  - Then LUMEN stops printing absolute drug gaps and trial sizes, and the BQ track reports rankings only (rule 8 entry).

**Timing:** run no earlier than 1 h + 2 min after this commit. Code is committed now (calib_validate.py).
