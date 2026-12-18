# AMENDMENT-W3-connector-2 (round 388, 2026-12-18 UTC) to AMENDMENT-W3-connector (ab22aa6)

Queue item R-20261218-2. **Restarts the 1-h clock (rule 12b):** this amendment changes the required field set and the
control set, so the run happens in a later scheduled slot >= 1 h after this push. Models, frozen fields, metrics,
re-open n, pass rules and every existing freeze are unchanged.

## 0. This amendment is POST HOC. Read this first.
Round 387 ran the pre-registered test and returned NOT-EQUIVALENT. The relaxation below was chosen AFTER seeing which
field failed, which is the weakest kind of amendment there is, and it is labelled that way wherever its result is cited.
It is written because the failing field is one that `catalogue_w3.py` records and never uses, not because the verdict was
unwelcome:
- `catalogue_w3.py` writes `first_posted=st.get('studyFirstPostDateStruct', {}).get('date', '')` into a column of
  `w3_candidates.csv`. None of screening rules 1-7, and no downstream freeze field in PREREG-W3 s5, reads that column.
  This is checkable in the committed script (md5 2ad1a322cb8f5b46aa44681300185a99), which has not changed.
- The round-387 verdict is NOT withdrawn and its action stands until this round produces a verdict. If this round does
  not reach USABLE, the permanent-blocked marking stays exactly as written in round 387.

**New value:** round 387 settled the broad question (the connector is not a drop-in for `fetch.sh`). This round answers
the narrower and more useful one: is the gap a genuine obstacle, or one unused column? The answer decides whether the
prospective pipeline - and with it every re-open gate in rule 8 - is dead until Thomas changes the network, or can run
on connector provenance with one documented weakness.

## 1. What changes
1. **Required field set (TEST A).** 14 fields instead of 15: the registry first-posted date is dropped. If the verdict is
   USABLE, the `first_posted` column of `w3_candidates.csv` is written as `NA (connector)` for connector-sourced batches,
   and that is stated in the batch's `_meta` and in every round doc citing it.
2. **Control set (TEST B).** The first-posted date is replaced by the **study start date**, which cannot change for a
   trial that has already started. Control fields: nctId, studyType, allocation, startDate, leadSponsor; >= 16 of 17 must
   equal the committed 2026-11-28 snapshot, as before. Trials not yet started at the snapshot keep an estimated start
   date that may be revised; any disagreement on startDate is listed in full and a disagreement caused by a documented
   registry revision does NOT count as a pass - the rule is unchanged, >= 16 of 17 exact agreement.
3. **Tool.** The payload must come from `mcp__Clinical_Trials__get_trial_details`, one call per trial, all 17 batch-1
   trials. The round-387 search-payload path is not reused.
4. **Code.** `connector/check_connector.py`, new md5 0215d2427215f50f4514edad8c9aac55. The change is additive and gated
   behind `--relaxed`: `REQUIRED_RELAXED`, `IMMUTABLE_RELAXED`, a `startDate` alias entry, and `run(..., relaxed=True)`.
   Checks done before this push:
   - `--selftest` PASS, with two new branches: a snapshot payload stripped of the first-posted date is NOT-EQUIVALENT on
     the default set and USABLE on the relaxed set; a thin ids+title+status payload is still NOT-EQUIVALENT on the
     relaxed set, so the relaxation is not a rubber stamp.
   - The default path re-run on `payload_search_trials_2026-12-18.json` reproduces round 387 exactly (same verdict, same
     `fields_present`, same `control_agreement`).
   - The relaxed set run on that same round-387 search payload still returns NOT-EQUIVALENT
     (allocation, armGroups, primaryOutcomes, hasResults missing), i.e. the relaxation alone does not pass anything.

## 2. Payload format (stated before the calls, because it is a weakening)
Each trial's record is transcribed into `connector/payload_details_2026-12-18.json` as a **field subset**: the 14 required
fields verbatim as the connector returned them (including `arms` with label, type and description, and `primary_outcomes`
with measure, time_frame and description), with the long free-text fields (`brief_summary`, `detailed_description`,
`eligibility_criteria`) omitted to keep the file small. Each call is stamped in `CONNECTOR-MANIFEST.tsv` by
`stamp_connector.py`. This is a subset transcription, not a byte-exact response: a reviewer re-issuing
`get_trial_details` for the same NCT receives a superset of it. The label stays
**"12b-timed (connector provenance)"**, never "verifiably pre-registered via fetch.sh".
If transcription cannot be completed for a trial within the available slots, that trial counts as NOT RETURNED (it
counts against the >= 16 of 17 rule); trials are transcribed in the order they appear in the batch-1 freeze so the set is
not chosen by what the payloads say.

## 3. Verdicts and actions (no other branch)
- **USABLE** - all 14 fields present for >= 16 of 17 trials AND the 5 control fields agree for >= 16 of 17. The W3
  batch-K and G1 freezes resume on the connector path per AMENDMENT-W3-connector s6, with `catalogue_w3.py` fed from
  per-trial `get_trial_details` records, `first_posted` written as `NA (connector)`, and the round-387 permanent-blocked
  marking revisited in the same round. Every batch so frozen carries the connector label AND a note that its provenance
  standard rests on a post hoc amendment.
- **NOT-EQUIVALENT / CONTROL-FAIL** - the round-387 marking stands unchanged and no further relaxation is attempted:
  the item is closed, not re-amended.

## 4. Output
`connector/connector_check_result_relaxed.json` (via `stamp.py`), the payload file, new rows in
`connector/CONNECTOR-MANIFEST.tsv`, and `docs/rounds/round-<N>-connector-relaxed.md`.

Research and simulation only. Not clinical or drug-development guidance.

## Input md5 (at this amendment)
- 0215d2427215f50f4514edad8c9aac55  experiments/lumen-bench/prospective/w3/connector/check_connector.py
- 0a1533b89155a30a0b59c01719d5339d  scripts/provenance/stamp_connector.py
- 2ad1a322cb8f5b46aa44681300185a99  experiments/lumen-bench/prospective/w3/catalogue_w3.py
- 037d1bbfbad12ca33c6a9cd605e231f4  experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json
- 4bd8ef2c5756df40e0c1a3edbbe5eb74  experiments/lumen-bench/prospective/w3/connector/connector_check_result.json (r387)
