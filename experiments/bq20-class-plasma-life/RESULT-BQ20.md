# RESULT-BQ20 (round 339, 2026-12-10 08:23 UTC): CONDITIONAL

New value: tests BQ19's class-neutrality under the shorter plasma-cell life that external data favours.
Hypothetical (simulation; Count: 64 sets x 6 cells per m). Foreground run 08:23:36 (PREREG 30e72bd at 06:54:19; 1 h 29 min).

| m (d_Pl x) | verdict | best sustained class | margin cells | rows reaching 50% fall: cd19 / plasma / clearance / act-block |
|---|---|---|---|---|
| 1 (BQ19) | CLASS-NEUTRAL | plasma 3 (linear), clearance 3 (threshold) | 4/6 | 8 / 384 / 384 / 0 |
| 3 | CLASS-MATTERS (antibody clearance) | clearance 6/6 | 4/6 | 44 / 384 / 384 / 12 |
| 10 | CLASS-MATTERS (antibody clearance) | clearance 6/6 | 5/6 | 158 / 384 / 384 / 110 |

Sustained median damage ratio, clearance vs plasma (m = 3): S1 0.57 vs 0.60 (lin), 0.48 vs 0.58 (thr); S5 0.58 vs 0.66,
0.47 vs 0.62; S4 0.95 vs 0.96, 0.58 vs 0.70. At m = 10 CD19 enters 3 cells (S4 x2, S5 linear) and never wins.
Week-52 response is equal (1.00) in S1/S5 for both classes at both m; the gap is 2-year damage.

- Overall (pre-registered): **CONDITIONAL**. With short-lived plasma cells, sustained antibody clearance is the best class in
  every cell, under both damage forms; with long-lived plasma cells (default LUMEN) no class wins.
- Reading: when plasma cells turn over quickly, killing them buys little extra (they are replaced from B cells), while removing
  antibody directly still works. The damage-form dependence seen at m = 1 disappears.
- Action (per PREREG): the r334 rule 8 entry is amended: LUMEN names "sustained antibody lowering"; if plasma cells are
  short-lived (d_Pl x >= 3, favoured by PMID 43072371, Emerging), it names sustained antibody clearance (e.g. FcRn-type) as the
  leading class. Hypothetical. Keeps BQ18 (efgartigimod LN RCT, NCT05810948) the most relevant patient check.
- Caveat: d_Pl was multiplied without re-equilibrating the initial state (same as S1R); not tested here.

**Audit r340: SUSPENDED (confounded).** d_Pl x m without f_l x m shrinks the plasma-cell pool to 1/m and starts it out of balance; this is not "shorter-lived, same pool". Verdict provisional until BQ21 re-runs with f_l x m.
