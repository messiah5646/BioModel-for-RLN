# PREREG-LAG: measure the registry reporting lag instead of guessing it

**Item.** Reviewer route RT-20261220-2 (claude/REVIEW-2026-12-20.md), round 403, 2026-12-20 UTC, branch rounds-70-72.
**This run commits and pushes this file and ENDS (rule 12b).** The counts are read in a LATER run, no earlier than one
hour after this push.

**New value:** round 399's "a first scorable handful in late 2027, or 2028" rests on **three** overdue trials. The
whole prospective design — 39 frozen forecasts waiting on registry postings — stands or falls on how long that posting
actually takes in this disease area, and the project has never measured it. This measures it on the trials that did
post, and reports beside it the fraction that did not.

## 1. Decision this can change (rule 7)

- **DESIGN-SOUND:** median lag ≤ 12 months **and** the unposted-at-24-months fraction is below 0.33 → the 23 frozen
  trials due by end-2027 support a credible 2028–2029 look, and the prospective line stays as built.
- **DESIGN-UNSOUND:** median lag > 18 months **or** the unposted-at-24-months fraction is 0.33 or more → the
  prospective design is unsound as built; publication-sourced scoring (RT-20261220-1 / PREREG-PUBLOOK) becomes the
  **primary** path rather than the secondary one, and the preprint's prospective section says so.
- **MIDDLE (median 12–18 months with a low unposted fraction):** recorded as such; the line stays open and the first
  look is dated from the measured median rather than from a guess. Declared now so the middle is not read after the
  fact as whichever branch suits.
- No forecast, freeze or threshold changes either way.

## 2. Procedure (Clinical Trials connector only, dates and counts only)

**s2a — the posted set.** `search_trials` with `advanced_query`, verbatim and committed here:

```
AREA[ConditionSearch]lupus AND AREA[Phase](PHASE2 OR PHASE3) AND AREA[DesignAllocation]RANDOMIZED AND AREA[HasResults]true
```

paged to exhaustion with `page_size` 100 and `count_total`, one `stamp_connector.py` row per call. For each returned
study, read **primary completion date** and **results-first-posted date**. If the search payload does not carry the
results-first-posted date, fall back to `get_trial_details` on a **pre-declared random sample of 30** of the returned
ids (seed 20261220, ids sorted, `random.sample`), and report the lag on that sample, saying so — a full per-trial
fetch of the whole set is not affordable.

**s2b — the unposted-at-24-months fraction.** Two `count_total` calls with the same condition/phase/allocation filters
and `AREA[PrimaryCompletionDate]RANGE[MIN,2024-12-20]`: one with `AREA[HasResults]true`, one with
`AREA[HasResults]false`. The fraction is `false / (true + false)`: of trials whose primary completion was at least
24 months ago, the share still showing no posted results.

**Statistics, fixed now:** lag in months = (results-first-posted − primary completion) / 30.44, reported as **median
and 75th percentile** over the trials with both dates; month-only dates are read as the **last day of that month**
(round 401's convention, applied to both ends); a negative lag (results posted before the recorded completion date) is
reported, not dropped, and counted separately. Minimum 20 trials with both dates, else the check is **UNDERPOWERED**
and no branch is taken.

## 3. Stated in advance

- **The central bias:** the lag is measured on trials that posted, which is exactly the posting-selected subset. The
  median is therefore a **lower bound** on the lag a frozen forecast faces, and the unposted-at-24-months fraction
  must be printed beside it. **The median is never reported alone.**
- Both dates are registry-entered and mutable; a sponsor can revise a completion date after posting results, which
  would shrink an apparent lag.
- Condition/phase/allocation curation errors are correlated with those in the W3 queries, so this is not an
  independent check of the frozen set's composition.
- The posted set is historical and includes trials from before current reporting rules, so it mixes reporting regimes;
  no adjustment for that is made, and it is not used to claim a trend.
- Provenance: **12b-timed (connector provenance)**, never "verifiably pre-registered via fetch.sh".
- This reads **no outcome value** — only two dates and two counts per trial.

**Run no earlier than one hour after this file's commit.**
