# G1 batch K - result (round 396, 2026-12-18)

Under AMENDMENT-G1-batchK (pushed 21:24:41 UTC; card built 22:54, forecasts 22:55-22:58, i.e. after the 1-h clock).

## What was frozen
One trial, two active arms: **NCT07968116** (WD-890, oral TYK2 inhibitor, active SLE, SRI-4 proportion at week 32,
3 arms, n 100), the trial frozen in W3 batch 2 at round 393. Six fresh general-purpose subagent calls with no project
context: 3 replicates each for L (card only) and LP (card + LUMEN's pooled prior), all six parsed, 0 problems,
`knows_result` "no" in all six.

| forecaster | arm | p_positive (median) | logOR_point | 50% interval | 95% interval |
|---|---|---|---|---|---|
| L | WD-890 6 mg BID | 0.79 | 0.68 | 0.20 to 1.18 | -0.70 to 2.10 |
| L | WD-890 12 mg QD | 0.76 | 0.60 | 0.15 to 1.08 | -0.75 to 2.05 |
| LP | WD-890 6 mg BID | 0.74 | 0.45 | 0.10 to 0.82 | -0.60 to 1.55 |
| LP | WD-890 12 mg QD | 0.74 | 0.42 | 0.07 to 0.78 | -0.63 to 1.50 |

LUMEN's own frozen forecast for the same arms (round 393): M1 0.313, sd 0.170.

**Descriptive only, n 1 trial:** given LUMEN's prior, the reasoning forecaster moves its point estimate from about 0.64
to about 0.44 - between its own unanchored estimate and LUMEN's 0.313 - and roughly halves its interval width, while
`p_positive` barely moves (0.79/0.76 -> 0.74/0.74). Both forecasters cite deucravacitinib's PAISLEY result as the class
precedent and the ~33 per arm as the dominant uncertainty. **Nothing is scored and no gate moved:** G1's decision look
needs >= 20 scored trials and this trial cannot report before 2028.

## Disclosures
1. **The output file is cumulative, not batch-only.** `freeze_g1.py` reads every card in `prompts/`, so
   `frozen_G1_batchK_2026-12-18.json` holds 37 trials and 124 records, not 1 and 4. The script had to run unchanged,
   so this was not avoidable here. The 120 records from the 2026-12-04 batch are **byte-identical** to
   `frozen_G1_2026-12-04.json`, which is itself untouched - that identity is a reproducibility check on the earlier
   freeze. Scoring must take the new trial's 4 records from this file and the rest from the earlier one, never both.
2. **`_meta.model_configured` says `claude-opus-5-5`,** a string fixed in the script at the 2026-12-04 run. These six
   forecasts ran on this session's model, **claude-opus-5** (Agent tool, general-purpose, no override). The field is
   wrong for the batch-K records and is corrected here rather than edited into a write-once freeze.
3. **Provenance.** The card comes from a `get_trial_details` re-read at 22:53 UTC (stamped in the batch-K connector
   manifest), needed because the round-393 payload omits officialTitle, masking and the eligibility text the card
   requires. The eligibility text was transcribed verbatim for its first 1789 characters, of which the card uses 1500,
   and truncated after. So the three round-393 labels carry over: 12b-timed (connector provenance), a standard resting
   on a post hoc amendment, and a candidate universe that is a diff rather than a fresh screen.
4. Tool-less behaviour of the subagents cannot be fully verified from the returned text (PREREG-G1 s10a); each reply
   was a bare JSON object and reported 0 tool uses.

Freeze md5 8907b1e88f0fd9b4084ca36a48b746ba, appended to FROZEN-MD5.tsv. Card md5 faf765a1953b494ec4487ed6ae4dc3af,
committed before any forecast (commit 3f56a43).

**Follow-up (round 397, 2026-12-19).** Disclosure 2 above (the hard-coded `_meta.model_configured`) is now fixed for
future batches by ADDENDUM-G1-model-field.md: every forecast record carries a `model` field from the committed
sidecar MODEL-MAP.tsv, and `freeze_g1.py` refuses any batch whose trials are not in that map. The two existing
freezes are write-once and unchanged, so `frozen_G1_batchK_2026-12-18.json` still reads `claude-opus-5-5` in
`_meta.model_configured`; the correct value for its 4 new records is `claude-opus-5`, carried by the map.
