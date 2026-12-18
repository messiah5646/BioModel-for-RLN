# AMENDMENT-W3-connector (round 386, 2026-12-18 UTC) to PREREG-W3 (ec6a487) and AMENDMENT-W3-batchK (round 172)

Reviewer route RT-20261218-1. **Restarts the 1-h clock (rule 12b):** this amendment changes the DATA PATH for the
registry pull, so the check below runs in a later scheduled slot >= 1 h after this push. Models, frozen fields, metrics,
re-open n, pass rules, the batch-1 freeze and every existing freeze are unchanged.

**New value:** the project has never had a provenance path for registry data that arrives through an MCP connector.
Every prospective gate (W3 batch-K, G1 batches, and through them the re-open n for CAL1 / O1 / O2 / O3 / W1-SLE / REC1 /
RT-SITE) has been blocked since 2026-12-07 (round 210) on one cause only: shell egress to clinicaltrials.gov is refused
by the network proxy with 403, so `scripts/provenance/fetch.sh` cannot run. The connector is not blocked and the loop has
used it for status checks since round 383. This amendment either opens that path under a stated, checkable standard, or
settles the blocked items instead of re-listing "still blocked" at every weekly run. Either outcome is new: nothing in
docs/RESEARCH-LEDGER.md, AUTONOMOUS-QUEUE.md or docs/rounds tests connector-vs-fetch.sh equivalence.

## 1. Item / round / date
Queue RT-20261218-1 (reviewer route, commit 93963f3); round 386; 2026-12-18.

## 2. Decision this can change (rule 7)
Whether the W3 batch-K freeze, the G1 batch freezes and the W1 weekly re-pull resume, and therefore whether the rule-8
re-open gates (CAL1 n >= 50, O1/O3 n >= 50, W1-SLE and REC1 n >= 5, G1 n >= 20, RT-SITE n >= 10) are reachable before
2030 (C4, round 203) - or are marked permanently blocked pending Thomas's egress change, with the weekly "still blocked"
line dropped and those items no longer re-listed.

## 3. What has already been seen (disclosure)
- The 17 batch-1 W3 trials used as the control were catalogued and frozen on 2026-11-28 from the committed raw snapshot
  (`raw/ctgov_lupus_open.json`, `raw/ctgov_lupus_closed.json`, MANIFEST.tsv rows of 13:24:55-56Z). Their frozen record is
  `frozen_W3_batch1_2026-11-28.json`, md5 037d1bbfbad12ca33c6a9cd605e231f4, unchanged.
- Round 383 (2026-12-14) already queried `AREA[NCTId](...) AND AREA[HasResults]true` through the connector for all 38
  frozen trials: 0 of 38 have results posted. So this check reads no outcome that is not already recorded, and cannot
  learn an outcome from the control trials.
- No connector call for this check has been made at the time of this push. `check_connector.py` has been run only on its
  own `--selftest` (synthetic payloads built from the committed snapshot).

## 4. The connector provenance path (what is committed, and in what order)
`scripts/provenance/stamp_connector.py` (md5 0a1533b89155a30a0b59c01719d5339d, `--selftest` PASS), per call:

| column | content |
|---|---|
| call_utc | UTC of the connector call, passed in by the caller |
| stamp_utc | UTC at which the row was written (refused if earlier than call_utc) |
| tool | the exact MCP tool name called |
| query | the exact query string sent, verbatim |
| outfile | the raw returned payload, written to a file and committed |
| bytes, md5 | of that file |
| transcription | the fixed string `agent-written (not byte-exact HTTP)` |

The manifest for this check is `connector/CONNECTOR-MANIFEST.tsv`, committed in the same commit as the payload.

**Stated weakness, not to be papered over.** `fetch.sh` writes the HTTP response to disk itself; the connector returns
its answer into the agent's context and the agent writes the file. That transcription step is not machine-verified, so a
connector payload is weaker evidence than a `fetch.sh` payload by exactly one link. What a reviewer CAN do is re-issue
the committed query string and diff it against the committed payload.

**Label rule (binding, rule 8).** Data obtained this way is labelled **"12b-timed (connector provenance)"** and never
"verifiably pre-registered via fetch.sh". Any freeze built on it carries that label in its `_meta` and in every round doc
and ledger row that cites it. Mixed sets print both labels with the counts.

## 5. The check (pre-registered, run in a later slot)
`experiments/lumen-bench/prospective/w3/connector/check_connector.py`, md5 af7efc2b55fff8680e75c7d3da1c1213,
`--selftest` PASS (three branches: snapshot-mirroring payload -> USABLE; ids+title+status payload -> NOT-EQUIVALENT;
all fields present with a wrong sponsor -> CONTROL-FAIL). Run on the 17 batch-1 NCTs only.

**TEST A - field equivalence.** `catalogue_w3.py` (md5 2ad1a322cb8f5b46aa44681300185a99, unchanged) reads 15 registry
fields per study: nctId, briefTitle, conditions, studyType, allocation, phases, enrollment count, armGroups (type,
label, description), interventions (name), primaryOutcomes (measure, description, timeFrame), overallStatus, first-posted
date, primary-completion date, leadSponsor, hasResults. Each is matched against the alias list frozen in `ALIASES` in
that script by deep key search, so renaming or re-nesting does not count against the connector; absence of any value
under every alias counts as absent. A field passes if a value is present for >= 16 of the 17 trials.

**TEST B - positive control.** For the fields that cannot legitimately have changed since 2026-11-28 - nctId, studyType,
allocation, first-posted date, leadSponsor - the re-queried value must equal the committed snapshot value for >= 16 of
the 17 trials. Mutable fields (title, phases, overallStatus, enrolment, primary-completion date, hasResults) may differ;
differences are printed, not scored.

## 6. Verdicts and actions (no other branch)
- **USABLE** - TEST A all 15 fields present AND TEST B control PASS. The standing batch-K procedure of
  AMENDMENT-W3-batchK applies with one substitution: "re-pull the two CT.gov queries via `fetch.sh`" becomes "re-pull the
  two query strings in MANIFEST.tsv rows 1-2 through the Clinical Trials connector, write each payload to
  `raw/ctgov_lupus_{open,closed}_<date>.json` and stamp it with `stamp_connector.py`". `catalogue_w3.py` and
  `freeze_w3.py` (md5 9b015625864f624365e4a4d98047c0a0) run unchanged. Everything so frozen is labelled per section 4.
- **NOT-EQUIVALENT** - any of the 15 fields absent. W3 batch-K, G1 batches and the W1 weekly re-pull are marked
  **permanently blocked pending Thomas's egress change** in AUTONOMOUS-QUEUE.md and docs/RESEARCH-LEDGER.md; the weekly
  "still blocked (proxy 403)" line is dropped and those items stop being re-listed. The re-open gates keep their n and
  are printed as unreachable until egress changes. The missing fields are named in the round doc.
- **CONTROL-FAIL** - fields present but the control does not reproduce. Same action as NOT-EQUIVALENT, and the
  disagreements are listed, because a connector that does not reproduce a committed snapshot cannot be used for a freeze
  whatever fields it carries.

A partial fix (e.g. a second connector tool that supplies a missing field) is NOT allowed to rescue a NOT-EQUIVALENT
verdict in this round: it needs its own amendment and its own 1-h clock.

## 7. Output
`connector/connector_check_result.json` (via `scripts/provenance/stamp.py`), `connector/CONNECTOR-MANIFEST.tsv`, the raw
payload file, and `docs/rounds/round-<N>-connector-provenance.md`.

Research and simulation only. Not clinical or drug-development guidance.

## Input md5 (at this amendment)
- 0a1533b89155a30a0b59c01719d5339d  scripts/provenance/stamp_connector.py
- af7efc2b55fff8680e75c7d3da1c1213  experiments/lumen-bench/prospective/w3/connector/check_connector.py
- 037d1bbfbad12ca33c6a9cd605e231f4  experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json
- 2ad1a322cb8f5b46aa44681300185a99  experiments/lumen-bench/prospective/w3/catalogue_w3.py
