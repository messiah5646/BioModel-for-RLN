# PREREG-SCOREDATE: when can the first G1 / W3 scoring look happen?

**Item.** Reviewer route RT-20261219-1 (claude/REVIEW-2026-12-19.md), round 398, 2026-12-19 UTC,
branch rounds-70-72. **This run commits and pushes this file and ENDS (rule 12b).** The counts are read in a LATER
run, no earlier than one hour after this push.

**New value:** every prospective freeze in this project is scored only when its trials REPORT, and the project has
never counted when that happens. Rounds 383-396 grew the frozen set by 1-2 trials a cycle on the implicit assumption
that growth brings the re-open gates closer; the reviewer's correction is that gates turn on reporting, not on
freezing. This is the first check that puts a date (or shows there is none before 2028) on the first scoring look,
and it decides whether further slots go to new trials or to finishing ones. Counts only; no forecast, no model run.

**Reviewer correction carried into the record.** RT-20261218-1's A-branch said that resuming connector-path freezes
makes the re-open gates (CAL1 50, O1/O3 50, W1-SLE and REC1 5, G1 20, RT-SITE 10) "reachable before 2030". That was
WRONG: the diff-sourced batch-2 trial (NCT07968116) started in 2026 and cannot report before 2028, and 1-2 trials a
cycle cannot fill a gate of 20 or 50 reporting trials. The claim is withdrawn here, before the counts are read.

## 1. Decision this can change (rule 7)

- **TARGET-FINISHING:** if >= 5 of the frozen trials have a primary completion date before 2027-07-01, **or** >= 10
  results-due-unreported lupus trials are screenable (s3b), then the next prospective batch targets FINISHING trials
  instead of new registrations, and the first scoring look is given a dated entry in CURRENT_PRIORITIES.
- **NO-GATE-BEFORE-2028:** if neither threshold is met, the record states that no re-open gate can cross before 2028,
  the W1 weekly drops to monthly, and slots stop being spent on growing the frozen set.
- Either way the thresholds of PREREG-G1 s8, PREREG-W3 and PREREG-RT-SITE are untouched; this fixes cadence and
  target, not any verdict.

## 2. Universe (fixed before the counts are read)

`experiments/rt-20261219-1-scoring-date/universe_39.txt`, committed with this file: **39 NCT ids**, the union of
`experiments/g1-reasoning/trials.txt` (38 frozen unreported trials) and the two W3 freezes
(`frozen_W3_batch1_2026-11-28.json` 17, `frozen_W3_batch2_2026-12-18.json` 1). The 16 RT-SITE trials
(`frozen_RT_SITE_2026-12-11.json`) are a subset of those 39, verified in this round; the reviewer's phrase
"the 39 W3 + 16 RT-SITE" would double-count, so the universe is the union, not the sum.

## 3. Procedure (connector only, counts and dates only)

**s3a — completion dates of the 39.** Read `primaryCompletionDate` (and `overallStatus`) for every id in
universe_39.txt through the Clinical Trials connector, with one `scripts/provenance/stamp_connector.py` row per
call (round 389 standard). Preferred path: `search_trials` with `advanced_query` `AREA[NCTId](NCT... OR NCT...)`
in chunks, because the search payload is ~20x cheaper than `get_trial_details`. If that payload does not carry a
primary completion date, fall back to `get_trial_details` for the ids it is missing for, in slot-sized chunks, and
disclose the cost. **Stopping rule:** if the dates cannot be read for >= 35 of the 39, the check is abandoned and
recorded as incomplete rather than reported on a partial universe.
Output: `dates_39.tsv` (nct, overall_status, primary_completion_date, source_call) and a count of dates before
2027-07-01, before 2028-01-01, and later or missing.

**s3b — results-due unreported lupus trials.** One `search_trials` call with `count_total`, verbatim query committed
here:

```
AREA[ConditionSearch]lupus AND AREA[Phase](PHASE2 OR PHASE3) AND AREA[DesignAllocation]RANDOMIZED AND AREA[PrimaryCompletionDate]RANGE[MIN,2026-06-30] AND AREA[HasResults]false
```

That total is an **upper bound**: Essie cannot filter on "primary endpoint is a responder proportion", so the count
includes trials that W3 screening rule 7 would reject. The screenable number is reported as
`total x p`, where `p` is the pass fraction of the committed W3 screens (batch 1 and batch 2, fixed before the count
is read: 18 frozen of the candidates those screens examined), and both numbers are reported, never only the product.

## 4. What is NOT done here

No trial's results, topline or publications are read; no forecast is made, changed or scored; no freeze is written or
edited; the model is not run. If a trial in the universe is found to have posted results, that fact is recorded and
the scoring itself still waits for a W1 weekly run under PREREG-W1.

## 5. Stated limitations (before the data)

- Registry completion dates are **mutable**: sponsors move them, usually later. Every count from s3a is a forecast of
  reporting, not an observation, and must be labelled so.
- A posted primary completion date does not mean results are posted; US law allows 12 months, and this project has
  already seen a completed trial (NCT05810948, completed 2025-07) with no posted results 17 months later.
- s3b's query depends on registry curation of condition, phase and allocation, the same fields the W3 queries use, so
  its errors are correlated with the frozen set's.
- Connector provenance labels apply: anything read here is **12b-timed (connector provenance)**, never "verifiably
  pre-registered via fetch.sh", and the provenance standard itself rests on a post hoc amendment (round 389).

**Run no earlier than one hour after this file's commit.**
