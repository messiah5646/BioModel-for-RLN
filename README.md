# BioModel-for-RLN (LUMEN)

**LUMEN** is an open, self-auditing forecaster for lupus nephritis (LN) and SLE trial results, built only from public
ClinicalTrials.gov data. Its main finding so far is negative: the pooled relative effect of earlier trials is the forecaster
to beat, and mechanism-based, learned and refined models have not been shown to beat it. A learned biology "world model"
(JEPA-style) remains the long-term aim, but only behind that bar; the first learned virtual-cell test failed (round 142).

> **How this work was done.** Most of the analyses, code, audits and text were produced by an autonomous AI coding agent
> running on a schedule under written rules (`AUTONOMOUS-QUEUE.md`, `CLAUDE.md`); every step is in the git history.
> [AUTHOR ROLE: one sentence by T. Raju on his role.]
>
> Research and simulation only. Not clinical or drug-development guidance.

## Start here

- **One-page summary for a reviewer:** [`docs/REVIEWER-PACK-LUMEN.md`](docs/REVIEWER-PACK-LUMEN.md)
- **Paper draft:** [`docs/PREPRINT-draft-LN-forecasting.md`](docs/PREPRINT-draft-LN-forecasting.md) (supplement and changelog beside it)
- **Every pre-registered test and its verdict:** [`docs/TEST-LEDGER.md`](docs/TEST-LEDGER.md)
- **Current state:** [`docs/where-this-stands.md`](docs/where-this-stands.md)
- **Frozen prospective forecasts:** `experiments/lumen-bench/prospective/` and `experiments/g1-reasoning/`, checksums in
  `experiments/lumen-bench/prospective/FROZEN-MD5.tsv`; corrections policy in `experiments/lumen-bench/prospective/ERRATA.md`

The active work is on branch `rounds-70-72` and its descendants; `main` holds early rounds only.

## Reproduce

```
pip install -e .            # numpy, pandas, scipy
lumen verify                # md5 of every frozen input
lumen repro                 # rebuilds the offline decision results from git in fresh worktrees
bash scripts/reproduce_paper.sh   # frozen-file check, headline CIs, robustness, ledger in one command
python -m pytest -q         # reproduction and write-once tests
python3 experiments/review-2026-12-12/tf_check.py experiments/lumen-bench/timeforward/rt1_predictions.csv
                            # confidence intervals on the headline time-forward comparison
```

Package versions are not pinned yet (see the reproducibility checklist in `docs/rounds/review-2026-12-12-outside-review-prep.md`).

## Two tracks, kept apart

1. **Trial forecasting (the paper).** Pooled prior, time-forward scoring, calibration, frozen prospective record.
2. **Mechanistic simulation (exploratory).** The six-state disease model and the BQ-series simulations of drug classes
   (rounds 268 onward) are Hypothetical, simulation-only and not part of the paper's claims. The paper's own finding is
   that mechanistic simulation did not predict LN trial outcomes.

## Repository layout

```
lumen/            # installable package: forecaster, gates, provenance, scoring, CLI
experiments/      # one folder per test: PREREG, script, result
data/             # inputs (large/raw data gitignored)
docs/             # paper draft, reviewer pack, test ledger, round docs, state summaries
scripts/          # utilities (for example build_ledger.py)
tests/            # unit, reproduction and write-once tests
notebooks/        # exploratory analysis
```

Design docs and a dated build log are mirrored in Notion (project hub: *BioModel-for-RLN*).

## Licence

[LICENCE: to be chosen by T. Raju. Until a licence file is added, others may read but not legally reuse this code or data.]
