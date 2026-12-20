# Round 409 (2026-12-20) — the preprint now says the record may never be scorable

**Item:** R-20261220-4, the write-up R-20261220-3 was blocking. No new analysis: every number here is already
committed and audited (rounds 399, 404, 405, 408), so this is reporting, not a test, and needs no fresh 12b clock.
**New value:** the paper stopped promising a scoring date it cannot keep.

## What changed in `docs/PREPRINT-draft-LN-forecasting.md`

1. **New bullet in §3.3, "Whether the record can be scored at all."** Carries the four measured facts: 7 of the 39
   frozen trials are past primary completion with **0 posted** (round 399); **0 of those 7** has a published arm-level
   report of its pre-registered primary endpoint (round 404, 20 candidate articles, all failing the first element);
   **42 of 146 = 0.288** of comparable industry-sponsored trials never posted, labelled **Supported, n 146**, with
   0.455 over all sponsors beside it and the non-industry share of non-postings named (63 of 105); and that the median
   posting lag **could not be measured**, because no reachable API surface returns the results-first-posted date.
   It ends with the conclusion the paper had been avoiding: **no date is given for a first scoring look**, a material
   share of the record may never be scorable from either source, and no decision look in §3.3 should be read as
   scheduled.
2. **Abstract point 4 rewritten.** "Most decision looks are unlikely to be reachable before 2030 at current reporting
   rates" — a projection — is replaced by the measured facts and the same refusal to name a date.
3. **Stale count corrected, 38 → 39.** The frozen total predated W3 batch 2 (round 393); the batch-2 trial
   (NCT07968116, WD-890, the first freeze on the connector path after the proxy block) now has its own bullet.
4. **Sources line** extended with the four scorability experiments and their PREREG/result commits.

## Why the wording matters

The old line projected a date from a reporting-lag model. The new line reports a base rate and declines to project.
That is weaker as a promise and stronger as a claim, which is the right direction for a record whose first scoring
look no longer has a defensible date.

## Not changed

No threshold, freeze, forecast or model. The prospective record's design, power analysis and pass rules are untouched;
only what the paper claims about when and whether it can be read.
