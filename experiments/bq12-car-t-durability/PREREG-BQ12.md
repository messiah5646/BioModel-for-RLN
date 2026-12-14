# PREREG-BQ12: does adding BCMA (plasma-cell) coverage make CAR-T remissions in SLE more durable? (round 281)

**New value:**
- BQ8 (r268) tested LUMEN's plasma-cell lever on response, and came out UNRESOLVED.
- LUMEN's S1 reservoir also predicts durability. After CD19-only depletion, CD19-negative long-lived plasma cells survive, so relapse should be more frequent than after BCMA-containing CAR-T.
- This is a second, independent endpoint for the same lever.
- Not a repeat:
  - P6 (r118) used autoantibody titre curves (not identifiable).
  - BQ9 compared response with a ceiling.
  - Neither compared relapse by CAR-T target.

**Declared prior exposure (12b caveat):** while working on BQ9 and BQ11, I read relapse statements in 41612420 (BCMA-CD19), 41935952, 40866583 and 41541778 (CD19 or CD19/22). The primary analysis includes them. A sensitivity analysis excludes them.

**Question:** among SLE patients (with or without LN) who responded to CAR-T, is the proportion who relapse during follow-up higher after CD19-only (or CD19/CD22, CD20) CAR-T than after BCMA-containing CAR-T (BCMA or BCMA-CD19)?

**Definitions:**
- Relapse: a clinical flare after remission, or SLEDAI-2K increase of more than 3, as the authors report it. Serology-only reactivation is not a relapse; it is recorded separately.
- Cohorts: at least 3 SLE patients and median follow-up of at least 6 months. Dedupe overlapping reports, keeping the longest follow-up.
- Denominator: responders, or all infused patients if responders are not separated. Record which.

**Searches (fixed):**
- q1 `(CAR-T OR "chimeric antigen receptor") AND ("systemic lupus erythematosus" OR "lupus nephritis") AND (relapse OR flare OR durable OR "follow-up")`
- q2 `(BCMA OR CD19) AND "CAR" AND lupus AND (clinical trial OR cohort OR "case series")`

**Analysis:** fit_bq12.py, committed with this PREREG. DerSimonian-Laird logit pool per class, then the difference (CD19-class minus BCMA-class) with combined SE.

**Verdict rule:**
- UNDERPOWERED: fewer than 3 cohorts or fewer than 20 patients in either class.
- **DURABILITY LEVER SUPPORTED:** difference lower 95% bound > 0. Then BQ2's plasma-cell regimens gain a durability argument (Emerging, n).
- **NOT SUPPORTED:** difference upper 95% bound < 0.10, which excludes a clinically meaningful durability advantage. The S1 reservoir is then not the relapse driver after CAR-T.
- UNRESOLVED: anything else.

**Biases, declared in advance:**
- Follow-up differs by class (early BCMA-CD19 cohorts have long follow-up), which biases towards more BCMA-class relapses.
- Small cohorts, variable relapse definitions, and selective reporting.

**Timing:** harvest no earlier than 1 h + 2 min after this commit (rule 12b).

**Power (bq12_power.json, before harvest; cohorts of 4-15 patients):**
- A large gap (0.25 vs 0.05) is detected 31% / 58% / 83% of the time with 3 / 5 / 8 cohorts per class.
- A modest gap (0.20 vs 0.10) is detected only 7-20% of the time.
- With no gap (0.10 vs 0.10), NOT SUPPORTED is reached 8-33% of the time.
- So only a large durability advantage is detectable. UNRESOLVED is the most likely outcome otherwise.
