# LUMEN write-once prospective forecasts for unreported lupus trials (frozen 2026-11-21 to 2026-12-04)

This archive time-stamps forecasts that were committed to a public git repository **before** the trials reported.
Its only purpose is to give those forecasts a dated, citable, immutable copy (DOI), so that anyone can later score them
against the published results and check that nothing was changed after the fact.

**What is frozen.** Forecasts of the primary-endpoint effect (log odds ratio, active arm vs control) for 38 randomised
lupus trials that had not reported when frozen (22 SLE trials on SRI-4 or BICLA, 16 lupus nephritis trials on complete
renal response), from:

| file (under `experiments/`) | frozen (first commit, UTC) | content |
|---|---|---|
| `lumen-bench/prospective/w1/w1_frozen_2026-11-21.json` | 2026-11-22 a9bca2a | 13 LN trials, LUMEN pooled/anchored prior |
| `lumen-bench/prospective/w1-sle/frozen_2026-11-26.json` | 2026-11-26 a803568 | 8 SLE trials, M0 null / M1 pooled prior |
| `lumen-bench/prospective/w1-sle/frozen_O1/O2/O3_2026-11-27.json` | 2026-11-27 | three heterogeneity / control-rate / phase refinements |
| `lumen-bench/prospective/rec1/frozen_REC1_2026-11-28.json` | 2026-11-28 7f1e1af | 21 trials, three recalibrated P(benefit) competitors |
| `lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json` | 2026-11-28 da433de | 17 new trials, all competitors, plus **assurance** (P of a statistically significant win) for all 38 |
| `g1-reasoning/frozen_G1_2026-12-04.json` | 2026-12-04 dc1026d | blind reasoning-model forecasts (card only, and card + LUMEN prior), 36 trials, with every raw reply in `g1-reasoning/raw/` |
| `lumen-bench/prospective/r90_frozen.json` | 2026-11-22 a9bca2a | 3 week-104 extension read-outs, frozen before reading the published papers (not blind to the week-52 results) |

`FROZEN-MD5.tsv` lists the md5 of each file as first committed (append-only). `BUNDLE-MANIFEST.tsv` lists every file in this
archive with md5, sha256 and the commit that first added it. Every frozen file in this archive matches its first-commit md5.

**How to check.** (1) `md5sum` each frozen file and compare with `FROZEN-MD5.tsv`. (2) In the public repository
(github.com/messiah5646/BioModel-for-RLN, branch `rounds-70-72`), `git log --diff-filter=A -- <path>` shows the date each file
first appeared. (3) Pre-registrations (`PREREG-*.md`) define the scored event, the scoring rule and the decision thresholds
before any outcome was read. (4) `preprint` files describe the method and the retrospective results (draft v0.4.0).

**What it is not.** Not clinical or drug-development advice. Forecasts use open, arm-level registry and literature data only.
The analyst had seen some trial headlines before the retrospective work; the frozen forecasts here are the fully blind part.
A power analysis in the preprint says this record can only detect gross miscalibration for several years.

**Outside scoring.** `submission/ct_open/` maps the frozen numbers into the answer format of the CT Open live
trial-outcome challenge (arXiv 2604.16742) without any new forecasting.

Licence: CC BY 4.0 (see the deposit record). Cite the DOI of this deposit and the repository commit named in the zip file name.
