# Round 393 - W3 batch 2 frozen on the connector path, n 1 (2026-12-18)

**Branch:** rounds-70-72. **Item:** W1 weekly, batch-K half. **Procedure:** AMENDMENT-W3-connector-3 (rounds 391-392).

**New value:** the first prospective freeze this project has made since the proxy blocked `fetch.sh` on 2026-12-07.
It shows the connector path works end to end - enumerate, diff, fetch, screen, freeze - and it prices the path: a
whole-universe re-screen is unaffordable, a diff-based batch costs about four calls plus one per new trial.

## Result
**Enumerated 260 trials** (60 open-status, 200 closed-status) against **259** in the committed 2026-11-28 pull, paging
driven to exhaustion (the closed query's third call returned `count 0, items []`). **2 ids are NEW**; 1 trial has left
the queries.

`catalogue_w3.py`, run unchanged (md5 2ad1a322cb8f5b46aa44681300185a99, verified) on raw files holding only those two
records, passed **1 of 2**:
- NCT07968116, WD-890 (oral TYK2 inhibitor), active SLE, phase 2, placebo-controlled, 3 arms, n 100, primary SRI-4
  proportion at week 32 - passed rules 1-7.
- NCT08003983, LY3985297 in SLE with active skin manifestations - failed rule 7, primary is percentage change in
  CLASI-A, not a responder proportion.

Topline screen: recruiting, registry primary completion 2028-10-30, `hasResults` false, PubMed esearch on the NCT
number 0 hits - 0 excluded. `freeze_w3.py --batch 2` (md5 9b015625864f624365e4a4d98047c0a0, unchanged) wrote
`frozen_W3_batch2_2026-12-18.json` (md5 09f7578dbf6842d8ba7108248df0fdfc, appended to FROZEN-MD5.tsv): M1 0.313,
sd 0.170, se_ant 0.493, assurance 0.105, P1 0.726, B 0.74, O3 0.257.

W3 now holds 39 frozen trials. **No gate moved and no decision changed:** the re-open gates need trials with POSTED
results, and this one cannot report before 2028. No forecast, ranking or rule-8 label changed.

## Labels and disclosed limitations
1. "12b-timed (connector provenance)", never "verifiably pre-registered via fetch.sh".
2. The provenance standard rests on a post hoc amendment.
3. The candidate universe is the diff against the 2026-11-28 pull, not a fresh screen of ~260 trials.
4. `first_posted` is `NA (connector)`.
5. The frozen file's `_meta.sources_manifest` names the fetch.sh manifest, because `freeze_w3.py` must run unchanged;
   for this batch the real provenance is `w3-batchK/connector/CONNECTOR-MANIFEST-batchK.tsv`, and
   `w3/sources/NCT07968116.json` was written from the stamped connector payload, not fetched. The freeze is
   write-once, so this is disclosed here and in RESULT-batchK-2026-12-18.md rather than edited into the file.
6. Four of five manifest rows carry the md5 of the enumeration file as it stood when stamped (open ids only); the
   fifth stamps the complete file. Same limitation the round-390 audit recorded.

**Evidence label:** none for biology; the freeze is a registered prediction, not a finding. Enumeration counts n 260.

Research and simulation only. Not clinical or drug-development guidance.
