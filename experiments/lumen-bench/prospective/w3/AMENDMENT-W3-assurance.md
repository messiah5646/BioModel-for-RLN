# AMENDMENT-W3-assurance (round 177, 2026-11-28 UTC) to PREREG-W3 (ec6a487), from reviewer R-20261128-6

**Restarts the 1-h clock (rule 12b):** this amendment adds a metric and a decision rule (for the frozen assurance field).
No W3 or W1 trial has reported (CT.gov hasResults 0/38 at round 175, ~19:30Z), so no outcome can have been seen. Models,
frozen fields (assurance was already frozen as s5 item 8), inclusion rules, batch-K procedure, the other settlements'
metrics, re-open n and decision rules are unchanged. `freeze_w3.py` is unchanged (md5 9b015625).

## Why
F1 (`lumen simulate`) step b planned a retrospective calibration test of assurance on the CAL1 50-trial time-forward set.
That is PREREG-CAL1 secondary (b) again, on the same trials, with its answer known (gap -0.005, 95% CI -0.105 to 0.085,
INCONCLUSIVE by the +-0.10 CI rule; Brier P2 0.148 vs H2 0.192, difference CI -0.077 to -0.009; n 50 trials;
12b-timed; `experiments/lumen-v3/cal1_result.json` B_secondary_sig). Rule 8 forbids a non-independent re-test. The only
independent evidence is prospective, so the assurance question moves here. PREREG-W3 s5 item 8 froze assurance but s7/s8
gave it no metric, look n or decision rule.

## What is added
1. **s7 metric, assurance (A).** PREREG-CAL1 secondary (b) unchanged, applied to the frozen assurance A of each scored
   trial in P (W3 batches + the 21 W1 trials in `assurance_W1_21`). Event E2 = observed log OR / se_obs > 1.96 on the
   registered endpoint and visit (favourable direction), every active arm vs its own control, arm events averaged within
   a trial. Baselines: H2 = share of arms with lor/se > 1.96 in the committed tables at the PREREG-W3 input md5s
   (`resp_table.csv` for LN, `sri4_table.csv` / `bicla_table.csv` for SLE; late visits as in CAL1), and C05 = 0.5.
   Metric, bootstrap (2000 paired trial resamples, seed 20261128) and the three-branch PASS / FAIL / INCONCLUSIVE rules are
   PREREG-CAL1 s6, s8, s9 with P1 -> A, H -> H2. Rule 2b: the strongest trivial baseline is H2.
2. **s8 look n:** assurance at **50** scored trials, 2nd look **100** (same as CAL1: POW1 detects a gap of 0.20 at n 50).
   Below 50: interim numbers only, UNDERPOWERED, no decision.
3. **s9 decision (what `lumen simulate` prints):** PASS at a look -> assurance printed with "prospectively calibrated,
   Supported (n k trials)"; FAIL -> `lumen simulate` drops assurance and prints only power conditional on a user-supplied
   effect plus the historical success rate H2, labelled; INCONCLUSIVE or below look n -> assurance printed with
   "retrospective calibration-in-the-large -0.005 (CI +-0.10 not met, n 50, CAL1(b), 12b-timed, INCONCLUSIVE);
   prospective check pending (k of 50 scored)".
4. **Difference stated in advance.** The frozen A uses the anticipated se_ant (registered enrolment split equally across
   arms, table-median control rate), CAL1's P2 used the observed se_obs. At scoring, a sensitivity recomputes A with
   se_obs (descriptive; cannot change the verdict).

## No retrospective pass/fail
F1 may compare its simulated assurance with CAL1's P2 on the 50 trials **descriptively only** (agreement, no rule).

Research and simulation only. Not clinical or drug-development guidance.
