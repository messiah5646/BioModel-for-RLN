# Round 406 (2026-12-20) — audit of rounds 401–405: PASS with two corrections

Audit rounds are those ending in 0 or 5; this one carries number 406 because round 405 went to the LAG run
(recorded in `docs/rounds/round-405-lag.md`). Scope: rounds 401, 402, 403, 404, 405 — commits 1daef71, fe0ce79,
511755e, 0c937a7, a1efe81. Every check re-derived from committed files, not from the round docs' prose.

| # | Check | Result |
|---|---|---|
| A1 | Rule 12b timing on both runs | **PASS, one correction.** PUBLOOK: PREREG fe0ce79 at 12:55:36 UTC, run started 14:23 → 1 h 27 min, as claimed. LAG: PREREG 511755e at 12:56:29 UTC, run started 14:49 → **1 h 52 min**, written as 1 h 53 min. Both well clear of the hour. |
| A2 | Connector manifests | **PASS.** All 6 rows across the two manifests match their payload's md5 and byte count exactly, and every row has `call_utc` < `stamp_utc`. |
| A3 | Round 404's counts re-derive | **PASS, one correction.** `publook_7.tsv` holds 7 rows, all `extractable = no`. The two search payloads yield exactly 20 unique candidate pmids, and the metadata file holds exactly those 20 with none missing, none extra, and none left unassessed. **Correction:** the article tally was written as twelve reviews and five case reports; re-derived it is **eleven reviews, four case reports, one editorial, one genetic-association study (PMID 41233983), one preclinical paper, two reports of other trials**. Total 20 either way, and all 20 fail element (a), so the verdict is unchanged. |
| A4 | Round 405's arithmetic | **PASS.** 126 + 105 = 231 and 105/231 = 0.4545, above the pre-registered 0.33. The UNDERPOWERED call on the lag statistics is correct as pre-registered: 0 trials have both dates, against a minimum of 20. |
| A5 | The 7-trial set is the right set | **PASS.** Applying round 401's month-only convention to the committed `dates_39.tsv` as of 2026-12-20 yields exactly 7 past-completion trials, and they are exactly the 7 ids in `publook_7.tsv`. |
| A6 | No model code changed | **PASS.** `git diff 1daef71~1..a1efe81` touches nothing under `lumen/` and does not touch `lumen_forecast.py`. |
| A7 | Deviations are disclosed in the result, not only in the round doc | **PASS.** The bioRxiv keyword-search absence (404) and the results-first-posted absence (405) are each stated in their RESULT file, their round doc, the queue's done-line and the ledger, with the effect on the verdict stated in each place. |

## Both corrections are fixed in place

The article tally is corrected in `RESULT-PUBLOOK-2026-12-20.md` (with a visible correction note) and in
`docs/rounds/round-404-publook.md`. The timing is corrected in `RESULT-LAG-2026-12-20.md` and
`docs/rounds/round-405-lag.md`. Neither changes a verdict; both were overstatements in the direction of a tidier
story, which is the direction to watch.

## Standing state after this audit

- Two verdicts added this cycle: **CONFIRMED-NO-LOOK** (404) and **DESIGN-UNSOUND** (405). Together they say a
  material share of the 39 frozen forecasts may never be scorable from either the registry or the literature.
- Two standing connector constraints: no preprint keyword search through bioRxiv (404); no measurement needing the
  registry's results-first-posted date (405). Both join the registry first-posted date (387) as fields no path returns.
- Queue holds 2 `[todo]`: R-20261220-3 (restricted unposted fraction — the number the preprint should carry) and
  R-20261220-4 (rewrite the preprint's prospective section once R-3 gives it).
- Unchanged and still scheduled: W1 weekly 2026-12-21 with the BQ18 efgartigimod harvest; W-H04 re-check 2026-12-22.
- Next audit: round 410.

## Notion sync (done in this round)

Daily Log entry for rounds 401–406 created (page `43c48c61-45ac-81dc-a193-c996c8328057`), the six rounds appended to
the Round log child page, and "Where this stands" updated and retitled **"Where this stands (after round 406)"**.
Only material already in the repo was copied across; no new claim was added there.
