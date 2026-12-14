# PREREG-BQ21 (round 341, 2026-12-10): BQ20 and S1R with the plasma-cell pool size held

**New value:** audit r340 found that BQ20 and S1R multiplied the plasma-cell death rate d_Pl by m without the production rate
f_l, so the pool shrank to 1/m (Pl* = f_l*s*B/d_Pl). Scaling both by m keeps the pool size and models what was intended: the
same pool, turning over m times faster (fed by B cells, as PMID 43072371 reports). Neither run has been done this way.

**Decision line (rule 7):** decides (A) whether the suspended r339 amendment (antibody clearance named under short-lived
plasma cells) is reinstated or dropped, and (B) whether S1R's "S1 becomes CD19-responsive" (r286) is confirmed or withdrawn.

**Design (simulation, Hypothetical; Count: parameter sets).** d_Pl x m and f_l x m for every type, m in {1, 3, 10}.
- Part A: run_bq19 unchanged (matched 50% antibody fall at day 180; sustained vs 6-month; entry >= 32/64 per cell), summarised by
  run_bq20.summarise. Control: m = 1 must reproduce BQ19's best classes (plasma 3 linear, clearance 3 threshold).
- Part B: S1 type, cd19_depletion@80 and plasma_targeting@80 (BQ2 regimens), week-52 responder share, both damage forms.
- Untreated-arm check (new, from the r340 lesson): median SOC damage per cell and S1 SOC responder share reported per m.

**Rules (fixed now):**
- A: ROBUST-NEUTRAL if CLASS-NEUTRAL at m = 3 and 10 -> the r339 amendment is DROPPED. CONDITIONAL (class X) -> the amendment is
  REINSTATED with the pool-held premise.
- B: S1 cd19@80 responder share at m = 3 >= 0.9 in both forms -> S1R-CONFIRMED; <= 0.6 in both -> S1R-WITHDRAWN (S1 stays a
  reservoir type and plasma-cell regimens keep their S1 rank); else S1R-PARTIAL.
- If the m = 1 control does not reproduce BQ19, the run is void and reported as such.
- Run: `python3 experiments/bq21-pool-held/run_bq21.py`, FOREGROUND, no earlier than 1 h 2 min after this commit.
  Only an import check (d_Pl/f_l ratio) before commit.

**Power (rule 9(iv)):** not applicable (deterministic simulation).
**Declared prior knowledge:** BQ19, BQ20 (confounded) and S1R (confounded) tables. No pool-held run has been made.

**Disclosure (round 342, before the run; changes no model, metric, rule or inclusion):** Part B's outcome was effectively seen
before this PREREG: r286's post hoc sens_fl.json (f_l x m, S1, cd19@80 / plasma@80) gives cd19 1.00 at m = 3 and 10 in both
forms. Part B is therefore a pre-registered confirmation, not a blind test. Part A (classes at matched antibody fall, pool held)
has not been run in any form.
