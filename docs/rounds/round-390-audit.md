# Round 390 (2026-12-18, audit of rounds 386-389) - PASS with two recorded provenance limitations

Audit round (rule 10) over the connector-provenance work: r386 (PREREG AMENDMENT-W3-connector), r387 (NOT-EQUIVALENT),
r388 (PREREG AMENDMENT-W3-connector-2, post hoc), r389 (USABLE). HEAD at audit: 40529cd.

## 1. Do the two verdicts reproduce from the committed files? YES
- Default (round-387) path re-run on `payload_search_trials_2026-12-18.json`: **NOT-EQUIVALENT**, missing exactly
  allocation, armGroups, primaryOutcomes, firstPostedDate, hasResults - identical to `connector_check_result.json`.
- Relaxed (round-389) path re-run on `payload_details_2026-12-18.json`: **USABLE**, every required field present for
  17/17 and every control field agreeing 17/17 - identical to `connector_check_result_relaxed.json`.
- `--selftest` PASS on all five branches, including the two that must fail (thin payload, wrong sponsor).
- The pre-fix file `connector_check_result_relaxed_PREFIX.json` still reads CONTROL-FAIL with start date 0/17, so the
  disclosed parsing fix remains inspectable.

## 2. Provenance coverage, per trial: 16 of 17 fully covered (finding, not a failure)
`CONNECTOR-MANIFEST.tsv` holds 18 rows: 1 search call, 17 per-trial calls, one per batch-1 NCT, no duplicates and no
rows for trials outside the set. **But** the row for NCT07678203 names the round-387 key-presence probe file, not the
field-value payload: that trial's values were transcribed from the record read in context at 13:55 UTC, whose stamped
artefact records only which keys were present. So 16 of the 17 trials have a stamped artefact covering their values.
Checked: dropping NCT07678203 leaves TEST A and TEST B at 16/17, which is exactly the pre-registered threshold, so the
USABLE verdict does not depend on that trial. Recorded here rather than corrected, because re-fetching it would not
change the verdict; the next connector batch must stamp every trial's own payload.

## 3. md5 semantics in the manifest (limitation, now documented)
`stamp_connector.py` hashes the payload file as it stands when the row is written. Because the 17 per-trial rows were
appended while the payload file was still growing, only the last 2 rows carry the md5 of the final file. A reviewer must
read the rows in order, as snapshots of a growing file, and verify the final file by the md5 in `RESULT-connector-2.md`
(6b2c4d6b21a694e95507bfdca64e750e). This is a property of appending to one shared payload, not a mismatch. Rule for the
next batch: one payload file per call, or one stamp written after the payload is complete.

## 4. Did anything else move? NO
- `frozen_RT_SITE_2026-12-11.json` md5 4930036155a4cf14cd62f3859fe5f2a9, matching FROZEN-MD5.tsv (11 lines, unchanged).
- No commit on 2026-12-18 touched `lumen/` or `lumen_forecast.py`: no forecast, ranking or rule-8 label changed in
  rounds 386-389. The only changes are provenance tooling, two amendments, two result files and queue/ledger bookkeeping.

## 5. Wording checks
- Every citation of the r389 verdict carries both labels ("12b-timed (connector provenance)" and the post hoc note):
  verified in the queue marking, `RESULT-connector-2.md`, `docs/rounds/round-389-connector-usable.md`,
  `docs/RESEARCH-LEDGER.md` and DECISION_LOG.
- The round-387 verdict is not withdrawn anywhere; it is superseded only for the narrower field set, and both result
  files stay in the repository.
- No claim anywhere that connector provenance equals `fetch.sh`. `fetch.sh` is still blocked by the proxy; the network
  did not change.

## Verdict: PASS. No correction required to rounds 386-389; two limitations recorded above.

## Next
W1 weekly plus the BQ18 re-run on 2026-12-21, now including the first connector-path batch-K catalogue (per-trial fetch,
one payload and one stamp per trial). W-H04 on 2026-12-22. Next audit r395.

Research and simulation only. Not clinical or drug-development guidance.
