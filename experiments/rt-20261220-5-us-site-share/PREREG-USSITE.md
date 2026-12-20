# PREREG-USSITE: are the frozen batches merely slow, or structurally unlikely to report?

**Item.** R-20261220-5 (PRIORITY), round 413, 2026-12-20 UTC, branch rounds-70-72.
**This run commits and pushes this file and ENDS (rule 12b).** Counts read no earlier than one hour after this push.

**New value (rule 9c).** Round 412 found that an industry lead sponsor plus at least one US trial site predicts an
86% posting rate, against 71% for industry alone. It did **not** look at the 39 frozen trials. Their drug names
suggest several of the overdue ones are run wholly outside the United States, but that is a guess from titles and
sponsors, and the project has written enough this week about not asserting patterns it has not counted. This counts
it. Nothing else in the project tells us whether the existing prospective record sits on the right or the wrong side
of the only feature found to predict reporting.

## 1. Decision this can change (rule 7)

How the preprint and the status files describe batches 1–2: **pending** (slow, will probably report) versus
**structurally unlikely to report**. Those are different claims and currently the stronger one is unsupported.

- **STRUCTURAL:** fewer than **60%** of the 39 frozen trials have at least one US site → batches 1–2 are described as
  structurally unlikely to report in full, not as pending. The preprint's §3.3 bullet says so, and the W3 screen
  amendment (R-20261220-6) is framed as a change of population rather than a refinement.
- **SLOW:** **80% or more** have a US site → the record sits on the favourable side of the feature, round 412's 0.861
  base rate applies to it roughly as it stands, and "pending" is the honest word.
- **MIXED (60–80%, declared now):** reported as such, with the US-site share printed beside the 0.861 rate wherever
  that rate is used, and no single word applied to the whole record.

Thresholds fixed now, before any count. The 60/80 split is set so that the two branches say genuinely different
things: at 60% a majority still reports, at 80% the record is close to the screened population's composition.

## 2. Procedure (Clinical Trials connector only, counts only)

The 39 ids are the committed `experiments/rt-20261219-1-scoring-date/universe_39.txt` (md5 recorded in the result).

**Primary — two stamped `search_trials` calls per chunk of at most 20 ids**, the chunks taken in the file's committed
order, each call of the form:

```
AREA[NCTId](NCT... OR NCT... OR ...) AND AREA[LocationCountry]"United States"
```

plus the same chunk query **without** the country clause, as a positive control that every id in the chunk is
findable. US-site count = the first total; the control must return the full chunk size, and any shortfall is reported
per id rather than silently absorbed.

**Secondary, reported beside it:** the same two calls restricted to the 7 overdue ids
(NCT04643470, NCT05039840, NCT05268289, NCT05810948, NCT06559163, NCT06791772, NCT07044115), which is the subset the
corollary is actually about.

**If `AREA[LocationCountry]` does not combine with `AREA[NCTId]` in one query** — it has not been tried in this
combination — the run reports that, then falls back to the committed per-trial cards in
`experiments/g1-reasoning/cards/`, which carry location text for 36 of the 39. That fallback is **disclosed as a
2026-12-04 snapshot, not a live read**, and covers 36 of 39, so its denominator is stated as 36 and the three
uncovered ids are named. No third method is invented mid-run.

## 3. Stated in advance

- **A US site is a proxy for a legal obligation, not a guarantee of one.** FDAAA applicability turns on drug/device
  status, trial phase and whether the trial is an applicable clinical trial, not merely on geography. A trial with a
  US site may be exempt; a trial without one may post voluntarily. The count measures the proxy round 412 measured,
  so the two are comparable — not the obligation itself.
- **Direction of the likely answer is already visible**, so the thresholds matter more than usual. Three of the seven
  overdue trials are Chinese-sponsored studies whose titles name Chinese patient populations. If the count lands
  where that suggests, the pre-registered word is STRUCTURAL and it must be used, including in the preprint, even
  though it is the less flattering description of the project's own record.
- Location lists are registry-entered and mutable, and a site listed is not a site that enrolled.
- This changes no forecast, freeze or threshold. It changes one word in how the record is described, and the framing
  of a screen amendment.
- Provenance: **12b-timed (connector provenance)**. Counts only; no outcome value is read.

**Run no earlier than one hour after this file's commit.**
