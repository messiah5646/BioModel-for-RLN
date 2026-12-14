# How far LUMEN can go on open data, and what would move it further

*2026-12-12, written for an outside reviewer. Numbers from `experiments/review-2026-12-12/` (post hoc, descriptive).*

## Where it stands
- The headline (pooled relative effect beats "no effect", time-forward) holds in direction at 50 trials, with a trial-level CI that touches 1 (ratio 0.72, 0.52 to 1.01).
- No single trial reverses it, in either stratum or combined (`robustness_output.txt`).
- In LN alone most of the gain comes from one drug: rebuilding every forecast without voclosporin's two trials (AURORA, AURA-LV) moves the LN ratio from 0.77 to 0.95, close to no gain over null (corrected 2026-12-14; the first figure, 1.12, held the forecasts fixed). The SLE and combined results survive dropping any one molecule (worst 0.74 and 0.76).
- To show the observed combined ratio with 80% power would need roughly 100 time-forward trials (90 in SLE alone, 120 in LN alone), against 50 now. The noise floor (combined IV-MSE 0.096 against 0.161 for pooled) leaves little room for any forecaster at this n.

## What is binding, in order
1. **Number of trials.** ClinicalTrials.gov has about 60 randomised lupus trials with posted arm results that the pipeline can rebuild; 15 are LN. More rounds of analysis on the same table cannot add information; they only add looks (96 PREREGs so far, `docs/TEST-LEDGER.md`).
2. **Outcome lag.** 0 of 38 frozen trials have posted results (watch of 2026-12-12). The reporting-lag projection (§3.3) puts most decision looks after 2030.
3. **Independence of the record.** The freezes are dated only by this repository's git history until they are deposited with a DOI.
4. **Outside judgement.** No nephrologist or trial statistician has reviewed the work.

## What would move it, and who can do each step
| Step | What it adds | Needs |
|---|---|---|
| Zenodo or OSF deposit of the frozen files and `FROZEN-MD5.tsv` | an outside timestamp, so the prospective record counts | Thomas (account, licence choice) |
| Two outside readers (`docs/REVIEWER-PACK-LUMEN.md`) | the first check by people with domain training | Thomas |
| Add congress-abstract arm results for trials that never posted to ClinicalTrials.gov (EULAR, ACR, ASN, under a new PREREG) | perhaps 20-40 more trials; still open data, but hand-extracted, so a second extractor is needed | a new PREREG; an outside extractor for agreement |
| Patient-level data from vivli.org, YODA or TrialShare/ImmPort lupus studies | covariate-level models that trial summaries cannot support | a data-use agreement in Thomas's name; breaks the open-data-only rule, so it would be a separate track |
| Outside prospective scoring (CT Open challenge or a partner's held-out trials) | a test no one in this project can tune | Thomas |
| New frozen batches as trials register (`freeze_w3.py --batch K`) | more prospective records, so looks become reachable sooner | the loop (already scheduled) |

Until the first three happen, more modelling on the current table is unlikely to change any label in the paper.
