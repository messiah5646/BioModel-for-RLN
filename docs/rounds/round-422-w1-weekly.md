# Round 422 — W1 weekly: 0 of 39 posted, eighth consecutive zero

**Due:** 7 days after 2026-12-14 (round 383). **Run:** 01:24 UTC, 7 connector calls, one stamped row
(`connector/CONNECTOR-MANIFEST-w1-weekly.tsv`, payload md5 d4089048efa847d6272f83a09740db54).
**Provenance:** 12b-timed (connector provenance) — a standing weekly check under an existing PREREG, not a new test.
**New value:** this check is the only thing that dates the first scoring look, and it is the measurement that rounds
399–421 have all been reasoning about rather than observing. It costs 7 calls a week.

## Result: **0 of 39. Nothing has posted, and nothing has changed.**

| query | total |
|---|---|
| the 7 overdue frozen trials, `AND AREA[HasResults]true` | **0** |
| chunk 1 (20 ids), `AND AREA[HasResults]true` | **0** |
| chunk 2 (19 ids), `AND AREA[HasResults]true` | **0** |
| chunk 1, no HasResults filter — findability control | 20 / 20 |
| chunk 2, no HasResults filter — findability control | 19 / 19 |
| lupus phase-2/3 randomised `AND AREA[HasResults]true` — positive control | **135** |

Both findability controls return their full chunk, so the ids are reachable, and the positive control returns 135, so
the filter is working — the same 135 round 405 measured, which is itself a small piece of evidence that the registry's
posted set for this population has not moved in a day. A zero here is therefore a real zero, not a broken query.

**BQ18 (efgartigimod, NCT05810948) fixed harvest: UNAVAILABLE, unchanged since round 329.** No posted results on
ClinicalTrials.gov, and `efgartigimod AND "lupus nephritis"` returns 0 PubMed articles. This trial completed 2025-07
and is now 17 months overdue.

## What this means for the decisions in flight

- **No gate moved and no forecast was scored.** The re-open gates (CAL1 n ≥ 50, O1/O3 n ≥ 50, W1-SLE and REC1 n ≥ 5,
  G1 n ≥ 20, RT-SITE n ≥ 10) all need posted results and all stay unreachable. REC1, W1-SLE and G1 scoring is not
  triggered.
- **Nothing contradicts rounds 415–420.** The record's scorability problem is structural, not a delay that a week will
  resolve, and this week did not resolve it.
- **Counts to keep straight:** 39 frozen trials, 7 past primary completion, 0 posted, 0 published (round 404). Under the
  round-401 month-only convention NCT06859931 joins the overdue list at the first weekly on or after 2027-01-01, at
  which point the stamped query must list 8 ids rather than 7.

## Cadence

**W1 stays WEEKLY** (round 399: the monthly branch applied only to a NO-GATE-BEFORE-2028 verdict, which did not fire).
Next check due **2026-12-28**. W-H04 (NCT07760480) is due 2026-12-22.

*Research and simulation only. Not clinical or drug-development guidance.*
