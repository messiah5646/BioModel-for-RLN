# Round 396 - G1 batch K frozen: 1 trial, 2 arms, 6 forecasts (2026-12-18)

**Branch:** rounds-70-72. **Item:** W1 weekly, G1 half, under AMENDMENT-G1-batchK (round 394).

**New value:** the G1 arm of the weekly item has not run since 2026-12-04, and this is the first G1 batch to follow a
W3 batch. It also produced an unplanned check: re-running the freeze reproduced all 120 earlier records byte-identically.

## Result
Frozen forecasts for **NCT07968116** (WD-890, oral TYK2 inhibitor, active SLE, SRI-4 at week 32, n 100), two active
arms, from six fresh tool-less general-purpose subagents (3 replicates each for L = card only and LP = card + LUMEN's
pooled prior). All six parsed, 0 problems, `knows_result` "no" throughout.

| forecaster | arm | p_positive | logOR_point | 95% interval |
|---|---|---|---|---|
| L | 6 mg BID | 0.79 | 0.68 | -0.70 to 2.10 |
| L | 12 mg QD | 0.76 | 0.60 | -0.75 to 2.05 |
| LP | 6 mg BID | 0.74 | 0.45 | -0.60 to 1.55 |
| LP | 12 mg QD | 0.74 | 0.42 | -0.63 to 1.50 |

LUMEN's own frozen forecast for those arms is M1 0.313 (sd 0.170). Descriptively, giving the reasoning forecaster
LUMEN's prior moves its point estimate from about 0.64 to about 0.44 - between its own estimate and LUMEN's - and
roughly halves the interval width, while `p_positive` barely moves. **n 1 trial, nothing scored, no gate moved:** G1's
decision look needs >= 20 scored trials and this trial cannot report before 2028. **Evidence label: Hypothetical**
(a single frozen prediction, by construction not yet testable).

## Disclosures
1. The freeze is **cumulative**: `freeze_g1.py` reads every card in `prompts/`, so the file holds 37 trials and 124
   records rather than 1 and 4. The script had to run unchanged. The 120 earlier records are byte-identical to the
   untouched `frozen_G1_2026-12-04.json`; scoring must take the new trial from this file and the rest from that one.
2. `_meta.model_configured` reads `claude-opus-5-5`, a string fixed in the script at the 2026-12-04 run. These six
   forecasts ran on **claude-opus-5** (Agent tool, general-purpose, no override). Corrected here, not edited into a
   write-once freeze.
3. The card came from a `get_trial_details` re-read at 22:53 UTC (stamped), because the round-393 payload omits
   officialTitle, masking and eligibility text; the eligibility text was transcribed verbatim for 1789 characters, of
   which the card uses 1500. The three round-393 labels carry over.
4. Tool-less behaviour cannot be fully verified from the replies (PREREG-G1 s10a); each was a bare JSON object with 0
   tool uses reported.

Freeze md5 8907b1e88f0fd9b4084ca36a48b746ba (appended to FROZEN-MD5.tsv); card md5 faf765a1953b494ec4487ed6ae4dc3af,
committed before any forecast (3f56a43).

Research and simulation only. Not clinical or drug-development guidance.
