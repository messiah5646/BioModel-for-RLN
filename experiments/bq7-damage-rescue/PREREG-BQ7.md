# PREREG-BQ7: does kidney damage explain why refractory LN fails rescue therapy? (round 259)

**New value:** BQ1 to BQ6 could not separate the refractory types (S1 reservoir, S2 damage, S4 kidney-locked, S5 severity) because no open data have post-therapy biopsies. BQ7 uses data that do exist: BASELINE chronicity index (CI) and response in published refractory-LN rescue cohorts (rituximab, obinutuzumab, belimumab add-on, CNI/multitarget, bortezomib/daratumumab, CAR-T). If damage (S2) drives rescue failure, response must fall with baseline CI. Not a repeat:
- Q16 (r106) tested the SHAPE of proteinuria decline by CI in treated (mostly first-line) LN.
- BQ6 (r258) counted activity on REPEAT biopsy.
Neither related baseline damage to RESCUE response in refractory LN (grep "chronicity index" over PREREGs: only Q16, BQ4).

## Competing explanations and predictions
- S2 damage dominant: complete renal response (CR) falls steeply with CI (cohort slope < 0; per-patient OR per CI point < 1).
- S1/S4/S5 activity-driven: CR is roughly independent of CI (slope ~ 0) and depends on the agent/target instead.
- Ecological confound: cohorts with high CI may also differ in agent, follow-up or CR definition; part B (per-patient) guards against this.

## Data (open only; harvest starts >= 1 h after this push, rule 12b)
PubMed via the connector (abstracts plus open PMC full text). Queries fixed now:
1. ("refractory lupus nephritis" OR "resistant lupus nephritis") AND (rituximab OR obinutuzumab OR belimumab OR tacrolimus OR "multitarget" OR bortezomib OR daratumumab OR "CAR T" OR "chimeric antigen")
2. "lupus nephritis" AND (refractory OR resistant) AND "chronicity index"
Inclusion: >= 5 patients with LN refractory to at least one standard induction; rescue therapy named; baseline (pre-rescue or
last) biopsy CI reported as mean/median (part A) or per patient (part B); renal response at 6-24 months with CR reported.
One row per cohort (largest report if overlapping).

## Analysis (fixed now)
- Part A (cohort-level): random-effects meta-regression of logit(CR) on mean baseline CI (medians used as means; sensitivity
  excluding medians), weights 1/(var + tau2), DerSimonian-Laird tau2 from residuals. Slope b per CI point with 95% CI.
- Part B (per-patient): pooled logistic regression of CR (yes/no) on CI with a cohort fixed effect (if >= 2 cohorts); exact
  CI by profile likelihood if separation. Also CR rate for CI >= 4 vs < 4.
- Trivial baseline: intercept-only model (pooled CR rate); report the change in tau2 / deviance.

## Decision rule
- Part A needs >= 8 cohorts; part B needs >= 30 patients. Fewer -> that part is UNDERPOWERED.
- DAMAGE MATTERS: slope upper 95% bound < 0 in A or B, with the other part (if powered) not positive. Consequence: LUMEN's
  refractory mixture gets an empirical damage weight; BQ2 trial design adds baseline CI as the enrolment stratifier
  (a biopsy variable that exists today), ahead of an unvalidated urine marker (BQ4).
- DAMAGE DOES NOT EXPLAIN RESCUE FAILURE: slope 95% CI excludes the S2 prediction, defined as an OR per CI point <= 0.75
  (logit slope <= -0.29), and includes 0. Consequence: refractoriness is mainly activity-driven (S1/S4/S5); this
  strengthens BQ6's descriptive split.
- Otherwise -> UNRESOLVED, with the interval reported.
Labels: Emerging at most (observational, ecological in A). Not clinical guidance.

## Synthesis
One line each in BIG-QUESTIONS (BQ7), DISCOVERY-REGISTRY (H-05 damage, H-04/H-10), DECISION_LOG; LUMEN refractory mixture
weights noted as a follow-up only if DAMAGE MATTERS.
