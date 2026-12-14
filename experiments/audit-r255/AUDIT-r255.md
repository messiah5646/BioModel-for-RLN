# AUDIT round 255 (rule 10) of rounds 251-254 + reviewer flags R-20261208-1..4, RT-20261208-1

**New value:** corrects an over-stated headline (BQ2/BQ4-C trial-size gains) by showing they depend on an assumed S4 share; closes the gated-delivery line in rule 8.

## Verdict: PASS with one substantive correction (R-1)
- **R-1 (substantive).** BQ2 "stratify first" and the BQ4-C "marker halves n" both assumed an S4 (kidney-local loop) share of 1/3. No S4 case is confirmed in open data (r241, r243). Sweep (experiments/bq2-regimen/s4_share_sweep.py -> s4_share_sweep.json), n per arm all-comers (D1) vs marker-stratified (D2):

| S4 share | linear D1/D2 | threshold D1/D2 |
|---|---|---|
| 0 | 10/10 | 10/10 |
| 0.1 | 16/11 | 17/12 |
| 0.2 | 24/14 | 26/15 |
| 0.25 | 29/15 | 32/16 |
| 0.3 | 34/17 | 38/18 |
| 1/3 | 38/18 | 43/19 |

  The marker halves n only at S4 share >= 0.3 (linear) / >= 0.25 (threshold). "S4 0/64 vs 64/64" is true by construction of the declared C13 loop, not evidence. Qualified in: DISCOVERY-REGISTRY (BQ4 line), BIG-QUESTIONS, DECISION_LOG, CURRENT_PRIORITIES, RESULT-BQ2-AC (+Amendment), RESULT-BQ4-BD, rounds 242 and 247. No verdict label changed; the verdicts are now conditional.
- **R-2.** Gated-delivery stop line added to rule 8.
- **R-3.** BQ4 part A relabelled 12b-timed (earlier look: evidence pack at PREREG + 5 min, 6/8 records); r244 wording qualified; rule 12b now forbids literature harvests on a PREREG's question inside its 1-h window.
- **R-4.** G13/BQ1/BQ2/BQ3 queue items marked done with round + hash; analyse_bq2.py stamping left as todo T-r255.
- **RT-1.** PMID 41612420 supplement (PMC12857108): no open licence recorded in PubMed; PMC refused by proxy; connector gives no supplements. BQ1 stays parked; stop condition applies.

## Rounds 251-254 checks
- No change under lumen/ or tests/ since r250 (git diff empty).
- r253 numbers re-read from arms.tsv: NOBILITY obinutuzumab 22/63 -> 26/63, placebo 14/62 -> 14/62 (weeks 52 -> 104): match round doc.
- **12b timing note (r253):** BQ5 connector searches started ~13:53:35 UTC, about 20 s before PREREG-BQ5 + 1 h (12:53:55). The verdict and commit (8ffd92c, 13:54:31) came after the hour. Recorded as a minor timing slip; the verdict (UNDERPOWERED, 2 arms) does not depend on it.
- Out-of-PREREG searches (TULIP-LN, AURORA) in r253 were not used: confirmed.
