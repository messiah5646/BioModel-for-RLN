# PREREG-S1R: if lupus plasma cells are short-lived and B-cell-fed, how big is LUMEN's plasma-cell lever? (round 284)

**New value:**
- BQ12 (r283) surfaced 43072371 (Cell 2026): lupus autoantibody plasma cells are short-lived and continuously replenished from B cells.
- LUMEN's S1 type assumes the opposite: g_l = 0.9 of antibody comes from a CD19-negative long-lived pool (Pl), with d_Pl as in the core.
- BQ8 observed a plasma-cell-over-anti-CD20 rescue gap of +0.12, against +0.22 predicted.
- This is the first check of whether shortening the Pl lifespan reconciles LUMEN with both observations. It is simulation only (Hypothetical) and comes before any change to BQ2's ranking.

**Design (run_s1r.py, committed with this PREREG and run no earlier than 1 h + 2 min later):**
- The same 64 G5 parameter sets, S1 typing as in run_bq2.py, both damage forms (linear, threshold1x with the same calibration).
- d_Pl is multiplied by m in {1, 3, 10, 30}. m = 1 must reproduce bq2_result.json's S1 rates (0.4375 / 1.0 linear); this is a control.
- Regimens: cd19_depletion@80 and plasma_targeting@80. Responder: upcr_ratio_52w <= 0.5.
- Implied rescue gap at r273's point (u = 0.15, S1 fraction f = 0.26 of active):
  gap(m) = (1 - u) x [f x (r_pc,S1 - r_cd19,S1)(m) + (1 - f) x (r_pc,S5 - r_cd19,S5)]
  S5 rates are taken from bq2_result.json, since S5 has no Pl change.

**Decision rule:**
- **RECONCILES:** some m <= 10 gives gap(m) <= 0.12 (BQ8's point estimate) in both forms.
  - BQ2's plasma-cell regimens lose their S1-specific rank. They are re-ranked as "no advantage over CD19 depletion when the reservoir is replenished".
  - The S1 reservoir is respecified as replenished in BQ2 sensitivity tables (Hypothetical).
- **DOES NOT RECONCILE:** gap(m) > 0.12 even at m = 30.
  - The lever's size cannot come from Pl lifespan alone. The conflict is logged and the rank is unchanged.
- **PARTIAL:** reconciles in one form only.

**Declared:** BQ8's +0.12 is already-seen data. This is a consistency check (calibration), not an out-of-sample test. No literature data are used.
