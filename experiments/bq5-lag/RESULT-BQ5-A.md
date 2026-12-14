# RESULT-BQ5 part A (extraction) and verdict - round 253

Run 2026-12-08 13:55-14:08 UTC (PREREG-BQ5 43ca5a8 12:53:55; fit script b0f80c5 / 464d5f1 before any arm).
Fixed queries: q1 `lupus nephritis randomized complete renal response week 104` (10 hits), q2 `lupus nephritis trial renal response
week 52 week 104` (4 hits; 3 overlap). Abstracts screened; PMC full text read for 34615636, 37607780, 41092316, 38551711.

| Source | Arm (n) | CRR by week | Usable (>= 2 points, same definition) |
|---|---|---|---|
| NOBILITY 34615636 (PMC8762029) | obinutuzumab (63) | wk52 22/63 (35%), wk104 26/63 (41%) | yes |
| NOBILITY | placebo (62) | wk52 14/62 (23%), wk104 14/62 (23%) | yes |
| BLISS-LN 32937045 | belimumab / placebo (224 each) | wk104 30% / 20% only in abstract (wk52 CRR not in abstract; NEJM not open) | no |
| BLISS-LN subgroup 36058429 | belimumab / placebo | PERR wk52 62% / 37%, wk104 53% / 37% (PERR, not CRR) | no (endpoint) |
| TULIP-LN extension 37607780 (PMC) | IR / BR / placebo | wk104 27.3 / 18.6 / 17.8%; wk52 CRR not in this paper | no |
| Secukinumab 41092316 (PMC) | 91 / 91 | wk52 24.2% / 36.3% (wk104 not in core table) | no |
| 37947366 (obinutuzumab, CRR with prednisone <= 7.5) | - | wk76 38% vs 16%, wk104 38% vs 22% | different CRR definition |
Two further searches run this slot (TULIP-LN year 1, AURORA 2) were outside the fixed sources and are NOT used.

**Usable arms: 2 (< 4) -> verdict UNDERPOWERED (pre-registered).** Fit not run (fit_bq5.py needs >= 4 arms with >= 3 points or
>= 6 with 2). arms.tsv holds the 2 arms for later pooling.
Descriptive only: in NOBILITY the placebo (standard-care) arm does not change from week 52 to 104 (23% -> 23%) while the
obinutuzumab arm still rises (35% -> 41%). Under H-11 that pattern is more consistent with a short lag in standard care (already
plateaued by week 52) than with tau ~90 days; it is one trial, two arms.
Data that would make BQ5 runnable: CRR at weeks 24/52/76/104 per arm from trial posted results (BLISS-LN NCT01639339,
NOBILITY NCT02550652, AURORA NCT03021499, TULIP-LN NCT02547922) - shell blocked from CT.gov; connector returns no result values.

Route check (r254, 14:25 UTC): ClinicalTrials connector get_trial_details for NCT02550652 lists outcome definitions (CRR at weeks 24 and 52) and has_results=true but returns no result values; posted-results route stays blocked until CT.gov is reachable from a shell or the PC.
