# Round 228: telling threshold from linear kidney damage needs thousands of patients, not 300

2026-12-08, scheduled run 01:24 UTC. Capability item C11 (rule 9b; the queue was empty and no research item passed the gate:
further gating variants would only refine wording of a verdict already untestable on open data, and open-data tests need downloads).
Tests f400d50 (first), code, result `experiments/c11-shape-power/power_c11_result.json`; commit 4871e31.

## What was built
A power calculator for the gated-delivery re-open condition. Declared assumptions (not fitted): 4 categories of 12-month
proteinuria (0.25/0.75/2/4 g/day; 45/20/20/15% of patients); long-term eGFR slope per patient = category mean + noise SD 4
ml/min/yr; threshold at 0.75 g/day; effect = slope gap between the top and bottom category. Test: does a hinge term at 0.75
add to a linear fit (alpha 0.05)?

## Result (Procedural: simulation on declared assumptions, no data, not pre-registered)
| total n | power, 2 ml/min/yr gap | 4 | 6 |
|---|---|---|---|
| 300 | 0.08 | 0.15 | 0.30 |
| 1,000 | 0.15 | 0.42 | 0.76 |
| 2,000 | 0.23 | 0.69 | 0.97 |
| 4,000 | 0.41 | 0.94 | 1.00 |
Size under linear truth: 0.04-0.05 (the test is honest).

## What changes
Round 219's re-open condition (>= 3 cohorts, n >= 300) was a guess; at n 300 the shape test would miss a real threshold most of
the time. The ledger now notes that about 2,000-4,000 patients with graded proteinuria and long-term eGFR are needed. Labelled
Procedural and not pre-registered (rule 9b); no slot change.

## Next
No [todo] items. W1 weekly due 2026-12-14. Round 230 is the next audit.
