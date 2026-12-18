# Round 394 - PREREG: a G1 batch can follow a later W3 batch (2026-12-18)

**Type:** pre-registration (no result). **Branch:** rounds-70-72. **Item:** W1 weekly, G1 half.

**New value:** PREREG-G1 s4 names its three source freezes by path, so the G1 arm of the weekly item ("whenever a W3
batch K is frozen, freeze a G1 batch for the same trials") could not run after round 393's batch-2 freeze. This
amendment makes that arm reachable without touching prompts, card fields, scoring or the re-open n.

## What was pre-registered
`experiments/g1-reasoning/AMENDMENT-G1-batchK.md`: `--freeze` and `--only` arguments for `build_cards.py`, matching
arguments for `render_prompts.py`, separate batch output files so the 2026-12-04 files are never rewritten, and
everything else in s4-s6 unchanged - cards committed and md5-listed before any forecast, one fresh tool-less
subagent per forecast, one retry on an unparsable reply, model id recorded.

**The real deviation, stated plainly:** s4 requires `fetch.sh` for each record and the proxy still refuses
clinicaltrials.gov (403), so this batch uses the record already stamped for round 393 under
AMENDMENT-W3-connector-3. Anything frozen here carries the same three labels: 12b-timed (connector provenance), a
standard resting on a post hoc amendment, and a candidate universe that is a diff rather than a fresh screen.

**Pre-stated possible outcome:** a one-trial, two-arm batch moves no G1 gate (re-open n is 20 scored trials, and
nothing in W3 can report before 2028). It is worth freezing only because the forecasts must exist before any outcome
does.

**Rule 12b:** code-path change, so the clock restarts with this push; the card is built and the subagents are called
no earlier than 1 h after it.

**Evidence label:** none (pre-registration). No forecast, ranking or rule-8 label changed.

Research and simulation only. Not clinical or drug-development guidance.
