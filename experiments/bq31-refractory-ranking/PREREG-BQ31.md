# PREREG-BQ31 — how much drug rank order does the open SLE/LN trial corpus actually identify?

Written 2026-12-31, before running `rank.py`. Requested by T: "rank the existing approved and
late-stage investigational drugs for SLE and lupus nephritis by expected benefit in refractory
patients ... relative rankings only".

**New value (rule 9c):** `lumen forecast` emits the identical pooled prior (logOR 0.34, OR 1.41)
for every molecule — verified 2026-12-31 for anifrolumab/IFNAR, obinutuzumab/CD20 and
voclosporin/calcineurin — because round 116 settled that molecule/target anchoring is 31% worse
than the pooled mean. So the shipped forecaster provably cannot rank candidates, and no round has
asked how much rank order the corpus itself identifies. That is the new quantity here.

## Declared prior knowledge (rule 12b honesty)

This is **not** a blind prospective test. The trial results are already committed in
`experiments/lumen-bench/{resp_table_plus_pub.csv, sle/sri4_table.csv, sle/bicla_table.csv}` and I
know which drugs are approved (belimumab, anifrolumab, voclosporin) and which failed. What I do
**not** know, and what is pre-registered here, is the *rank-information* output: how many molecules
separate from the corpus mean on their own data, and what share of molecule pairs are
rank-distinguishable.

## Primary pre-registered quantities

Per endpoint family (LN renal response, SRI-4, BICLA), ranked separately — the corpus does not
identify cross-endpoint comparison:

1. `n_separated` — molecules whose random-effects pooled log OR differs from the corpus mean at
   |z| > 1.96, **before** shrinkage.
2. `distinguishable_pairs` — share of molecule pairs whose 95% bootstrap rank intervals do not
   overlap.

## Pre-registered prediction

- **n_separated <= 4 of ~15-31 molecules in every table.**
- **distinguishable_pairs < 20% in every table.**
- Conclusion rule, fixed now: if both hold, the honest output is a **tiered** ranking (a small
  number of ordered bands), not a 1..N list, and any 1..N list over this corpus is reporting
  prior and sampling noise as if it were drug ranking.

## Analysis, fixed before running

- Effect = Haldane-corrected log OR vs the arm's own control, as in `lumen_forecast.load()`.
- One row per (trial, arm): latest week <= 104.
- Per molecule: DerSimonian-Laird random effects; then empirical-Bayes shrinkage to the corpus
  mean with the corpus tau^2 as the between-molecule prior variance.
- Rank intervals: 10,000 parametric bootstrap draws, seed 20261231.
- Relative effects only; no arm rates, no absolute effects, no trial sizes (ledger R-20261209-1).

## The transfer assumption this cannot test, declared now

Every arm in the corpus is a **trial-eligible** SLE/LN population, not a refractory one. Ranking
for *refractory* patients requires assuming the relative effect ordering carries from
trial-eligible to refractory patients. The open corpus cannot test that: BQ10 (r274, BLISS-LN
n 446) is the only relapsed-vs-new-onset split and it shows the response rate drops (RR 0.71)
while the belimumab gain does not. Any refractory ranking below is therefore labelled with this
assumption attached, not as a validated ordering.

## Deviations

Record any deviation here before reading results.

*Research and simulation only. Not clinical guidance.*
