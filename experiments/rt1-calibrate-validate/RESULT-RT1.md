# RESULT-RT1 (round 308): NOT VALIDATED. LUMEN reports regimen rankings only; no absolute drug gaps or trial sizes

**Run:** started 16:57:03 UTC, 1 h 2 min 30 s after the PREREG commit 88f7448. BQ2 controls valid.

**Step 1 (fit):**
- The 'none'-type SOC week-52 responder share over the s_inf grid falls from 0.75 at 0.30 to 0.50 at 0.50, and to 0 at 0.70 or above.
- Fitted s_inf = **0.50**, share 0.50, inside the CAC CI 0.44-0.57. The fit succeeded.

**Step 2 (validate, no refit):**
- Predicted rituximab-rescue ORR (r264 primary: linear form, S2 0.36, S4frac 0) = **0.425**.
- Observed: 0.70 (0.51-0.86), n 445.
- Model error is 0.275, against 0.193 for the trivial baseline (pooled SOC 0.507).
- The prediction is outside the observed CI and worse than the baseline. **Verdict: NOT VALIDATED.**

**Why calibration could not help (mechanism check):**
- Under cd19_depletion@80, treated responses barely depend on s_inf. S1 median UPCR ratio is 0.519 vs 0.527, and the responders are 28/64 vs 28/64. S5 is 57/64 in both.
- So the rescue prediction (0.425) is identical to r264's uncalibrated value. Fixing SOC strength fixes the control arm but not the treated arm.
- The rescue gap comes from the type mix (the damage-only share 0.36 and the S1 response). That is the r264 explanation, not from SOC strength.
- Only scenarios with a damage-only share <= 0.23 and no S4 (0.51-0.66) reach the observed CI (corrected in audit r310; was '<= 0.14').

**Decision (pre-registered):**
- LUMEN stops printing absolute drug gaps and trial sizes. The BQ track reports **rankings only** (rule 8 entry added).
- The PROVISIONAL tag is replaced by "not reported". The r304 ROBUST rankings remain the BQ2 output.
- s_inf stays 0.3 in the code. Recalibrating would fix the control arm but would not validate, so T's recalibrate-or-wait question is answered: recalibration alone is not enough at the pre-registered S2 0.36. **Narrowed (r351, R-20261210-1):** NOT VALIDATED at the pre-registered S2 0.36; the secondary grid passes at S2 <= 0.23 with no S4. The absolute layer hinges on the damage-only share, which open data cannot pin; re-open if a pre-registered S2 estimate <= 0.23 comes from new data.
