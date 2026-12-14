# Round 219: open LN cohorts cannot tell threshold from linear kidney damage (yet)

2026-12-07, scheduled run 16:24 UTC. Queue item RT-20261207-2 (from G6, round 218). Protocol committed before search (8d1211e);
result `experiments/g7-damage-shape-count/COUNT-RESULT.md` (68e875d).

## Decision at stake
G6 showed gated delivery is worth it only if LN damage accrues above an activity threshold. Can open published cohorts
tell threshold from linear damage? Rule: >= 3 cohorts with >= 4 proteinuria categories, total n >= 300 -> PREREG a shape test.

## Result (Count: papers and cohorts)
- 4 fixed PubMed queries, 16 unique PMIDs, 13 of them LN outcome cohorts (n 29-401).
- Eligible on abstract: **0**. Best case after full text: **1** cohort (AMP LN longitudinal, n = 172, PMID 42047336,
  doi:10.1002/acr.80070), which reports graded 12-month proteinuria vs eGFR loss.
- Rule NOT MET. Open LN cohorts report proteinuria as binary cut-offs (0.5-0.9 g/day at 6-12 months), which
  cannot separate a threshold from a slope.

## Decision changed
Gated delivery stays **UN-PARKED but untestable on open data**. Ledger re-open condition: a new open data type with graded
proteinuria vs long-term eGFR (>= 3 cohorts, n >= 300). No slot change. No follow-up item passes the decision gate now.

## Evidence labels
- "Published open LN cohorts mostly report binary proteinuria cut-offs": **Supported** (n = 13 cohorts screened; limited
  search, 4 queries).
- Damage form in human LN: **untested**.

## Sources (via PubMed)
42047336 doi:10.1002/acr.80070; 34983697 doi:10.1186/s42358-021-00232-1; 36078950 doi:10.3390/jcm11175017;
42856815 doi:10.3389/fneph.2026.1945616; 36506236 doi:10.1016/j.ekir.2022.09.012; 25757867 doi:10.1136/annrheumdis-2014-206897;
15593207 doi:10.1002/art.20666; others in COUNT-RESULT.md.
