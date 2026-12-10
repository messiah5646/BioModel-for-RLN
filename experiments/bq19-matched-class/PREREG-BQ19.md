# PREREG-BQ19 (round 331, 2026-12-10): at a matched antibody fall, does drug class matter, or only duration?

**New value:** BQ16-BQ17 moved LUMEN's named leader twice, and audit r325 found the BQ17 gap was duration (2 years vs 6 months),
not class. No run has yet compared the classes at the SAME observable effect and the SAME schedule. This test does, so LUMEN's
ranking can say whether it names a drug class at all, or only "sustained antibody lowering".

**Decision line (rule 7):** decides whether LUMEN's ranking output names a drug class (CLASS-MATTERS) or only a delivery
property (CLASS-NEUTRAL: "sustained lowering, any class"); and records the duration effect per class.

**Design (simulation, Hypothetical; Count: parameter sets).** BQ2 machinery unchanged (64 G5 sets, S1/S4/S5, linear/threshold1x).
- Classes: cd19_depletion, plasma_targeting, antibody_clearance, activation_block.
- Per set x type x form, each class's strength is set by bisection so that, under continuous delivery, antibody at day 180 is
  50% of SOC (cap 5/day; activation_block cap 1.0). Classes that cannot reach it are dropped for that row and counted; a class
  enters a cell only if it reaches the target in >= 32/64 sets.
- Schedules at that strength: sustained (days 0-728) and 6-month course (days 0-182).
- Metric per cell: median damage_104w ratio to SOC; week-52 responder share, descriptive.

**Rules (fixed now):**
- Per cell, the best sustained class = lowest median damage ratio; the cell has a margin if best <= 0.9 x second best.
- CLASS-MATTERS (class X) if the same class is best in >= 5/6 cells AND >= 4/6 cells have a margin; else CLASS-NEUTRAL.
- Duration (descriptive): count of cells where sustained beats the 6-month course, per class.
- Action: CLASS-NEUTRAL -> rule 8 entry: LUMEN's ranking names only "sustained antibody lowering"; no class is named.
  CLASS-MATTERS -> the ranking names class X at matched antibody fall (Hypothetical).
- Run: `python3 experiments/bq19-matched-class/run_bq19.py`, FOREGROUND, no earlier than 1 h 2 min after this commit.
  Only an import check before commit.

**Power (rule 9(iv)):** not applicable (deterministic simulation, fixed ensemble).
**Declared prior knowledge:** BQ16/BQ17 tables (unmatched strengths). No matched-strength run has been made.
