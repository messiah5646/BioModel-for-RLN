# RT5 search log

Run 2026-12-14T04:25Z through the PubMed E-utilities (connector), 61 min after PREREG-RT5 (0fda5ec) first reached GitHub
(GitHub activity record: branch creation c0a53b3 at 2026-12-14T03:23:51Z). Queries copied verbatim from the PREREG.

- LN query: 74 records.
- SLE query: 66 records.
- Union: 137 unique records (3 found by both). Full lists: `pmids_LN.txt`, `pmids_SLE.txt`.
- No systematic review or meta-analysis of biologics in SLE or LN came up, so no `via_review` records.
- Screening (title and abstract for all, then the open full text where one exists): every record's decision and reason is in `screening_log.csv`. 7 trials included, 130 records excluded.
- Full texts read through PubMed Central (connector): 36752895, 31537547, 42014401, 38129117, 34164944, 33956056, 28130918, 42128531. Abstract only (no open full text): 30249507, 41092329.
- One supplement (42014401, mITT table) could not be reached: the publisher page failed when fetched; counted as tried.
