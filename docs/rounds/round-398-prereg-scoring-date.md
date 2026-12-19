# Round 398 — pre-registering the question "when can the first scoring look happen?" (RT-20261219-1)

**Date:** 2026-12-19 UTC · **Branch:** rounds-70-72 · **Commit:** 311dbd3 · **Label:** pre-registration, no result.

**New value:** the project has grown its frozen prospective set for weeks without ever counting when those trials
report. Gates turn on reporting, not on freezing. This pre-registers the first count that can put a date on the
first scoring look — or show there is none before 2028 — and ties the loop's cadence to the answer.

## Pre-registered (file: `experiments/rt-20261219-1-scoring-date/PREREG-SCOREDATE.md`)

- **s3a:** primary completion date and overall status for the **39** frozen unreported trials, through the Clinical
  Trials connector, one stamped provenance row per call; `search_trials` with `AREA[NCTId](...)` first because it is
  ~20× cheaper than `get_trial_details`, falling back per missing id. Abandoned if dates cannot be read for ≥ 35.
- **s3b:** one `count_total` call with a verbatim committed query for lupus phase-2/3 randomised trials whose primary
  completion has passed and `hasResults` is false — reported as an **upper bound** beside the W3 screen pass
  fraction, never as the product alone.
- **Decision (rule 7):** ≥ 5 frozen trials completing before 2027-07-01, or ≥ 10 screenable results-due trials →
  next batch targets **finishing** trials and the first scoring look gets a dated entry. Neither → record that no
  re-open gate can cross before 2028, drop the W1 weekly to monthly, stop spending slots on batch growth.

## Two corrections made before any data was read

1. **RT-20261218-1's A-branch claim is withdrawn.** It said resuming connector-path freezes makes the re-open gates
   reachable this decade. It does not: gates turn on trials *reporting*, growth is 1–2 trials a cycle, and the
   batch-2 trial (NCT07968116) started in 2026 and cannot report before 2028.
2. **The universe is a union, not a sum.** The reviewer wrote "the 39 W3 + 16 RT-SITE frozen trials". Checked this
   round: `g1-reasoning/trials.txt` holds 38 ids, the two W3 freezes hold 17 + 1, and the 16 RT-SITE trials are a
   **subset**; the union is **39**, committed as `universe_39.txt`. Adding 16 would double-count.

## Limitations stated in advance

Registry completion dates are mutable and usually move later, so every count is a forecast of reporting, not an
observation. A passed completion date does not mean results are posted — NCT05810948 completed 2025-07 and has
posted nothing 17 months later. s3b's query depends on the same registry curation as the W3 queries, so its errors
are correlated with the frozen set's. Everything read is **12b-timed (connector provenance)**, and that standard
itself rests on a post hoc amendment (round 389).

**Next:** run the counts no earlier than 13:31 UTC (the 13:53 slot), then record TARGET-FINISHING or
NO-GATE-BEFORE-2028 and re-rank CURRENT_PRIORITIES accordingly. Round 400 is the next audit, with the Notion sync.
