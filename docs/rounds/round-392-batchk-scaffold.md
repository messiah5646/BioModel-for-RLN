# Round 392 - batch-K run directory and payload-to-raw builder (2026-12-18)

**Type:** code only, no data read. **Branch:** rounds-70-72. **Item:** W3 batch-K (connector path), step 0.

**New value:** AMENDMENT-W3-connector-3 (round 391) states the procedure; nothing yet executes it. This round builds the
run directory and the one piece of new code the procedure needs, with its guards tested, so that the enumeration slot
spends its tokens on data and not on writing code.

## What was built
- `experiments/lumen-bench/prospective/w3-batchK/catalogue_w3.py` - copied at the committed md5
  `2ad1a322cb8f5b46aa44681300185a99` (verified equal to `w3/catalogue_w3.py`). The directory sits one level under
  `prospective/`, exactly as `w3/` does, so the script's relative inputs (w1, rec1, w1-sle, response tables) resolve
  identically and the "unchanged script" requirement holds.
- `committed_ids_2026-11-28.txt` - the 259 NCT ids of the committed 2026-11-28 raw pull (md5
  303227bd9f0e5b4d14fad68551fb0505), which is the set the enumeration is diffed against.
- `build_batchk_raw.py` (md5 669ee344b64500a1717ed80b7ebdcd9f, `--selftest` PASS) - maps a field-subset
  `get_trial_details` record into the CT.gov nesting `catalogue_w3.py` reads, and enforces the s3 guards: it refuses a
  payload id already in the committed set, refuses an id absent from the enumeration, drops a record without
  `has_results` (screening rule 1 reads it), lists NEW ids that have no value-level payload instead of screening them
  on a probe (round-390 finding), and writes `studyFirstPostDateStruct.date` as `NA (connector)`.

The selftest checks both guards actually fire and that a dropped record produces no study, not a silent pass.

## Rule 12b
This is a code-path change, so conservatively - as AMENDMENT-W3-batchK did for the same reason - the amendment's 1-h
clock is restarted by this push (section 6 of the amendment). The enumeration runs no earlier than 1 h after it.

**Evidence label:** none (code only). No trial field was read, no forecast, ranking or rule-8 label changed.

Research and simulation only. Not clinical or drug-development guidance.
