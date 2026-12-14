# PREREG-BQ9: does CAR-T break LUMEN's damage-only ceiling in refractory LN? (round 269)

**New value:** the first out-of-sample test of r268's post-hoc result, which put the damage-only (S2) share at 0.14-0.23. It uses a therapy class not used to derive that result. If S2 >= 0.14, no immunotherapy can exceed a renal response rate of 1 - 0.14 = **0.86** in refractory LN, because S2 patients are declared non-responders. CAR-T is the deepest B-lineage reset available, so it is the strongest available challenge to that ceiling.

**Question:** in published CAR-T cohorts with active refractory LN at infusion, is the pooled renal response above 0.86?

**Data (open, PubMed connector only):**
- Include CD19, BCMA or dual-target CAR-T cohorts with at least 3 LN patients who had active LN at infusion.
- Outcome: complete or partial renal response, as the authors define it, at the last reported follow-up of at least 3 months.
- Overlapping reports: keep the largest report. Case reports and reviews are excluded.
- Searches (fixed):
  - q1 `(CAR-T OR "chimeric antigen receptor") AND "lupus nephritis"`
  - q2 `(CD19 OR BCMA) AND "CAR T" AND (lupus) AND (renal OR nephritis)`

**Analysis:** fit_bq9.py (committed with this PREREG, before any harvest). DerSimonian-Laird logit pool (pool_bq6.dl_pool, with continuity correction).

**Verdict rule:**
- UNDERPOWERED: fewer than 3 cohorts or fewer than 20 patients.
- **CEILING BROKEN** (S2 band falsified): pooled lower 95% bound > 0.86. This would mean S2 < 0.14, or that S2 patients can respond after all.
- CONSISTENT: lower bound <= 0.86 and upper bound >= 0.77.
- BELOW CEILING: upper bound < 0.77. CAR-T does not reach the ceiling, so the test is uninformative about S2.

**Known biases, declared in advance:**
- Early CAR-T cohorts are highly selected, which biases response upward and makes a false CEILING BROKEN more likely.
- Follow-up is short.
- Some patients are reported with SLE-wide endpoints (DORIS/SRI) only. Those are not counted unless a renal outcome is given.

**Timing:** harvest and analysis no earlier than 1 h + 2 min after this commit (rule 12b).

**Secondary rule (added before harvest, after the power check in bq9_power.json):**
- Power check: the primary random-effects rule almost never fires. With 5 cohorts and a true response of 0.97, it says CEILING BROKEN only 2% of the time, because of continuity correction and small cohorts.
- So a secondary test is pre-registered: pool all counts and take the exact one-sided 95% Clopper-Pearson lower bound. If that bound is > 0.86, the result is **CEILING STRAINED**.
- Its false-positive rate at a true response of 0.86 is 3-4%. Its power is 0.77 at a true response of 0.97 with 5 cohorts, and 1.0 at 1.0.
- It ignores between-study heterogeneity, so it is reported as secondary.
