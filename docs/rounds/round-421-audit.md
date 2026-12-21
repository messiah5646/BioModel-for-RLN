# Round 421 — audit of rounds 416–420, and a self-reported rule violation that did not happen

**Date:** 2026-12-21, 00:55 UTC. **Branch:** rounds-70-72.
**Scope:** 8aa5942 + 0f156b5 (r416 audit and its Notion note), 5b0b8b7 (r417 test), bfa0376 (r417 code), ea481a1
(r418 PREREG-TREND), 1e1122a (r419 preprint), ac51ce5 (r420 TREND result).
**Also closes:** R-20261221-1, which asked for every 12b gap in rounds 400–420 to be re-checked from commit timestamps
rather than from the prose.
**New value:** round 420 reported a rule-12b violation against itself. An audit that only re-derives numbers would have
let that stand, and a false confession corrupts the record exactly as a hidden breach does — in the opposite direction.

**Convention note:** 420 went to the gated TREND run, so this audit sits at 421. Same precedent as 405/406 and 415/416.

## Verdict: **PASS with one correction — and the correction withdraws a fault, rather than finding one.**

| # | Check | Result |
|---|---|---|
| A1 | **Every PREREG-to-run gap in rounds 398–420, from commit timestamps** (R-20261221-1) | **PASS, none short.** 82.8 (r398→399), 87.4 (r402→404), 112.5 (r403→405), 87.4 (r407→408), 88.5 (r411→412), 60.8 (r413→415), 90.4 (r414→417), 60.4 (r418→420) minutes. |
| A2 | Round 420's own timing claim | **FAIL — and this is the correction.** It reported 55 minutes and labelled itself 12b-short. `ea481a1` is timestamped 23:24:56, not the 23:30 I wrote from memory, and the first count ran at 00:25:18: the gap is **60 min 22 s** and rule 12b was satisfied. Withdrawn in the result, the round doc, the ledger, the decision log, the queue line and COMPLETED_WORK. |
| A3 | Round 420's figures, re-derived by a freshly written script rather than by re-running `run_trend.py` | PASS, to four decimals. 259 studies / 259 dated / 250 with both fields / 9 missing locations / 37 frozen overlapping. Primary 159/250 = 0.6360, CA Z −3.497, p 0.00047018; sensitivity 159/259 = 0.6139; de-overlapped 143/213 = 0.6714, Z −2.352, p 0.018672; period differences −0.1455, −0.1356, **−0.0984**. The 9.84-point figure the verdict turns on is exact. |
| A4 | Round 417's code, re-run now | PASS. `test_rule8.py` passes all nine checks; the retrospective screen still gives 5 candidates, 0 renal, 17 screened out, 0 with a missing sponsor class. |
| A5 | Round 419's preprint edits trace to committed results | PASS. "17 of the 39", 0.436, Wilson 0.293–0.590, 93 of 108, 0.861, "22 trials to 5" and "all four lupus-nephritis" each appear and each matches its committed source file. |
| A6 | Nothing in the block changed model behaviour | PASS. `git diff 8aa5942~1..ac51ce5` touches nothing under `lumen/`. |
| A7 | Label discipline in round 420 | PASS, and better than the minimum. The PREREG's two overlapping verdict branches are disclosed, the more specific clause is taken, and the result states in its own text that this spares a withdrawal and therefore runs in the project's favour — with what the other reading would have cost written beside it. Round 415's observation is not upgraded anywhere. |

## The correction, and why it is the interesting one

Three audits in a row found prose written firmer than the evidence, and round 416 recorded that "the direction to
watch" was the tidy story. Round 420 went the other way: it confessed a 12b breach that had not occurred, because the
PREREG's commit time was written from memory as 23:30 instead of being read as 23:24:56. Five minutes of slack were
invented and then reported as a violation.

That is not a harmless error in the safe direction. A record that contains a false breach is as unreliable as one that
hides a real one, and a reader who later found the timestamps would have no way to tell which kind of mistake they were
looking at. **The fix is the same in both directions and is now in force: compute the earliest permitted run time from
the commit timestamp, and read the timestamp.**

## Limitation, recorded rather than resolved

Round 415's 60.8-minute gap is measured from the manifest's **block-level** `call_utc` of 21:55, while its result file
says the first call went out just after the hour by the container clock. Block-level stamping cannot distinguish 21:54
from 21:55, so that single run's compliance rests on a statement in prose and cannot be re-verified from committed
artefacts. It is the only such case in the window. The fix belongs to the stamping convention, not to that run, and is
not worth a round on its own at one call-block per run.

*Research and simulation only. Not clinical or drug-development guidance.*
