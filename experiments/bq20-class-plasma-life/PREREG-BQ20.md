# PREREG-BQ20 (round 336, 2026-12-10): does BQ19's CLASS-NEUTRAL survive short-lived plasma cells?

**New value:** BQ19 (r334) excluded CD19 depletion because, in default LUMEN, it cannot halve antibodies by 6 months (8/384)
- a direct consequence of long-lived plasma cells. External evidence (PMID 43072371, Emerging) and S1R (r286) favour a shorter
plasma-cell life (d_Pl x 3 already makes S1 CD19-responsive). BQ19 has not been run under that biology, so whether LUMEN may
name a class, and whether CD19 depletion re-enters, is open.

**Decision line (rule 7):** decides whether the r334 rule 8 entry ("name only sustained antibody lowering") holds under the
short-lived plasma-cell biology (ROBUST), or becomes conditional on plasma-cell lifespan (CONDITIONAL, naming the class).

**Design (simulation, Hypothetical; Count: parameter sets).** run_bq19 unchanged (matched 50% antibody fall at day 180,
sustained vs 6-month course, 64 sets x S1/S4/S5 x linear/threshold1x, entry >= 32/64 per cell), except d_Pl x m for every type,
m in {3, 10} (the S1R grid points above the switch). Same verdict rule per m as BQ19.

**Rules (fixed now):** ROBUST if CLASS-NEUTRAL at both m; CONDITIONAL otherwise (report the class and m). Descriptive: the
number of rows where each class reaches the target, and the duration counts.
- Action: ROBUST -> r334 entry gains "holds for d_Pl x 1, 3, 10". CONDITIONAL -> r334 entry amended: "names class X if plasma
  cells are short-lived (m >= ...); no class otherwise" (Hypothetical).
- Run: `python3 experiments/bq20-class-plasma-life/run_bq20.py`, FOREGROUND, no earlier than 1 h 2 min after this commit.
  Import check only before commit.

**Power (rule 9(iv)):** not applicable (deterministic simulation).
**Declared prior knowledge:** BQ19 table (m = 1); S1R responder table (S1 only, m = 1-30). No BQ20 configuration has been run.
