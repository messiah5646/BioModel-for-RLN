# Round 388 (2026-12-18, 14:23-14:25 UTC) - PREREG: one narrow, post hoc retry of the connector path

**Item:** R-20261218-2 (follow-up to the reviewer route RT-20261218-1). **Nothing was harvested in this round.**
Amendment: `experiments/lumen-bench/prospective/w3/AMENDMENT-W3-connector-2.md`, commit 5216fc2, pushed 14:25 UTC;
the run is in a slot at or after 15:25 UTC (the 15:53 slot).

**This amendment is post hoc and says so in its own section 0.** The relaxation was chosen after seeing which field
failed in round 387. It is defensible only because that field - the registry first-posted date - is recorded by
`catalogue_w3.py` into a column of `w3_candidates.csv` and read by none of its screening rules and no frozen field in
PREREG-W3 s5, which anyone can check in the unchanged script. The round-387 NOT-EQUIVALENT verdict is not withdrawn and
its permanent-blocked marking stands until this round returns a verdict.

**New value:** round 387 answered the broad question (not a drop-in replacement). This round answers the one that
decides the pipeline's fate: is the gap a real obstacle or a single unused column?

## What changed, and the guards against a rubber stamp
- Required fields 15 -> 14 (first-posted date dropped); control set swaps it for the study start date, which cannot
  change for a trial that has started. The >= 16 of 17 thresholds are unchanged.
- The payload must come from `get_trial_details`, one call per trial, all 17 batch-1 trials, transcribed as a field
  subset (long free-text omitted) - stated before the calls, because it is a weakening of the payload.
- `check_connector.py` md5 0215d242: the change is additive and gated behind `--relaxed`. Verified before the push:
  selftest PASS including a branch where a snapshot stripped of the first-posted date is NOT-EQUIVALENT on the default
  set and USABLE on the relaxed set; the default path re-run reproduces round 387 exactly (same verdict, same field
  counts, same control agreement); and the relaxed set run on the round-387 search payload STILL returns
  NOT-EQUIVALENT, so the relaxation by itself passes nothing.
- If the verdict is not USABLE, the item is closed rather than amended again.

## Next
Run `python3 experiments/lumen-bench/prospective/w3/connector/check_connector.py --relaxed --requery
experiments/lumen-bench/prospective/w3/connector/payload_details_2026-12-18.json --out
experiments/lumen-bench/prospective/w3/connector/connector_check_result_relaxed.json` after transcribing and stamping
the 17 `get_trial_details` payloads, in a slot at or after 15:25 UTC.

Research and simulation only. Not clinical or drug-development guidance.
