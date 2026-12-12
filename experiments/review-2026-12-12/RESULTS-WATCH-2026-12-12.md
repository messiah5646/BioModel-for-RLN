# Results watch, 2026-12-12 (descriptive; no outcome read, nothing scored)

Checked through the ClinicalTrials.gov API (v2) on 2026-12-12 for the 38 trials in `experiments/g1-reasoning/trials.txt` (the union of the W1, W1-SLE and W3 freezes).

- Count: **0 of 38** have results posted on ClinicalTrials.gov (query: these 38 NCT IDs AND a results-first-posted date; 0 matches).
- Count: 15 of 38 are past recruitment (COMPLETED, TERMINATED or ACTIVE_NOT_RECRUITING). The other 23 are recruiting or not yet recruiting.
- Five trials have a primary completion date that has already passed, so a topline may exist outside the registry (congress abstract, company report):

| NCT | Trial | Status | Primary completion | Before the earliest freeze (2026-11-21)? |
|---|---|---|---|---|
| NCT04643470 | zanubrutinib, LN, phase 2 | Completed | 2024-02-26 | yes |
| NCT07044115 | MIL62, LN, phase 1b/2 | Active, not recruiting | 2025-01-16 | yes |
| NCT05810948 | efgartigimod, LN (China), phase 2 | Completed | 2025-07-02 | yes |
| NCT05268289 | iptacopan, LN, phase 2 | Terminated | 2026-03-19 | yes |
| NCT05039840 | SAR441344, SLE, phase 2 | Completed | 2026-09-04 | yes |

- PubMed (2026-12-12): no article reporting results for zanubrutinib, efgartigimod or iptacopan in lupus nephritis (searches "zanubrutinib lupus nephritis", 0 hits; "efgartigimod lupus nephritis", 0 hits; "iptacopan lupus nephritis", 2 hits, both reviews of other kidney diseases). Conference abstracts and company reports were not searched.

What this means: these five are the trials most likely to have a public topline that a forecaster, human or model, could have seen before the freeze. `experiments/g1-reasoning/AMENDMENT-G1-scoring-blinding.md` already excludes any trial with a public topline dated on or before 2026-12-04 at scoring time; the same check should be run for these five before any W1, W3 or REC1 look, and the result written here. Re-run this watch before every scoring look and before the Zenodo deposit.
