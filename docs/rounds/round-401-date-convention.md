# Round 401 — the convention behind "already overdue", written down (reviewer items R-20261220-1 and -2)

**Date:** 2026-12-20 UTC · **Branch:** rounds-70-72 · **Label:** record correction, no new data, no verdict change.

**New value:** round 399's headline count — 7 frozen trials already past completion with no results — rested on an
unwritten reading of month-only registry dates. Writing the rule down and tagging each date's precision makes that
count reproducible by anyone, and names in advance the trial that joins the list and when.

## What the reviewer found

Twelve of the 39 completion dates in `dates_39.tsv` carry no day. Round 399's count treated a month-only date as past
only **after that month ends**, so 2026-10 counted as past on 2026-12-19 while 2026-12 did not. Read the other way
(month-only = first of the month) the count would be 8, the extra trial being **NCT06859931** (TQB3702, SLE,
completion 2026-12, status NOT_YET_RECRUITING, last verified 2024-12) — which was consistently excluded from both the
count and the stamped `AREA[HasResults]true` call, but named nowhere.

## What was done

1. The convention is now stated in `RESULT-SCOREDATE-2026-12-19.md` (addendum), and `dates_39.tsv` carries a
   `date_precision` column (`day` for 27 trials, `month` for 12), so either reading can be recomputed from the file.
2. **NCT06859931 joins the overdue list at the first weekly on or after 2027-01-01**, making the count 8; that
   weekly's stamped query must list 8 ids. Recorded in the addendum and in CURRENT_PRIORITIES.
3. The queue's own done-line for RT-20261219-1 still read 9.5 for criterion (b) after the round-400 correction; it now
   reads **9.4**, matching the result file and round doc.

## What does not change

The "0 of the overdue trials have posted results" statement holds under either reading, since NCT06859931 was never
counted among those that had. Both 9.4 and 9.5 fail the threshold of 10, and the TARGET-FINISHING decision rested on
criterion (a). No forecast, freeze, gate or label moved.

Worth noting as the mutability this result already flags: NCT06859931's status (NOT_YET_RECRUITING, verified 2024-12)
and its completion date (2026-12) cannot both be current. If that date moves, the **move** gets recorded rather than
the count quietly adjusted.

**Next:** the two reviewer routes of 2026-12-20 — a pre-registered literature look for published results on the
overdue frozen trials, and a pre-registered connector measurement of the actual registry reporting lag, which would
replace round 399's "late 2027, or 2028" guess with a measured median.
