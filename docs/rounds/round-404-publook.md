# Round 404 (2026-12-20) — PUBLOOK: the overdue frozen trials have no published results either

**Item:** RT-20261220-1 (reviewer route), pre-registered at round 402 (commit fe0ce79, 12:55:37 UTC), run 14:23–14:29 UTC.
**New value:** every scoring plan in this project assumed results arrive through ClinicalTrials.gov. This is the first
check of whether they arrive through the literature instead. Counts and citations only; no forecast read or scored.

## Verdict: CONFIRMED-NO-LOOK (0 of 7, threshold for the other branch was ≥ 3)

None of the 7 overdue frozen trials (NCT04643470, NCT05039840, NCT05268289, NCT05810948, NCT06559163, NCT06791772,
NCT07044115) has a published report of its pre-registered primary endpoint with arm-level numbers. Fourteen PubMed
searches returned 20 candidate articles; all 20 were fetched and all 20 fail element (a) — none reports the frozen
trial. Eleven reviews, four case reports, one editorial, one genetic-association study, one preclinical paper, and two
RCT reports of *different* trials of the same drug (obexelimab NCT02867098 in healthy volunteers; CM313 NCT05465707).

Round 399's "no gate can cross before 2028" now rests on two independent sources instead of registry behaviour alone.
No threshold, forecast or scoring rule changed.

## Deviation, disclosed

Step 3 of the PREREG (a preprint keyword search) **could not be executed**: the bioRxiv/medRxiv connector's
`search_preprints` accepts only a subject category and a date range — there is no keyword, author or full-text
search, and the other bioRxiv tools are no better. The step was skipped rather than replaced mid-run. It could only
have added hits, so 0 is an upper bound and the ≤ 2 branch cannot be overturned by it. Standing constraint added to
the queue: no PREREG may pre-register a preprint keyword search through this connector.

## Worth keeping

"A result is publicly known" and "a result can be scored" are different things. NCT06559163's topline is public —
a Zenas press release says SunStone missed its primary BICLA endpoint — and it still fails every element of the
extractability test, because a press release carries no arm-level numbers. Known-but-unscorable results do not shorten
the wait.

## Artefacts

`experiments/rt-20261220-1-published-results/`: `RESULT-PUBLOOK-2026-12-20.md`, `publook_7.tsv`,
`connector/CONNECTOR-MANIFEST-publook.tsv` (3 stamped rows covering 18 calls), three condensed payload transcriptions.
Label: 12b-timed (connector provenance).

## Next

PREREG-LAG (round 403) — its clock cleared at 13:56:31 UTC and it is now the more informative of the two routes,
because it can move publication-sourced scoring from secondary to primary. Round 405 is an audit round (Notion sync).
