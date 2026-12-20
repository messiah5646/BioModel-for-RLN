# RESULT-LAG (round 405, 2026-12-20): DESIGN-UNSOUND on one limb; the median lag is NOT OBTAINABLE

**Pre-registration:** `PREREG-LAG.md`, commit 511755e, pushed 2026-12-20 12:56:31 UTC.
**Run:** 2026-12-20 14:49–14:54 UTC, **1 h 53 min** after the PREREG commit (rule 12b satisfied).
**Provenance:** 12b-timed (connector provenance). 4 calls, 3 stamped rows, `connector/CONNECTOR-MANIFEST-lag.tsv`.
**New value:** the first measurement of how long lupus trial results actually take to appear in the registry, against
which the whole 39-trial prospective design was built without ever being checked.

## 1. Verdict

**DESIGN-UNSOUND**, reached on the unposted-fraction limb alone.

Of lupus phase-2/3 randomised trials whose primary completion was **at least 24 months ago** (on or before
2024-12-20): **126 have posted results and 105 have not — an unposted-at-24-months fraction of 105/231 = 0.455.**
The pre-registered rule is "median > 18 months **or** the unposted fraction ≥ 0.33 → DESIGN-UNSOUND". 0.455 clears
that threshold by a wide margin, so the branch is taken on this limb whatever the median would have been.

**Nearly half of the trials in this field that finished two or more years ago have never posted a result.**

## 2. What could NOT be measured, and why (deviation, disclosed)

**s2a — the median and 75th-percentile lag — is not executable through any connector surface.** The Clinical Trials
connector's `search_trials` payload carries `primary_completion_date` but **no results-first-posted date**, and a
probe on one trial (NCT03978520, `get_trial_details`) shows that per-trial payload has no such field either: it
returns `has_results`, `start_date`, `primary_completion_date`, `completion_date` and the full results tables, but
never the date the results were posted.

The PREREG's pre-declared fallback — `get_trial_details` on a random sample of 30 — was premised on that field being
present per trial. It is not, so the fallback cannot supply the missing date. Paging the 135-trial posted set was
abandoned after the first call rather than spending ~30 calls to collect a field that is not there.

Consequence, recorded as pre-registered: **0 trials have both dates, so the lag statistics are UNDERPOWERED** (the
minimum was 20) and no median or 75th percentile is reported. The verdict rests only on s2b.

This is now a **standing connector constraint**, beside the round-404 bioRxiv finding: *no PREREG may pre-register a
measurement that needs the registry's results-first-posted date.* It joins the registry first-posted date (round 387)
as a field no connector path returns.

## 3. Reading this honestly

- The threshold was crossed on a count, not on a lag. "Nearly half never post" is a stronger and simpler fact than any
  median would have been, but it is a **different** fact: it says nothing about how long the other half took.
- The 0.455 fraction is **not** the probability that a given frozen trial never posts. The denominator is a historical
  set spanning several reporting regimes, includes small investigator-initiated trials with weak reporting
  obligations (the first unposted id returned is a 10-patient single-centre study whose status has read UNKNOWN since
  2022), and the 39 frozen trials are mostly sponsor-run phase-2 trials, which post more reliably. The true figure
  for the frozen set is probably lower. It is not estimated here, and nothing in this result licenses a number for it.
- The curation of condition, phase and allocation is the same as in the W3 queries, so this is not an independent
  check of the frozen set's composition.
- Both dates behind the filter are registry-entered and mutable.

## 4. Consequence — and the thing that makes it awkward

By the pre-registered rule, **publication-sourced scoring becomes the primary path** rather than the secondary one.

Round 404, run two hours earlier, found that path **empty for this set**: 0 of the 7 overdue frozen trials has a
published arm-level report of its pre-registered primary endpoint. So the two 2026-12-20 routes together say:

> The registry path is unsound as built — nearly half of comparable trials never post — and the path pre-registered
> to replace it currently delivers nothing for the frozen set.

That is not a path forward; it is a measurement of how much of the prospective record may never be scorable at all.
The honest version in the preprint is that the prospective line is weaker than the project has been writing it:
not "the first look is 2028", but "a material share of the 39 frozen forecasts may never be scorable from either
source, and the share is not yet estimated."

## 5. What follows

1. The preprint's prospective section is rewritten to state the unposted fraction beside the first-look date.
   Queued as a reviewer-facing item; nothing in the model, the freezes or the thresholds changes.
2. Worth doing next, and cheap: estimate the unposted fraction **restricted to sponsor-run phase-2 trials of the kind
   the W3 screen admits**, which is the denominator the frozen set actually sits in. Two more `count_total` calls with
   a lead-sponsor-class filter would do it. That number, not 0.455, is the one the preprint should carry.
3. W1 stays weekly. The 2026-12-21 weekly and the BQ18 efgartigimod harvest are unchanged.
