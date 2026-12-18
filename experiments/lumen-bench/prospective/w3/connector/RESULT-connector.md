# RESULT: AMENDMENT-W3-connector (round 387, 2026-12-18) - verdict NOT-EQUIVALENT

PREREG/amendment commit ab22aa6 (2026-12-18T12:28:23Z); run 2026-12-18T13:55:36Z on HEAD be63cef (rule 12b gap 1 h 27 min).
Result file `connector_check_result.json` md5 4bd8ef2c5756df40e0c1a3edbbe5eb74; TEST A payload
`payload_search_trials_2026-12-18.json` md5 5aa3187d10547e3de24d95fd0a97576b; provenance rows in `CONNECTOR-MANIFEST.tsv`.

## TEST A - field equivalence: FAIL (17/17 batch-1 trials returned)
Present for 17/17: nctId, briefTitle (as the official title, see below), conditions, studyType, phases, enrollment count,
interventions (names only), overallStatus, primary-completion date, leadSponsor.
**Absent for 0/17: allocation, armGroups, primaryOutcomes, registry first-posted date, hasResults.**
Those five carry screening rules 4 (randomised), 5 (placebo/SoC arm) and 7 (responder primary endpoint) and the rule-1
results-posted exclusion, so `catalogue_w3.py` cannot run on this payload at all.

## TEST B - positive control: FAIL (control_pass false)
Of the five immutable fields, nctId 17/17, studyType 17/17, leadSponsor 17/17 agree exactly with the committed
2026-11-28 snapshot; allocation and first-posted date are absent, so 0/17. No disagreement was found on any field the
connector does return - the control fails only because two of its fields are missing, not because a returned value was wrong.

## Verdict: NOT-EQUIVALENT (pre-registered branch)
Action taken, per AMENDMENT-W3-connector s6: the W3 re-pull, the batch-K freeze and the G1 batch freezes are marked
permanently blocked pending Thomas's egress change; the weekly "still blocked (proxy 403)" line is dropped and those
items are no longer re-listed. The weekly results check through the connector (r383-style, `AREA[HasResults]`) is
unaffected and continues. The re-open gates keep their n and are unreachable until clinicaltrials.gov egress is allowed.

## Disclosed deviations and post hoc observations
1. **Mutable drift, expected and not scored.** The connector's search `title` is the OFFICIAL title while the snapshot's
   `briefTitle` is the brief title, so briefTitle "drifts" for most trials as a labelling difference, not a registry
   change. `get_trial_details` returns both. Phases, status, enrolment and primary-completion drift as registry updates.
2. **Post hoc probe, one trial, NOT the pre-registered test.** `get_trial_details` for NCT07678203 (key-presence extract
   `probe_get_trial_details_NCT07678203_2026-12-18.json`) carries 14 of the 15 fields - allocation, arms with type/label/
   description, primary outcomes with measure and time frame, and has_results included. The one field absent is the
   registry first-posted date, and it is absent from every connector path. The probe was run on one trial, not the
   >= 16 of 17 TEST A requires, because the verdict was already fixed by a field absent for all trials and 17 payloads
   cost roughly 5k tokens each; this is stated as a deviation from the letter of TEST A, and the probe is not evidence
   that the other 13 fields are present for 16 of 17 trials.
3. The amendment forbids a partial fix from rescuing the verdict in this round. The follow-up is queued as
   R-20261218-2 and is explicitly post hoc: it would drop the first-posted date (which `catalogue_w3.py` records but
   does not use in any screening rule) and replace it in the control set, re-running both tests on get_trial_details
   payloads for all 17 trials under its own clock.
4. The call UTC in the manifest is the agent's observation to the minute; the connector does not return a timestamp.

Research and simulation only. Not clinical or drug-development guidance.
