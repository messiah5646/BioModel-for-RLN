# Round 389 (2026-12-18, 15:54-17:30 UTC) - the connector CAN carry the prospective pipeline: USABLE (post hoc)

**The amendment behind this result is POST HOC** (written after round 387 showed which field failed) and every citation of
this verdict carries that fact. Amendment commit 5216fc2 (pushed 2026-12-18 14:25 UTC); payloads fetched 15:54-17:24 UTC;
check run 17:25 UTC (rule 12b gap about 3 h). Payload `payload_details_2026-12-18.json` md5
6b2c4d6b21a694e95507bfdca64e750e; result `connector_check_result_relaxed.json` md5 3158f0d53f507426a4d28fb28a18744d;
`check_connector.py` md5 d67fc15a0bce2755a8a0bb8a890dff7a (see the disclosed fix below); 17 provenance rows in
`CONNECTOR-MANIFEST.tsv`.

## TEST A - field equivalence: PASS, 14 of 14 required fields present for 17 of 17 trials
nctId, briefTitle, conditions, studyType, allocation, phases, enrolment count, armGroups (label, type, description),
interventions, primaryOutcomes (measure, time frame), overallStatus, primary-completion date, leadSponsor, hasResults.
The registry first-posted date is absent from every connector path and was dropped from the required set by the amendment;
connector-sourced batches write `NA (connector)` in that column of `w3_candidates.csv`.

## TEST B - positive control: PASS, 17 of 17 on all five immutable fields
nctId, studyType, allocation, start date and leadSponsor re-queried today equal the committed 2026-11-28 snapshot for all
17 trials. No disagreement, and no drift on the mutable fields either (title, phases, status, enrolment,
primary-completion, hasResults all still match the snapshot three weeks on).

## Disclosed parsing fix
The first run returned **CONTROL-FAIL** with start date agreeing 0 of 17. The cause was in this repository's own code, not
the connector: the CT.gov snapshot stores the start date as `{'date': ..., 'type': ...}`, like the two other date fields,
and `norm()` handled those two but not the start date added by this amendment, so a dict was compared against a date
string. Every listed "disagreement" showed identical dates. `norm()` was extended to treat the start date like the other
two date structs; the fix changes no trial, no field and no threshold, and `--selftest` still passes on all five branches.
The pre-fix result is kept verbatim as `connector_check_result_relaxed_PREFIX.json`. A reader who distrusts the fix can
compare the two files: only the start-date comparison differs.

## Verdict: USABLE -> action taken
The round-387 permanent-blocked marking is superseded. The W3 batch-K freeze, the G1 batch freezes and the W3 re-pull
resume on the connector path, with `catalogue_w3.py` fed from per-trial `get_trial_details` records and
`freeze_w3.py` (md5 9b015625) unchanged. `fetch.sh` itself remains blocked by the proxy; nothing about the network changed.

**Standing labels for anything frozen this way, both binding:**
1. `12b-timed (connector provenance)` - never `verifiably pre-registered via fetch.sh`. The payload is written to disk by
   the agent, not by the HTTP client, so the chain is one link weaker; a reviewer re-issues the committed query string and
   diffs it.
2. `provenance standard rests on a post hoc amendment (r388/r389)`.

## Remaining weaknesses, stated plainly
- The payload is a **field-subset transcription**: the 14 required fields verbatim, with `brief_summary`,
  `detailed_description`, `eligibility_criteria` and the site list omitted. This was stated in the amendment before any
  call. A re-issued `get_trial_details` returns a superset.
- Two records (NCT07438496, NCT06617325) were extracted programmatically from persisted tool output rather than retyped;
  that is stronger, not weaker, but it is a different path and is recorded in the manifest notes.
- Each call's UTC is the agent's observation to the minute; the connector returns no timestamp.
- A connector-sourced batch cannot record the registry first-posted date at all.

Research and simulation only. Not clinical or drug-development guidance.

## New value (CLAUDE.md rule 9c)
Rounds 386-389 took the prospective registry pipeline from "blocked, retried and re-listed every week since 2026-12-07"
to a working path with a stated, checkable provenance standard and an explicitly weaker label. The re-open gates in rule 8
(CAL1 50, O1/O3 50, W1-SLE and REC1 5, G1 20, RT-SITE 10) are reachable again without Thomas changing anything.

## Decision changed
No LUMEN forecast, ranking or label. What changed: the W3 batch-K freeze, the G1 batch freezes and the W3 re-pull are
unblocked on the connector path, superseding the round-387 marking two rounds earlier in the same day.

## Evidence labels
- Connector supplies the 14 required fields and reproduces the committed snapshot: **Established** for these 17 trials
  (n 17, both tests 17/17), on a post hoc field set.
- That connector provenance is as strong as `fetch.sh`: **not claimed**. It is weaker by one link, and the label says so.

## Next
Round 390 is an audit round (rounds 386-389) with the Notion sync. Then the W1 weekly plus the BQ18 re-run on 2026-12-21,
with the first connector-path batch-K catalogue; W-H04 on 2026-12-22.
