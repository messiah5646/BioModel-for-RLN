# RESULT — PREREG-SCOREDATE: when can the first scoring look happen? **TARGET-FINISHING**

**Round 399 · 2026-12-19 UTC · branch rounds-70-72 · PREREG commit 311dbd3 (12:30 UTC) · counts read from 13:53 UTC
(1 h 23 min later) · connector only, counts and dates only.**

## Verdict: TARGET-FINISHING, on criterion (a) alone

| pre-registered criterion | threshold | observed | met |
|---|---|---|---|
| (a) frozen trials with primary completion before 2027-07-01 | >= 5 | **18 of 39** | **yes** |
| (b) screenable results-due unreported lupus trials | >= 10 | 137 upper bound x p 0.069 = **9.4** | **no** |

Criterion (a) is met more than threefold, so the decision is **TARGET-FINISHING**: the next prospective batch targets
FINISHING trials rather than new registrations, and the first scoring look gets a dated entry. Criterion (b), computed
exactly as pre-registered (p = 18 frozen of the 261 candidates the committed W3 screens examined), comes out at 9.4 and
does **not** clear 10. A post hoc variant that drops the screens' rule-1 and rule-2b failures from the denominator
(because the s3b query already excludes results-posted trials) gives p 0.119 and 16.3 — stated here as post hoc and not
used for the decision, which rests on (a) alone.

## The number that matters more than either criterion

**7 of the 39 frozen trials are already past their primary completion date, and 0 of the 7 have posted results**
(stamped count call, 13:54:30 UTC). They are overdue by:

| trial | primary completion | months past | status |
|---|---|---|---|
| NCT04643470 (zanubrutinib, LN) | 2024-02-26 | 22 | COMPLETED |
| NCT07044115 (MIL62, LN) | 2025-01-16 | 23 | ACTIVE_NOT_RECRUITING |
| NCT05810948 (efgartigimod, LN) | 2025-07-02 | 17 | COMPLETED |
| NCT05268289 (iptacopan, LN) | 2026-03-19 | 9 | TERMINATED |
| NCT05039840 (SAR441344, SLE) | 2026-09-04 | 3 | COMPLETED |
| NCT06559163 (obexelimab, SLE) | 2026-09-23 | 3 | ACTIVE_NOT_RECRUITING |
| NCT06791772 (CM313, SLE) | 2026-10 | 2 | NOT_YET_RECRUITING (date not updated) |

So completion dates do **not** date the scoring look: three of these are 17–23 months past completion with nothing
posted. The binding constraint on the first look is the **reporting lag**, not the completion date. Part of this is by
construction — W3 screening rule 1 excludes trials that already have results, so the frozen set can only contain
unreported trials — but the three deeply overdue ones were frozen as unreported and have stayed unreported for a year
or more since.

## Dated entry for the first look (what goes in CURRENT_PRIORITIES)

- The W1 weekly already re-checks `AREA[HasResults]` for the frozen set, so the **first look happens automatically**
  whenever any of these 7 posts; no new machinery is needed.
- A further **11 trials** complete between now and 2027-07-01 and **5 more** by 2028-01-01, so 23 of 39 are due by the
  end of 2027. On a 12-month posting lag that is a first scorable handful in **late 2027**; on the lag this set
  actually shows (3 of 7 overdue by 17–23 months) it is **2028**.
- The G1 gate (20 scored trials) and the W3/CAL1 gates (50) cannot cross before **2029** on any reading of these
  numbers. That is the honest statement of where the prospective record stands.

## What changes in the loop

1. The next prospective batch targets finishing trials: the per-cycle slot goes to the 7 past-completion and 11
   due-by-mid-2027 trials (status and `hasResults` re-checks, which are cheap) rather than to diffing the registry for
   newly posted ones, which adds trials that cannot report before 2028.
2. The W1 weekly is **kept weekly, not dropped to monthly** — that branch of the pre-registered decision applies only
   to NO-GATE-BEFORE-2028, and the weekly check is what dates the first look.
3. No forecast, freeze or threshold changed. Nothing in `lumen/` was touched.

## Limitations, as pre-registered

- Registry completion dates are **mutable** and usually move later, so counts (a) are a forecast of reporting, not an
  observation. NCT06791772 illustrates it: its record still says completion 2026-10 while its status reads
  NOT_YET_RECRUITING, which cannot both be current.
- The 137 of s3b is an **upper bound**: Essie cannot filter on "primary endpoint is a responder proportion", and the
  count includes trials with status UNKNOWN whose records have not been verified for years.
- s3b shares the W3 queries' dependence on registry curation of condition, phase and allocation, so its errors are
  correlated with the frozen set's.
- Provenance: **12b-timed (connector provenance)**, never "verifiably pre-registered via fetch.sh"; the standard
  itself rests on a post hoc amendment (round 389). Four stamped rows in
  `connector/CONNECTOR-MANIFEST-scoredate.tsv`; the payload files hold the transcribed field subset
  (nct_id, status, primary_completion_date) and the two counts, not the full search payloads.
- The search payload **does** carry `primary_completion_date` and `overall_status`, so the whole check cost 4 calls
  instead of 39 `get_trial_details` fetches (~195k tokens). That is worth remembering for any future date check.

**Evidence label:** the counts are Established as registry contents on 2026-12-19 (n 39 frozen trials, 4 stamped
calls); every statement about *when* trials will report is a forecast, labelled Hypothetical.

---

## Addendum, round 401 (2026-12-20, reviewer item R-20261220-1): the month-only date convention

The reviewer found that "7 already past primary completion" depends on a convention this file never stated. Twelve of
the 39 completion dates are **month-only** (no day), and the count used in round 399 treats such a date as past only
**after that month ends** — so 2026-10 counted as past on 2026-12-19, while 2026-12 did not. The convention is now
stated here, and `dates_39.tsv` carries a `date_precision` column (`day` or `month`) so anyone can recount either way.

**The eighth trial.** Under the other reading — month-only as the first of the month — the list would be 8, the extra
one being **NCT06859931** (TQB3702, SLE, primary completion 2026-12, status NOT_YET_RECRUITING, last verified
2024-12). It was correctly outside the round-399 count and outside the stamped `AREA[HasResults]true` call on the
overdue set. **At the first weekly on or after 2027-01-01 it joins the overdue list, making the count 8, and must be
included in that weekly's stamped query (which should then list 8 ids).**

Nothing else changes: the "0 of the overdue trials have posted results" statement is unaffected either way, since
NCT06859931 was never counted among those that had. Its status of NOT_YET_RECRUITING against a 2026-12 completion date
cannot both be current, which is exactly the mutability this result already flags; if the date moves, the move is
recorded rather than the count quietly adjusted.
