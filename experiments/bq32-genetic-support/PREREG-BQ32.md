# PREREG-BQ32 (H-12) — does human genetic support for the target predict drug effect *within* SLE?

Written 2026-12-31, before fetching per-target Open Targets scores. Pre-registered under rule 12b
(no 1-hour gap: T asked for this interactively, so this is **PRE-REGISTERED, not 12b-timed**).

## Hypothesis H-12 (new registry entry)

In the SLE/LN trial corpus, drugs whose molecular target carries **human genetic** association
evidence for SLE have larger relative effects than drugs whose target does not.

**Novel because:** that genetic support roughly doubles the chance of *approval* is established
across indications (Nelson 2015, King 2019, Minikel 2024) — class A, and not news. What has never
been tested, here or to my knowledge in the literature, is whether genetic support predicts the
**graded relative effect size within a single disease's trial corpus**, where the indication,
endpoints and placebo behaviour are held fixed. SLE is the sharpest available case: ~40 trials, ~31
distinct targets, mostly failures, one of the field's worst approval records. The project has no
genetics axis at all — `docs/DISCOVERY-REGISTRY.md` has no entry using human genetics, and the
standing-gaps list (ledger section C) does not mention it.

**Why it matters for T's question:** if H-12 holds, genetic support is a *ranking* signal for
late-stage and pipeline candidates — which is exactly what the corpus itself cannot supply
(BQ31: 2 of 846 molecule pairs are rank-distinguishable). If it fails, the project should stop
treating target biology as a ranking input at all.

## Declared prior knowledge (rule 12b honesty) — read this before trusting the result

1. I already know the trial outcomes: they are committed in `experiments/lumen-bench/`.
2. **Leak:** while checking the Open Targets schema I ran one query that returned the top 5 SLE
   targets by overall score and saw their `genetic_association` values: TREX1 0.922, DNASE1L3 0.803,
   TLR7 0.775, BLK 0.805, TYK2 0.856. Two of those — TLR7 (enpatoran) and TYK2 (deucravacitinib,
   brepocitinib) — are drug targets in this corpus, and enpatoran and deucravacitinib both sit in
   the top 7 of the BQ31 SRI-4 and BICLA tables. So for 2 of ~31 targets I knew both sides before
   pre-registering. This inflates the hypothesis in the favourable direction and is recorded as a
   deviation from blindness, not hidden. A pre-registered leave-TLR7-and-TYK2-out sensitivity
   analysis is therefore part of the primary analysis, below.
3. I have not seen genetic_association scores for any other target in the corpus.

## Data

- **Effect:** the shrunk log OR per molecule from BQ31 (`rank_{sri4,bicla,ln_plus_pub}.csv`),
  relative effects only.
- **Genetic support:** Open Targets Platform, disease `MONDO_0007915` (systemic lupus
  erythematosus), `datatypeScores` entry with id `genetic_association`, per target gene.
  **`clinical` (ChEMBL known-drug) and `literature` datatypes are excluded** — `clinical` is
  derived from the trials themselves and would make this circular. Absent target = score 0.
- **Target-to-gene map:** fixed in `targets.tsv` before fetching, committed in the same commit as
  this file. For multi-gene targets (e.g. CD80/86) the pre-declared rule is **max** over the
  target's genes. Targets with no protein-coding gene (`P140 peptide`, `RNA`) are excluded.

## Primary analysis, fixed now

Unit = **target** (molecules on the same target averaged, inverse-variance), per endpoint family.

1. Spearman rho between `genetic_association` score and target-level shrunk log OR, in SRI-4
   (largest table, n ~28 targets), with a 10,000-draw bootstrap CI.
2. The same in BICLA and in LN renal response.
3. **Sensitivity (pre-registered because of the leak above):** repeat (1) and (2) with TLR7 and
   TYK2 dropped.
4. Secondary, Nelson-style binary: Mann-Whitney U of log OR, genetic support (score >= 0.5) vs not.

## Pre-registered prediction

- **rho > +0.3 in SRI-4**, same sign in BICLA.
- The binary contrast favours supported targets.

## Conclusion rule, fixed now

- **SUPPORTED (Emerging)** — rho > +0.3 with bootstrap CI excluding 0 in SRI-4, same sign in BICLA,
  **and** the direction survives dropping TLR7 and TYK2.
- **INCONCLUSIVE** — signs disagree between SRI-4 and BICLA, or the CI includes 0, or the result
  depends on TLR7/TYK2.
- **REFUTED** — the bootstrap CI excludes +0.3 in both SLE tables.

## Power, declared now

At n = 28 targets, rho = +0.37 is detectable with ~0.8 power at alpha 0.05; rho = +0.3 gives ~0.6.
This is **underpowered for a modest true association**, so an INCONCLUSIVE result is the most
likely outcome even if H-12 is true, and must not be reported as evidence of absence.

## What this cannot test

- Genetic support for a target says nothing about whether a *particular molecule* engaged it
  (dose, exposure, receptor occupancy). A failed trial of a genetically supported target is
  ambiguous between "wrong target" and "wrong molecule or wrong trial".
- The corpus is trial-eligible SLE, not refractory SLE (BQ31's transfer assumption applies here too).
- Open Targets scores are a 2026 snapshot that partly post-dates the trials; genetic evidence
  discovered after a trial read out still counts here, which tests the *predictor*, not what
  sponsors knew.

## Deviations

Record any deviation here before reading results.

*Research and simulation only. Not clinical guidance.*
