# PREREG-SINF: do LUMEN's BQ2 regimen rankings and trial sizes survive a weaker standard-care arm? (round 302)

**New value:**
- CAC and CAC-2 (r298, r301; n 219 and 287, UNDERPOWERED) point to the model's SOC being too strong: 0.72 vs 0.47-0.51.
- T is being asked whether to recalibrate (s_inf 0.3 -> about 0.5). This item tells T what that choice would change in BQ2, the regimen ranking and trial sizes, before T decides.
- r297 changed only effect sizes. Rankings were never checked (r297: "rankings less affected but not checked").

**Decision line:**
- If the rankings are ROBUST, BQ2's regimen recommendations stand whatever T decides. Only trial sizes are provisional.
- If they are FRAGILE, BQ2's regimen recommendations also become provisional, and the recalibration decision becomes urgent.

**Method (simulation only, Hypothetical):** run_sinf.py re-runs run_bq2 (same 64 G5 sets, types, forms and regimens) with s_inf = 0.5 for every set. Then analyse_bq2 rules are applied unchanged to the new rows.

**Comparison with the existing bq2_analysis.json (s_inf as drawn):**
- (a) The top-3 lists per type x form x {base}: the share of the 6 base cells (S1/S4/S5 x 2 forms) whose rank-1 regimen is unchanged.
- (b) Kendall tau between the old and new median-damage-ratio rankings over the regimens eligible in both, per cell, then the median over cells.
- (c) Part C n per arm for the mixed_thirds population, per regimen in the trial block.

**Verdict:**
- ROBUST: (a) >= 5/6 and (b) median tau >= 0.7.
- FRAGILE: (a) <= 3/6 or (b) < 0.4.
- PARTIAL: otherwise.
- (c) is reported descriptively, with the ratio of new to old n.

**Timing:** run no earlier than 1 h + 2 min after this commit. Code is committed now.
