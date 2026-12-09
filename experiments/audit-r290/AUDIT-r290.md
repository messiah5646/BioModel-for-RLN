# AUDIT-r290 (rounds 286-289)

**New value:** checks whether S1R's "RECONCILES" verdict carries the decision it was used for.

## Finding 1 (material framing): BQ8 never ruled out the old model
- r286 said the replenished model "now agrees with BQ8's observed +12". That is true, but the current model's +0.19 also lies inside BQ8's 95% CI (-0.11 to +0.35).
- The pre-registered rule compared with BQ8's point estimate, which is weak evidence. BQ8 does not discriminate between m = 1 and m = 3.
- **Corrected framing:** the decision that plasma-cell regimens lose their S1-specific rank rests mainly on the external mechanistic evidence (43072371, Emerging, 1 study) plus r287's fragility result, not on BQ8. BQ8 is merely consistent with both.
- The decision stands, but its label stays Hypothetical and conditional on 43072371 being replicated. Applied to RESULT-S1R and the r286 round doc.

## Checks that pass
- r286 control: m = 1 reproduces bq2_result.json exactly. The post hoc f_l sensitivity was declared, and the patch was verified (f_l = d_Pl = 0.0057 at m = 3).
- r287: half-lives computed correctly (ln 2 / 0.0019 per day = 365 days). Labelled descriptive and post hoc, with no default change.
- r288 / S1W 12b timing: PREREG ef90394 at 07:24:00 UTC, run at 08:26:18 UTC. PASS. The script's own control (week-52 ratio equals run_bq2's simulate) gave a maximum difference of 0.0.
- r289: no-op, nothing committed. PASS.
- Labels: all simulation results are Hypothetical. No Supported or Established claims.

**Verdict:** PASS, with 1 material framing correction (Finding 1).
