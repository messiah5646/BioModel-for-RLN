# Rounds 402–403 — pre-registering the two questions that decide the prospective line

**Date:** 2026-12-20 UTC · **Branch:** rounds-70-72 · **Commits:** fe0ce79 (PUBLOOK), this round (LAG) ·
**Label:** pre-registration, no results.

Round 399 found that registry posting, not trial completion, is what gates every scoring look in this project. Two
reviewer routes follow directly, and both are now pre-registered before any data is read.

## Round 402 — PREREG-PUBLOOK: are the overdue results already published?

Seven frozen trials are past primary completion with nothing posted; three are 17–23 months late. Nobody has asked
whether those results exist in the literature. The look is PubMed and bioRxiv only, three fixed query forms per trial,
every query stamped, **counts and citations only** — no result value transcribed, no Brier score.

"Extractable published primary endpoint" requires all four of: a report of that trial; the **pre-registered** primary
endpoint at the registered visit; arm-level counts (or a proportion with its denominator); and the control arm the
frozen forecast was made against. Congress abstracts count only if all of those are in the abstract itself.

**Decision:** ≥ 3 extractable → a secondary, separately labelled publication-sourced scoring path and a first G1 look
in **January 2027**; ≤ 2 → "no look before 2028" confirmed from a second source and the preprint says so.

Declared in advance: positive trials publish sooner, so such a look is reported on its own with the count of
unpublished overdue trials beside it, never pooled with registry-sourced scoring; no hits means "no hit for the
committed queries", not "not published"; and since the model has read the literature up to its training cutoff, any
trial published **before** its freeze date is dropped from a G1 look rather than scored.

## Round 403 — PREREG-LAG: how long does posting actually take?

Round 399's "late 2027, or 2028" rests on three trials. This measures the median and 75th-percentile lag between
primary completion and results-first-posted across lupus phase-2/3 randomised trials that **did** post, plus the
fraction of trials completed ≥ 24 months ago that still show nothing.

**Decision:** median ≤ 12 months and unposted fraction < 0.33 → the design stands as built; median > 18 months or
unposted ≥ 0.33 → the prospective design is unsound as built and publication-sourced scoring becomes the **primary**
path. The middle case (12–18 months, low unposted fraction) is declared **now**, so it cannot later be read as
whichever branch suits.

The honest limitation is stated up front: a lag measured on trials that posted is measured on the posting-selected
subset, so the median is a **lower bound** and is never reported without the unposted fraction beside it. Below 20
trials with both dates the check is UNDERPOWERED and no branch is taken.

**Next:** run PUBLOOK and LAG in later slots, each a clear hour after its pre-registration; next audit r405.
