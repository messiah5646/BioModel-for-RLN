# Round 426 — the open corpus identifies almost no drug rank order, and target genetic support does not predict SLE trial effect

Date 2026-12-31. Requested by T: rank approved and late-stage SLE/LN drugs by expected benefit in
refractory patients, relative rankings only, flag untestable assumptions — "and find new things".

**New value (rule 9c):** two quantities no round has produced. (1) How much drug rank order the
frozen open corpus actually identifies — never asked, and it bounds every ranking the project could
ship. (2) Whether human genetic support for the target predicts relative effect *within* SLE — the
project has had no genetics axis at all (ledger section C does not list one).

## BQ31 — rank identifiability (PREREG-BQ31.md, experiments/bq31-refractory-ranking/rank.py)

Starting observation, verified this round: **`lumen forecast` returns the identical pooled prior
(logOR 0.34, OR 1.41, 95% 0.82-2.39) for every molecule** — checked for anifrolumab/IFNAR,
obinutuzumab/CD20 and voclosporin/calcineurin. This follows from round 116 (molecule/target
anchoring 31% worse than the pooled mean) and is not a bug. **The shipped forecaster cannot rank
candidates, and should never be presented as doing so.**

Method: Haldane log OR vs each arm's own control, latest week <= 104 per (trial, arm),
DerSimonian-Laird random effects per molecule, empirical-Bayes shrinkage to the corpus mean,
10,000-draw bootstrap rank intervals (seed 20261231). Endpoint families ranked separately.

| table | trials | arms | molecules | separated from corpus mean (abs z > 1.96) | rank-distinguishable pairs |
|---|---|---|---|---|---|
| LN renal response | 20 | 29 | 15 | 3/15 | **1/105** |
| SRI-4 | 40 | 80 | 31 | 6/31 | **0/465** |
| BICLA | 26 | 53 | 24 | 5/24 | **1/276** |

**Pre-registered prediction 1 (n_separated <= 4): FAILED in 2 of 3 tables** (6/31 in SRI-4, 5/24 in
BICLA; held only in LN at 3/15). The direction was right, the declared threshold was not. Recorded
as a failed prediction, not rounded into a pass.

**Pre-registered prediction 2 (distinguishable pairs < 20%): HELD, overwhelmingly.** Across the three
endpoint families **2 of 846 molecule pairs** (0.24%) have non-overlapping 95% rank intervals.

**Result: the open SLE/LN trial corpus does not identify a drug rank order.** Any 1..N league table
over this corpus — LUMEN's or anyone's — is reporting sampling noise as if it were drug ranking. The
only honest output is a small number of ordered **tiers**, and the conclusion rule fixed in the
PREREG makes that mandatory rather than a stylistic choice. **Evidence: Supported** (it is a property
of the committed corpus, computed, not assumed), n 162 arms / 70 trial records / 70 molecule entries.

Flagged, and untestable here: every arm is a trial-eligible population, not a refractory one.
Ranking for refractory patients needs the ordering to carry across, which the open data cannot test
(BQ10 r274, BLISS-LN n 446, is the only relapsed-vs-new-onset split).

## BQ32 / H-12 — genetic support (PREREG-BQ32.md, experiments/bq32-genetic-support/run_bq32.py)

Hypothesis: targets with human genetic association evidence for SLE have larger relative effects.
Established across indications for *approval* (class A); never tested as a graded within-disease
effect-size predictor. Source: Open Targets `MONDO_0007915`, `datatypeScores` id
`genetic_association`; **`clinical` and `literature` excluded** (the `clinical` datatype is built
from these very trials and would be circular). Target-to-gene map and the 40 gene scores were frozen
to `targets.tsv` / `ot_genetic_scores.tsv` before analysis. Unit = target, inverse-variance over
molecules, pre-shrinkage.

| table | n targets | Spearman rho | boot 95% CI | rho without TLR7/8 and TYK2 |
|---|---|---|---|---|
| SRI-4 (primary) | 23 | **-0.074** | -0.472 to 0.335 | **-0.240** |
| BICLA | 17 | +0.198 | -0.330 to 0.636 | **+0.010** |
| LN renal response | 12 | +0.116 | -0.468 to 0.628 | +0.116 |

Binary contrast (score >= 0.5 vs below): Mann-Whitney p 0.71 / 0.66 / 0.76; medians essentially
equal, and in SRI-4 and LN the *unsupported* group's median is slightly higher.

**Pre-registered prediction (rho > +0.3 in SRI-4, same sign in BICLA): FAILED.** The primary point
estimate is negative, the signs disagree between the two SLE endpoints, and every CI includes 0.
By the pre-registered conclusion rule the verdict is **INCONCLUSIVE**, not REFUTED (the SRI-4 CI
reaches 0.335, so +0.3 is not excluded). As declared before running, n 23 gives ~0.6 power at
rho 0.3, so this is **not** evidence of absence.

**The leak mattered, in the predicted direction.** PREREG-BQ32 declared that I had seen TLR7 (0.757)
and TYK2 (0.856) scores before pre-registering, and that enpatoran and deucravacitinib sit high in
both SLE tables. Dropping those two targets removes the whole positive signal in BICLA
(+0.198 -> +0.010) and pushes SRI-4 further negative (-0.074 -> -0.240). The pre-registered
sensitivity analysis is what makes this readable; without it the BICLA number would have looked
like weak support.

### Descriptive observation worth keeping (not a test)

Of the 32 mapped targets, 12 have any SLE `genetic_association` score and 8 score >= 0.5. **None of
the 8 is the target of an approved SLE or LN drug.** The three approved drugs' targets score
BAFF 0.000 (belimumab), IFNAR 0.211 (anifrolumab), calcineurin 0.039 (voclosporin) — and CD20
(obinutuzumab, the single largest relative effect in both SRI-4 and BICLA) scores 0.000. The
highest-scoring target with a drug in this corpus other than TYK2/TLR7 is IL-2R (0.638), whose three
molecules sit at or near the bottom of both SLE tables. **Label: Emerging (descriptive, n 32 targets,
one platform snapshot, post hoc).** It is consistent with the formal result and sharpens it: in SLE
specifically, human genetic support has so far tracked *disease* biology, not *druggable intervention
points*. Competing explanations not excluded: the genetically supported targets are harder to drug
or were dosed wrong; Open Targets scores are a 2026 snapshot; `max`-over-genes may understate
multi-subunit targets; approval depends on safety and trial design, not effect size alone.

## Decision line (rule 7)

- LUMEN ships **tiers, never a 1..N ranking**, over this corpus. BQ31 is the citation.
- H-12 is added to `docs/DISCOVERY-REGISTRY.md` as an **open, underpowered** entry with a re-open
  condition (below). Genetic support is **not** added as a LUMEN ranking input.
- Re-open H-12 at: >= 40 targets with both a trial effect and a genetics score (about +17 targets,
  reachable as SLE pipeline trials report), or a within-target dose-response test that separates
  "wrong target" from "wrong molecule".

## Files

- `experiments/bq31-refractory-ranking/` — PREREG-BQ31.md, rank.py, rank_*.csv, rank_result.json
- `experiments/bq32-genetic-support/` — PREREG-BQ32.md, targets.tsv, ot_genetic_scores.tsv,
  run_bq32.py, pairs_*.csv, result_bq32.json

*Research and simulation only. Not clinical or drug-development guidance.*
