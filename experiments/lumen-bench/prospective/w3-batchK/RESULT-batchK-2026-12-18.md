# W3 batch K (batch 2) on the connector path - result (round 393, 2026-12-18)

**Procedure:** AMENDMENT-W3-connector-3 (pushed 2026-12-18 18:56 UTC; clock restarted 19:25 UTC by round 392's
code-path change). Enumeration began 20:53 UTC, i.e. 1 h 28 min after the restart.

## Enumeration (s2.1-s2.2)
| | now (2026-12-18) | committed pull (2026-11-28) |
|---|---|---|
| open statuses | 60 | 59 |
| closed statuses | 200 | 200 |
| total ids | 260 | 259 |

Paging was driven to exhaustion: the open query returned `next_page_token` null; the closed query took two pages of
100, and a third call on the returned token came back `count 0, items []`. Five stamped rows in
`connector/CONNECTOR-MANIFEST-batchK.tsv` (4 calls + one row stamping the completed enumeration file).

**NEW (enumerated now, absent from the committed 259): 2** - NCT07968116, NCT08003983. One trial left the queries.

## Screen (s2.4)
`catalogue_w3.py` run unchanged in `w3-batchK/` (md5 2ad1a322cb8f5b46aa44681300185a99 verified before the run) on raw
files holding only the two NEW records, built by `build_batchk_raw.py` from the stamped payload:

- **NCT07968116** - WD-890 (oral TYK2 inhibitor), active SLE, phase 2, randomised, placebo comparator, 3 arms, n 100,
  primary SRI-4 proportion at week 32 - **passed rules 1-7**.
- **NCT08003983** - LY3985297, SLE with active skin manifestations, phase 2a - **failed rule 7**: the primary endpoint
  is percentage change in CLASI-A, not a responder proportion.

Topline screen: RECRUITING, registry primary completion 2028-10-30, `hasResults` false, PubMed esearch on the NCT
number 0 hits - no topline exists, 0 excluded.

## Freeze
`freeze_w3.py --batch 2` at md5 9b015625864f624365e4a4d98047c0a0, unchanged ->
`w3/frozen_W3_batch2_2026-12-18.json` (md5 09f7578dbf6842d8ba7108248df0fdfc, appended to FROZEN-MD5.tsv).
Frozen forecast for NCT07968116: M1 0.313, sd 0.170, se_ant 0.493, assurance A 0.105, P1 0.726, B 0.74, O3 0.257.

W3 now holds **39** frozen trials (38 + 1). The re-open gate still needs trials that have POSTED RESULTS, and this one
cannot report before 2028, so **no gate moved** and no forecast, ranking or rule-8 label changed.

## Labels and limitations (binding)
1. **12b-timed (connector provenance)** - not "verifiably pre-registered via fetch.sh".
2. **The provenance standard rests on a post hoc amendment** (connector-2, connector-3).
3. **The candidate universe is the diff against the 2026-11-28 pull**, not a fresh screen of ~260 trials, so a
   round-169 mis-screen would not be caught here.
4. `first_posted` is `NA (connector)`: no connector path returns the registry first-posted date.
5. **Disclosed inaccuracy in the frozen file:** `_meta.sources_manifest` points at
   `w3/sources/MANIFEST.tsv` (the fetch.sh manifest) because `freeze_w3.py` is required to run unchanged. For this
   batch the true provenance is `w3-batchK/connector/CONNECTOR-MANIFEST-batchK.tsv`, and `w3/sources/NCT07968116.json`
   was written from the stamped connector payload, not fetched by `fetch.sh`. The freeze is write-once, so this is
   recorded here rather than edited into the file.
6. Four of the five manifest rows carry the md5 of the enumeration file as it stood when they were stamped
   (open-status ids only); the final row carries the md5 of the complete file. Same md5-semantics limitation the
   round-390 audit recorded; next batch should stamp once per completed file.
