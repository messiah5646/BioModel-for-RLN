# Round 391 - PREREG: how a connector-path W3 batch K is screened (2026-12-18)

**Type:** pre-registration (no result). **Branch:** rounds-70-72. **Item:** W1 weekly, batch-K half (unblocked r389).

**New value:** round 389 showed the connector can supply the 14 registry fields `catalogue_w3.py` needs for a known
trial list (USABLE, n 17). It did not show that screening a whole new batch is affordable. This round settles the
procedure and its cost, which is the only route by which the W3 re-open gate (20/50/100 scored trials) can grow while
`fetch.sh` is blocked by the proxy.

## Counting pre-check (read before writing the amendment; counts only, no trial fields)
Re-issuing the two committed 2026-11-28 queries through the connector today returns **60** open-status and **200**
closed-status phase-2/3 randomised lupus trials. The committed raw pull holds **259** studies (59 + 200).
`catalogue_w3.py` reads every study in those files, so a literal re-run on the connector path would need
`get_trial_details` for ~260 trials at about 5k tokens each (~1.3M tokens) - not affordable in a slot, and most of those
trials were already screened in round 169 on registry fields that do not change.

## What was pre-registered
`experiments/lumen-bench/prospective/w3/AMENDMENT-W3-connector-3.md` (md5 02a55551b36b3076d63c2602cef73b19), explicitly
POST HOC with respect to the connector path and blind with respect to every candidate. Procedure: enumerate both
queries by NCT id with stamped `search_trials` calls; take as NEW only the ids absent from the committed 259; fetch
`get_trial_details` once per NEW id; rebuild CT.gov-shaped raw files holding only those records in
`experiments/lumen-bench/prospective/w3-batchK/raw/` and run `catalogue_w3.py` there **unchanged** (md5
2ad1a322cb8f5b46aa44681300185a99, verified before the run); then the round-169 manual screen on new candidates only,
then `freeze_w3.py --batch K` at md5 9b015625864f624365e4a4d98047c0a0.

Guards that stop the batch: script md5 mismatch; a NEW id without its own value-level stamped payload (round-390
finding); an incomplete enumeration, because a missing page would look exactly like "no new trial"; a record without
`hasResults`, which screening rule 1 reads.

**Third binding label added:** the candidate universe for a connector-path batch is the diff against the 2026-11-28
pull, not a fresh screen of all ~260 trials, so a trial mis-screened in round 169 will not be caught by batch K. This
sits alongside "12b-timed (connector provenance)" and "provenance standard rests on a post hoc amendment".

**Pre-stated possible outcome:** the enumeration may show no new ids, in which case there is no batch K this cycle and
nothing is frozen. That is reported as the result, not retried with a looser query.

**Rule 12b:** amendment pushed 2026-12-18; the enumeration and every later step run no earlier than 1 h after that push.

**Evidence label:** none (pre-registration). No forecast, ranking or rule-8 label changed.

Research and simulation only. Not clinical or drug-development guidance.
