# RESULT-PUBLOOK (round 404, 2026-12-20): CONFIRMED-NO-LOOK

**Pre-registration:** `PREREG-PUBLOOK.md`, commit fe0ce79, pushed 2026-12-20 12:55:37 UTC.
**Run:** 2026-12-20 14:23–14:29 UTC, i.e. **1 h 27 min** after the PREREG commit (rule 12b satisfied).
**Provenance label:** 12b-timed (connector provenance). Payloads are agent-written condensed transcriptions,
not byte-exact HTTP responses — see `connector/CONNECTOR-MANIFEST-publook.tsv`.
**New value:** first check of whether the prospective record's overdue trials can be scored from the literature
instead of the registry. Counts and citations only; no forecast was read, scored or touched.

## 1. Verdict

**0 of the 7 overdue frozen trials has an extractable published primary endpoint.** The pre-registered threshold
for PUBLICATION-PATH was ≥ 3, so the branch taken is **CONFIRMED-NO-LOOK**: round 399's "no gate can cross before
2028" now rests on two independent sources — registry posting behaviour and the published literature — rather than
on registry behaviour alone.

Nothing in PREREG-G1 s8 or the W3 rules changes. No scoring path is added.

## 2. Per-trial result

Full table in `publook_7.tsv`. Summary (according to PubMed):

| trial | drug | step 1 | step 2 | nearest candidate | why it fails |
|---|---|---|---|---|---|
| NCT04643470 | zanubrutinib | 0 | 2 | PMID 41233983 | not a report of this trial |
| NCT05039840 | frexalimab (SAR441344) | 1 | 1 | PMID 39899371 | editorial on trial designs |
| NCT05268289 | iptacopan (LNP023) | 1 | 5 | PMID 37528520 | 2023 review naming the trial as ongoing |
| NCT05810948 | efgartigimod | 0 | 6 | PMID 42471968 | case report, different indication |
| NCT06559163 | obexelimab | 0 | 2 | PMID 42842810 | review; says SunStone missed its primary endpoint, no numbers |
| NCT06791772 | CM313 (SC) | 0 | 2 | PMID 41290616 | reports **NCT05465707**, a different CM313 trial |
| NCT07044115 | MIL62 | 0 | 0 | none | no hit for the committed queries |

All 20 candidate articles were fetched and judged. Every one fails element **(a)** — none reports the frozen trial.
Eleven are reviews, four are case reports, one is an editorial, one is a genetic-association study, one is
preclinical, and two are RCT reports of *other* trials of the same drug (obexelimab NCT02867098 in healthy volunteers; CM313 NCT05465707 phase Ib/IIa IV).
Because (a) fails everywhere, (b), (c) and (d) were never reached for any trial.

Citations, with DOIs, for the articles named above (PubMed):
[41233983](https://doi.org/10.1093/rheumatology/keaf606),
[39899371](https://doi.org/10.1681/ASN.0000000648),
[37528520](https://doi.org/10.34067/KID.0000000000000230),
[42471968](https://doi.org/10.1016/j.xkme.2026.101423),
[42842810](https://doi.org/10.1177/09612033261493822),
[41290616](https://doi.org/10.1038/s41392-025-02487-2).
Remaining candidates are listed in `connector/pubmed_metadata_2026-12-20.json`.

**Correction (round 406 audit).** The article tally above was first written as twelve reviews and five case reports.
Re-derived from the committed metadata file it is **eleven reviews and four case reports**, with one genetic-association
study (PMID 41233983) that the first count folded into "editorial". The total is 20 either way and every one fails
element (a), so the verdict is unchanged.

## 3. Deviation from the pre-registration (disclosed)

**Step 3 of s3 could not be run as written.** The bioRxiv/medRxiv connector's `search_preprints` takes only a
**subject category and a date range — it has no keyword, author or full-text search**, and
`search_published_preprints` and `search_by_funder` are no better. There is therefore no way to search preprints
for a drug name or an NCT id through this connector. Step 3 was skipped and no substitute was invented mid-run.

Effect on the verdict: step 3 could only have **added** hits, so the count of 0 is an upper bound on what these
sources show, and CONFIRMED-NO-LOOK (≤ 2) cannot be overturned by it — the branch would have needed 3 extractable
preprint reports. Consequence for future items: **no PREREG may pre-register a preprint keyword search through this
connector.** Recorded in the queue as a standing constraint.

## 4. What this does and does not say

- It says: for the committed queries, no peer-reviewed report of any of these 7 trials exists in PubMed today.
- It does **not** say the trials are unpublished. A trial may be reported under a title none of the two executable
  query forms matches, or in a congress abstract PubMed does not index.
- NCT06559163 is the clearest illustration. Its topline is publicly known — a Zenas BioPharma press release of
  about 2026-11-30 says the SunStone phase 2 missed its primary BICLA endpoint (already recorded at round 193, and
  the trial is excluded from G1 for that reason). A press release is not an extractable published primary endpoint
  under any of (a)–(d): there are no arm-level numbers to score against. So "a result is known to exist" and
  "a result can be scored" are different things, and this look measures only the second.
- 7 of 7 overdue trials remain unpublished *and* unposted. That is the number to print beside any future
  publication-sourced look (PREREG s4).

## 5. Consequences

1. The preprint's prospective section states plainly that **no scoring look is possible before 2028** on either
   source, instead of leaving the line open-ended.
2. The per-cycle prospective slot stays on the overdue trials' registry status (W1 weekly), which is still the
   channel that will date the first look.
3. PREREG-LAG (round 403) is now the more informative of the two 2026-12-20 routes: it measures how long posting
   actually takes across lupus trials that *have* posted, and can move the primary scoring path. Its clock cleared
   at 13:56:31 UTC; it is the next run.
4. BQ18's fixed efgartigimod harvest for NCT05810948 is unchanged and keeps its own rule.
