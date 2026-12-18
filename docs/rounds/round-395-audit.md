# Round 395 - audit of rounds 391-394: PASS (2026-12-18)

**Scope:** the connector-path batch-K procedure (391), its scaffold (392), the W3 batch-2 freeze (393) and the G1
batch-K amendment with its code (394). Branch rounds-70-72, commits cede71b, 317a58d, abde663, a80b703, c3bbfc1,
ab6a111, 8eeabb6.

**New value:** rounds 391-394 added a freeze to the prospective record on a provenance path only three rounds old, so
the audit's job is to check that every number in it can be rebuilt from committed files and that the pre-registered
guards actually bound the result.

## Checks and what they showed
- **Enumeration reproduces.** From the committed enumeration file and the committed 259-id list: 60 open + 200 closed =
  260, open and closed disjoint, NEW = NCT07968116 and NCT08003983, 1 trial gone. Identical to round 393. **PASS**
- **Builder selftest.** `build_batchk_raw.py --selftest` PASS, including the two guards that must abort and the
  dropped-record branch. **PASS**
- **Screening script unchanged.** `w3-batchK/catalogue_w3.py` md5 2ad1a322cb8f5b46aa44681300185a99 equals the
  committed `w3/catalogue_w3.py`; `freeze_w3.py` md5 9b015625864f624365e4a4d98047c0a0 as pre-registered. **PASS**
- **Screen re-run.** Re-running the screen on the committed raw files reproduces `w3_candidates.csv` and
  `w3_screen.csv` byte-identically (1 passed, 1 failed rule 7). **PASS**
- **Freeze.** `frozen_W3_batch2_2026-12-18.json` md5 09f7578dbf6842d8ba7108248df0fdfc matches FROZEN-MD5.tsv; `_meta`
  batch 2, round 393, excluded [], one trial, active arms "WD-890, 6 mg BID" and "WD-890, 12 mg QD" vs "Placebo" at
  week 32, as the registry record says. **PASS**
- **Rule 12b timing.** PREREG pushed 18:56:33, clock restarted by the round-392 code change at 19:25:22, first stamped
  connector call 20:53:40 - 1 h 28 min after the restart. Seven stamped manifest rows; both NEW ids have their own
  row. **PASS**
- **Model untouched.** `git log` since 18:00 over `lumen/` and `lumen_forecast.py` is empty: no forecast, ranking or
  rule-8 label changed in 391-394. **PASS**
- **G1 code.** With no arguments `build_cards.py` reproduces the committed 2026-12-04 cards, questions and LP blocks
  byte-identically (36 trials, 60 arms); `--only` with an id absent from the freeze, and with an already-carded id,
  both abort without writing. **PASS**

## Findings (recorded, no correction required)
1. **A trial can leave the candidate universe silently.** NCT06261021 was in the 2026-11-28 pull and is not in today's
   enumeration. It was screened out in round 169 anyway (rule 3, "not SLE/LN": ruxolitinib cream for discoid lupus), so
   nothing is lost here - but the diff procedure only ever *adds*, and a departure is not investigated. Stated as a
   limitation of AMENDMENT-W3-connector-3 s4 rather than a defect.
2. **The frozen file's `_meta.sources_manifest` is inaccurate for batch 2** - it names the fetch.sh manifest because
   `freeze_w3.py` must run unchanged. Already disclosed in round 393's result file, round doc and commit message; the
   audit confirms the file does carry that value and that the real provenance is the batch-K connector manifest.
3. **Manifest md5 semantics again.** Four of the five enumeration rows carry the md5 of the file as it stood when
   stamped (open ids only) and the fifth stamps the complete file. The round-390 rule - one stamp per completed file -
   was followed only at the end. Next batch: stamp once per call against a per-call payload file.

**Verdict: PASS.** No claim, label or number from rounds 391-394 needs correcting.

Research and simulation only. Not clinical or drug-development guidance.
