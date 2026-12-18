# Round 386 (2026-12-18, 12:23-12:28 UTC) - PREREG: a checkable connector provenance path for the prospective record

**Item:** RT-20261218-1 (reviewer route, commit 93963f3, taken first per rule 13 / AUTONOMOUS-PROMPT line 1).
**Branch:** rounds-70-72. **Nothing was harvested in this round** - rule 12b, the check runs >= 1 h after the push.

**New value:** no round in this project has tested whether an MCP connector can stand in for `scripts/provenance/fetch.sh`
as a provenance source. Since round 210 (2026-12-07) every prospective freeze has been blocked on one cause - the network
proxy refuses shell egress to clinicaltrials.gov with 403 - while the connector itself works and has been used for status
checks since round 383. This round defines the standard the connector would have to meet, so the next round either
reopens the prospective pipeline or settles the blocked items instead of re-printing "still blocked" every week.

## What was written
- `scripts/provenance/stamp_connector.py` (md5 0a1533b8) - per-call provenance row: call UTC, stamp UTC, tool name,
  verbatim query string, payload file, bytes, md5, and a fixed `agent-written (not byte-exact HTTP)` transcription note.
  Refuses an empty payload, a malformed timestamp and a call UTC in the future, and does not append on a refusal.
  `--selftest` PASS.
- `experiments/lumen-bench/prospective/w3/connector/check_connector.py` (md5 af7efc2b) - the two pre-registered tests.
  `--selftest` PASS on three branches: a payload mirroring the committed snapshot -> USABLE; an ids+title+status payload
  of the kind a summarising connector returns -> NOT-EQUIVALENT (names `armGroups` among the missing fields); all fields
  present but a wrong lead sponsor -> CONTROL-FAIL. The test is therefore able to fail.
- `experiments/lumen-bench/prospective/w3/AMENDMENT-W3-connector.md` - the amendment itself.

## The standard (summary; the amendment is binding)
- **TEST A, field equivalence.** The 15 registry fields `catalogue_w3.py` reads must each be present for >= 16 of the 17
  frozen batch-1 trials, matched by a frozen alias list so renaming or re-nesting does not count against the connector.
- **TEST B, positive control.** nctId, studyType, allocation, first-posted date and leadSponsor re-queried today must
  equal the 2026-11-28 committed snapshot for >= 16 of 17. Mutable fields may drift and are reported, not scored.
- **Label rule (rule 8).** Connector-sourced data is "12b-timed (connector provenance)", never "verifiably pre-registered
  via fetch.sh". The weakness is stated plainly: `fetch.sh` writes the HTTP response itself, whereas a connector answer is
  transcribed to disk by the agent, so the chain is one link weaker; a reviewer can re-issue the committed query string
  and diff the committed payload.
- **Actions.** USABLE -> batch-K and G1 freezes resume with the connector substituted for `fetch.sh` and `catalogue_w3.py`
  / `freeze_w3.py` unchanged. NOT-EQUIVALENT or CONTROL-FAIL -> W3 batch-K, G1 and the W1 re-pull are marked permanently
  blocked pending Thomas's egress change, the weekly "still blocked" line is dropped, and the re-open gates are printed as
  unreachable until egress changes. A partial fix may not rescue a failing verdict in the next round; it needs its own
  amendment and its own clock.

## Disclosure
Round 383 already established, through the connector, that 0 of the 38 frozen trials have results posted, so the control
reads no outcome that is not already on record. No connector call for this check had been made when the amendment was
pushed.

## Next
Run `python3 experiments/lumen-bench/prospective/w3/connector/check_connector.py --requery <payload> --out
experiments/lumen-bench/prospective/w3/connector/connector_check_result.json` in a slot at or after 13:28 UTC
(the amendment was pushed 12:28 UTC, so the 13:53 slot is the first eligible one), after querying the two MANIFEST row 1-2 query strings
through the Clinical Trials connector restricted to the 17 batch-1 NCTs and stamping the payload.

Research and simulation only. Not clinical or drug-development guidance.
