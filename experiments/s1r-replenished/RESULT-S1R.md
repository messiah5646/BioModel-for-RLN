# RESULT-S1R (round 286): a short-lived plasma-cell pool removes LUMEN's reservoir type

**Timing:** PREREG and script 0067d21 were committed at 05:24:38 UTC; the run was at 06:26:47 UTC (1 h + 2 min rule). The run took about 6 s, using 4 workers and 2 regimens.

**Control:** at m = 1, S1 reproduces bq2_result.json exactly (cd19_depletion@80 0.4375, plasma_targeting@80 1.0, in both damage forms). PASS.

| d_Pl multiplier m | S1: anti-CD19 | S1: plasma-cell | Rescue gap at u 0.15, f 0.26 |
|---|---|---|---|
| 1 (current LUMEN) | 0.44 | 1.00 | +0.19 |
| 3 | 1.00 | 1.00 | +0.07 |
| 10 | 1.00 | 1.00 | +0.07 |
| 30 | 1.00 | 1.00 | +0.07 |

The same holds in both damage forms, with 64/64 sets each. The remaining +0.07 comes from S5 (anti-CD19 0.89 vs plasma-cell 1.00).

**Verdict (pre-registered rule): RECONCILES.** At m = 3, the gap (+0.07) is at or below BQ8's point estimate (+0.12), in both forms.

**What it means (Hypothetical, simulation):**
- LUMEN's S1 refractory type exists only because the model assumes long-lived plasma cells.
- Make them live just 3 times shorter, still fed by B cells as 43072371 reports, and every S1 parameter set responds to anti-CD19 depletion. The reservoir type disappears.
- The plasma-cell lever then shrinks to +0.07, which sits inside BQ8's interval (-0.11 to +0.35) and slightly below its point estimate.
- It is a threshold effect: between m = 1 and m = 3, the type switches from 44% to 100% CD19-responsive. The exact location is untested, because the grid was coarse by design.

**Decision changed (per PREREG):**
- BQ2's plasma-cell regimens lose their S1-specific rank. They are re-ranked as "no advantage over CD19 depletion when the reservoir is replenished", leaving a residual S5-only advantage of about 0.11 in rate.
- BQ2 sensitivity tables carry "S1 replenished" as a row (Hypothetical).
- Refractoriness to B-cell depletion in LUMEN then rests on S2 (damage), S4 (kidney-locked) and partly S5 (severity), not on S1.
- Follow-up, which needs its own decision line: whether the S1 type should be removed from the default typing.

**Post hoc sensitivity (declared deviation, sens_fl.py):**
- In the pre-registered run, multiplying d_Pl by m with f_l unchanged also shrinks the long-lived pool's steady state by a factor of m. The pool's lifespan and its size were therefore changed together.
- Re-run with f_l also multiplied by m, so the pool size is unchanged and only turnover changes (checked: f_l = d_Pl = 0.0057 at m = 3).
- The result is identical: S1 anti-CD19 response is 0.44 at m = 1 and 1.00 at m = 3, 10 and 30, in both forms, 64/64 sets.
- So the result is driven by turnover (lifespan), not by pool size.
- For scale: the core's d_Pl = 0.0019/day is a half-life of about 1 year; m = 3 is about 4 months.
\n**Audit r290:** BQ8's CI (-0.11 to +0.35) contains both the current (+0.19) and the replenished (+0.07) gap, so BQ8 does not discriminate between them. The S1-rank decision rests mainly on 43072371 (Emerging) and r287's fragility result. It stays Hypothetical, conditional on replication.\n
**Audit r340 note:** this run multiplied d_Pl without f_l, so the plasma-cell pool shrinks to 1/m (not only shorter-lived). RECONCILES is provisional until BQ21 re-runs with f_l x m.

**Round 342 correction:** r286 had already run the pool-held check post hoc (sens_fl.json: cd19 1.00 at m = 3-30); RECONCILES survives the r340 confound. The r340 "provisional" note is withdrawn.

**Round 344 (BQ21) note:** with the pool held, S1 also responds to standard care alone (0.94 at m = 3, 1.00 at m = 10). Reading corrected: S1 disappears as a refractory type under fast turnover, rather than "becomes CD19-responsive".
