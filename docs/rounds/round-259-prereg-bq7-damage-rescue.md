# Round 259: PREREG-BQ7 - does kidney damage explain rescue failure in refractory LN?

**New value:** a new big question that uses data which do exist (baseline chronicity index and rescue response in refractory cohorts), after BQ1 to BQ6 parked on missing post-therapy biopsies.

**Done:** PREREG-BQ7 pushed before any search. It fixes two queries, a cohort-level meta-regression (part A, >= 8 cohorts) and a per-patient logistic model (part B, >= 30 patients). Decision rule:
- slope upper bound < 0 -> damage matters, and baseline CI becomes the trial stratifier;
- interval excludes OR <= 0.75 per CI point and includes 0 -> refractoriness is activity-driven;
- otherwise UNRESOLVED.

**Decision changed:** none yet. Harvest is due >= 1 h after the push (the 18:23 run).
