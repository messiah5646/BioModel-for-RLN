# RT5 sensitivity S1: how "earliest public date" is found (written 2026-12-14, before any S1 search)

PREREG-RT5 names S1 ("order every trial by the earliest public date of its results, journal or registry") but not how to find the journal date. This rule is fixed now, after the RT5 primary result was known (disclosed); S1 is descriptive and changes no verdict.

- For each registry trial (60 NCT ids in `resp_table.csv` and `sle/sri4_table.csv`): PubMed query `<NCT id>[si] AND (randomized controlled trial[pt] OR clinical trial[pt])`.
- The journal date is the earliest date (earliest of electronic and print) among the hits that report a result of that trial (any outcome), checked by title; protocols, design papers and records that only cite the NCT id are skipped.
- first_public_date = the earlier of that journal date and the ClinicalTrials.gov results-first-posted date. No hit: the registry date stands.
- Journal-only RT5 trials keep their pub_date. Output: `public_dates.csv` (nct, first_public_date, pmid, journal_date, registry_date), read by the locked `run_rt5.py`.
