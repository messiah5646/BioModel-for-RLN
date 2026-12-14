# RESULT-BQ21 (round 344, 2026-12-10 10:53 UTC): A ROBUST-NEUTRAL; B S1R-CONFIRMED, but S1 also responds untreated

New value: fixes the r340 confound (pool size held: d_Pl x m and f_l x m) and adds the untreated-arm check.
Hypothetical (simulation; Count: 64 sets). Foreground run 10:53:31 (PREREG a1dec8a at 09:24:04; disclosure 38915eb changed no rule).
Control: m = 1 reproduces BQ19's best classes exactly (plasma 3 linear, clearance 3 threshold). PASS.

**Part A (classes at matched 50% antibody fall):**

| m | best sustained class | margin cells (>= 10%) | verdict | rows reaching target: cd19 / plasma / clearance / act-block |
|---|---|---|---|---|
| 1 | plasma 3, clearance 3 | 4/6 | CLASS-NEUTRAL | 8 / 384 / 384 / 0 |
| 3 | clearance 6/6 | 3/6 | CLASS-NEUTRAL | 84 / 384 / 384 / 24 |
| 10 | clearance 6/6 | 3/6 | CLASS-NEUTRAL | 324 / 384 / 384 / 210 |

- Verdict **ROBUST-NEUTRAL**: the r339 amendment is DROPPED. With the pool held, antibody clearance is best in every cell, but by
  less than 10% in half of them, so the pre-registered margin rule is not met. Direction noted, no class named.
- Untreated arm: median SOC damage falls with m (S1 0.048 -> 0.032 -> 0.021; S5 0.073 -> 0.051 -> 0.037; S4 ~0.23 -> 0.21).

**Part B (S1 type; pre-seen via r286 sens_fl, a confirmation):** cd19@80 responder share 1.00 at m = 3 and 10 in both forms ->
**S1R-CONFIRMED**. But the new untreated-arm check shows S1 SOC responder share 0.34 (m = 1) -> 0.94-0.95 (m = 3) -> 1.00 (m = 10).

- Correction to S1R's reading (r286): with faster plasma-cell turnover, S1 is not "CD19-responsive refractory disease"; it
  responds to standard care alone. The S1 reservoir type exists only under long-lived plasma cells, and then it is refractory to
  everything except plasma-cell or antibody-directed regimens. The r293 lesson (always check the untreated arm) applied here.
- Decisions: r334 entry stands (no class named) at m = 1, 3, 10. The S1R wording "S1 becomes CD19-responsive" is replaced by
  "S1 disappears as a refractory type under fast plasma-cell turnover (responds to SOC 0.94)". Hypothetical.
