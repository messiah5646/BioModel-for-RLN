# Round 171 — W3 batch 1 is frozen: 17 new lupus trials get write-once forecasts before any of them reports

**Date:** 2026-11-28 (scheduled run, ~15:25–15:40 UTC). **Item:** W3 (PRIORITY section; `[doing: PREREG ec6a487]`, PREREG ≥ 1 h old, so this run does the freeze under rule 12b). Not an audit round.

**Decision this can change:** whether any rule-8 settlement (CAL1 FAIL, O1 INCONCLUSIVE, O2 FAIL, O3 INCONCLUSIVE, the early-read-out rule) can ever reopen. If the batch-1 freeze is written with all PREREG-W3 section 5 fields → the pooled prospective set P grows from 21 to 38 trials and the re-open n in PREREG-W3 section 8 can be reached in later years. If the freeze can't be made (a result already exists, or fields are missing) → those trials are listed as excluded, and LUMEN keeps printing the settled lines with a smaller P.

## What was done (in order, each step a separate commit)
1. **Registry re-screen** (`d7c15b1`). I re-fetched 17 CT.gov v2 records through `fetch.sh` (manifest `w3/sources/MANIFEST.tsv`). **hasResults was false for 17/17.** 16 trials are recruiting or not yet recruiting. The one other, NCT07678203, is active-not-recruiting with primary completion 2027-01. A PubMed esearch on each NCT number found **0 hits for all 17**. No topline was found, so **0 were excluded**. Targets come from the registry text only (`w3_targets.csv`): TYK2 (TQH3906) and BAFF-R (ESG206) are named there, CD40L and IFNAR come from molecules already in the tables (dapirolizumab, anifrolumab), and the other 13 are `unknown`.
2. **Script before first real run** (`181448c`). `freeze_w3.py` was committed with `--selftest` passing. The selftest checks the assurance formula against 200,000 simulated trials (gap < 0.005), the visit-week parser, the C0-slot filter and the REC1 functions. All model code is imported unchanged (`freeze_rec1`, `run_o1`, `run_o2`, `run_o3`, `lumen.candidates`, `lumen.layers.drug_effect`). Input md5s equal the PREREG list.
3. **Freeze** (`da433de`). Wrote `w3/frozen_W3_batch1_2026-11-28.json` once (md5 `037d1bbf…`, added to FROZEN-MD5.tsv). A re-run was identical apart from stamps, and the git status stayed clean. 21 tests pass. **PREREG push 13:28:35Z → freeze 15:28:05Z, a gap of 2 h 00 m.**

## What is frozen per trial (PREREG-W3 s5)
Each trial gets: the shipped M1 pooled prior (mean, sd, interval); M0; P1 and B; REC1 competitors a/b/c (w 0.26 taken from the REC1 freeze); O1a and O1b; O3 P1 using the registry phase; O2 R1/B1/B2 control-rate predictives for LN and SRI-4; assurance; and C0 slots (earlier registered visits on the same endpoint). BICLA trials get no O2 field, because there is no BICLA control pool (same as the O2 freeze). Section-4 exception: **assurance is also frozen for the 21 W1/REC1 trials**, taken from their frozen M1, v and se_ant. Nothing else was back-filled.

Cross-checks:
- The O2 R1 SRI-4 control-rate predictive is mean logit −0.3266, true-rate 95% 0.067–0.878. This is **exactly** the value in `frozen_O2_2026-11-27.json`.
- The M1 pooled SRI-4 prior is 0.313 (sd 0.170), the same as the W1-SLE freeze.

## Numbers (descriptive forecasts, not results)
| | SRI-4 (11) | BICLA (3) | LN CRR (3) |
|---|---|---|---|
| M1 pooled log OR (sd) | 0.313 (0.170) | 0.259 (0.237) | 0.319 (0.307) |
| B printed base rate | 0.74 | 0.66 | 0.62 |
| assurance range | 0.06–0.49 | 0.12–0.34 | 0.06–0.16 |

- **Median assurance is 0.14 over the 17 trials.** That is the forecast probability that a trial shows a significant benefit (one-sided z > 1.96, each arm vs control, enrolment split equally across arms), taken over the shipped prior.
- Highest: nipocalimab phase 3, n 600, assurance 0.49. Lowest: allogeneic MSC LN, n 20, assurance 0.06.
- The 21 W1 trials range from 0.06 to 0.42.
- **Hypothetical.** Assurance comes from a prior whose calibration is not shown (CAL1 FAIL, n 50 trials). It is a frozen prediction to be scored, not a finding.

**Plain reading:** If LUMEN's pooled prior is right, most of these trials are too small to show a significant effect of the size past lupus drugs have had. Past lupus drugs average an OR of about 1.37 on SRI-4. Whether that pessimism is calibrated is exactly what W3 scoring will test.

## What this changes
- **The pooled prospective set P is now 38 trials (21 + 17)** with frozen M1/B forecasts. The PREREG-W3 section 8 looks count scored trials that carry the needed fields:
  - O1/O3 fields are frozen for **25** trials (8 W1-SLE + 17 W3), against a look n of 50.
  - O2 fields are frozen for **19** trials (5 W1-SLE SRI-4 + 14 W3), against a look n of 20.
  - CAL1 fields are frozen for 38 trials, against a look n of 50.
- No look is reachable now. **0 of the 38 have reported.** The accrual projection from round 169 still applies: earliest O2 look around 2028–29 (Hypothetical).
- **The rule-8 settlements stay closed.** No verdict or label changed this round.

## A problem found (my own code)
`freeze_w3.py` asserts that the eligible set equals the 17 batch-1 trials, and it writes `round 171` into `_meta`. That means PREREG-W3 section 4's instruction to run "freeze_w3.py unchanged" for later batches can't be followed as written. I've queued **W3b**, an amendment that adds a batch-K mode with the models unchanged. Batch-1 re-runs must stay write-once identical, and the 1-h clock applies. Until W3b lands, W1 weekly runs re-catalogue but do not freeze new trials. Without this fix, W3 can't grow past 38 trials, so it does pass the decision gate.

## Evidence labels
- Batch-1 freeze, 17 trials, 0 excluded: count/procedural (stated plainly, per R-20261128-4).
- Assurance and the other forecast values: Hypothetical (unscored predictions).
- "Verifiably pre-registered" (PREREG-W3 s10) will apply to these 17 if every outcome fetch happens after 15:28:05Z. Right now no outcome exists.

## Comparisons made
0 decision comparisons and 2 reproduction cross-checks (O2 R1 vs the O2 freeze, M1 vs the W1-SLE freeze), both exact.

## Sources
- ClinicalTrials.gov API v2 per-study records (17), `experiments/lumen-bench/prospective/w3/sources/`.
- PubMed E-utilities esearch (NCT numbers).
- PREREG-W3 `ec6a487`; catalogue `e8205db`; REC1 freeze `frozen_REC1_2026-11-28.json`; O2 freeze `frozen_O2_2026-11-27.json`.

Research and simulation only. Not clinical or drug-development guidance.
