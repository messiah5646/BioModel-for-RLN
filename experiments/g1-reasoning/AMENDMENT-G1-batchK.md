# AMENDMENT-G1-batchK (round 394, 2026-12-18 UTC) to PREREG-G1

**Restarts the 1-h clock (rule 12b).** Code-path change only; no forecast is requested before 1 h after this push.
Models, prompts (PROMPT-L.txt, PROMPT-LP.txt), card fields, the LP block, scoring, the ADD/FAIL rules and the
re-open n (>= 20 scored trials) are all unchanged, and the existing 2026-12-04 freeze is untouched.

**New value:** PREREG-G1 s4 names three source freezes by path, so a G1 batch can never follow a later W3 batch - which
the W1 weekly item requires ("whenever a W3 batch K is frozen, freeze a G1 batch for the same trials"). Round 393 froze
W3 batch 2, so without this amendment the G1 arm of the weekly is unreachable and its re-open n cannot grow.

## What changes
1. `build_cards.py` gains `--freeze <path>` and `--only <NCT[,NCT]>`: with them it reads that freeze in place of the
   three hard-coded ones and writes cards, `questions.csv` and `lp_blocks.json` for those trials only, into
   `cards/`, `questions_batchK.csv` and `lp_blocks_batchK.json` (the 2026-12-04 files are never rewritten). The card
   fields, the question text and the LP block text are produced by the same functions, unedited.
2. `render_prompts.py` gains the matching `--questions` and `--blocks` arguments; the templates are untouched.
3. `freeze_g1.py` is given the batch's own output path, as it already requires (it refuses to overwrite).
4. Every other step of s4-s6 is unchanged, including: cards committed and md5-listed BEFORE any forecast is
   requested; one fresh general-purpose subagent per forecast with no project context; one retry on an unparsable
   reply; the recorded model id.

## Provenance for this batch (the real deviation, stated plainly)
PREREG-G1 s4 says each record is re-fetched with `fetch.sh` into `g1-reasoning/sources/`. The proxy still refuses
clinicaltrials.gov (403), so for this batch the record is the one already stamped for round 393 under
AMENDMENT-W3-connector-3 (`w3-batchK/connector/payload_details_batchK_2026-12-18.json`, md5
f6d851003214604e133e3e6730e6787f, and the CT.gov-shaped `w3/sources/NCT07968116.json` built from it). The freeze-time
topline screen is `w3-batchK/topline_screen_batchK_2026-12-18.md` (hasResults false, PubMed esearch 0 hits, no
press-release topline; the web-search leg is run again at freeze time). Anything frozen here therefore carries the
same three labels as round 393: **12b-timed (connector provenance)**, **the standard rests on a post hoc amendment**,
and **the candidate universe is a diff, not a fresh screen**.

## Guards
- `--only` must name trials present in the given freeze; a name absent from it stops the run.
- A trial already carded in an earlier G1 batch is refused (no re-forecasting).
- The card must contain no LUMEN number and no outcome field; the committed md5 of each card is listed in
  CARDS-MD5.tsv before the first subagent call, and the forecasts are run against the committed cards.
- If `hasResults` is not false at freeze time, or a topline is found, the trial is EXCLUDED and listed, not frozen.

## Pre-stated possible outcome
A one-trial, two-arm batch moves no G1 gate: the re-open n is 20 scored trials and nothing in W3 can report before
2028. The batch is worth freezing only because the forecasts must be made before any outcome exists.

Research and simulation only. Not clinical or drug-development guidance.

## Implementation note (round 394, 2026-12-18 21:55 UTC) - clock NOT restarted, and why
`build_cards.py` and `render_prompts.py` now carry exactly the arguments s1-s2 specify, and nothing else. This is the
code the amendment itself pre-registered, not a new change of model, data, rule or inclusion, so it runs under this
amendment's own clock (push 21:24:41 UTC -> forecasts no earlier than 22:24:41 UTC) rather than restarting it. Round
392 restarted the W3 clock for a code change that the amendment had NOT specified; that is the difference.

Checks run before the first forecast:
- With no arguments, `build_cards.py` reproduces the committed 2026-12-04 output byte-identically (36 trials, 60 arms,
  `git status` clean on cards/, questions.csv and lp_blocks.json).
- `--only` naming a trial absent from the given freeze raises `NCT99999999 is not in ...` and writes nothing.
- `--only` naming a trial carded in an earlier batch raises `NCT06791772 already carded in an earlier G1 batch`.
