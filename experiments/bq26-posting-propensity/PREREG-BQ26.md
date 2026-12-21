# PREREG-BQ26: is the prospective design repairable? Posting propensity as a screening rule

> **Numbering correction (round 423): this question is BQ31, not BQ26.** BQ26 was already the dose-response
> question of round 359 (`experiments/bq26-dose-response/`). This directory and these filenames keep the wrong
> label because their paths are cited in the preprint and in published Notion entries. See `docs/BIG-QUESTIONS.md`.

**Item.** New big question, round 411, 2026-12-20 UTC, branch rounds-70-72. Queue was at 0 `[todo]`.
**This run commits and pushes this file and ENDS (rule 12b).** Counts are read no earlier than one hour after this push.

**New value (rule 9c).** Rounds 399–409 established that a material share of the 39 frozen forecasts may never be
scorable: 7 are past primary completion with none posted, none published, and 42 of 146 comparable industry trials
never post. Every one of those rounds measured **how bad the problem is**. None asked **whether it is fixable**. The
W3 screen (rounds 169–171) selects trials on design — phase, allocation, a dichotomous primary endpoint — and has
never considered whether a trial is *likely to report*. If registry-visible features predict posting well enough, the
screen can be amended and the next batch frozen on trials that will actually report. If they do not, the prospective
design cannot be repaired by better selection and the honest conclusion is that outside replication is the only route.
Nothing in this project has ever modelled posting propensity.

## 1. Decision this can change (rule 7)

Whether `catalogue_w3.py`'s screen gains a posting-propensity rule, and therefore what every future W3 and G1 batch
contains.

- **SCREENABLE:** some single registry-visible feature, or the conjunction of at most two, raises the posted fraction
  to **≥ 0.85** on a denominator of **≥ 40** → amend the W3 screen (its own PREREG, under its own clock) to require
  that feature for new batches, and say in the preprint that the prospective record's later batches are selected for
  reportability while batches 1–2 were not.
- **NOT-SCREENABLE:** no such feature or pair reaches 0.85 at n ≥ 40 → the design is **not** repairable by selection.
  The preprint says so, the per-cycle slot stops going to batch growth entirely, and outside replication becomes the
  stated primary route rather than one option among several.
- **MIDDLE (best rate 0.78–0.85, declared now):** recorded as such; the feature is reported but no screen is amended,
  because a 1-in-6 failure rate still cannot support a 20-trial gate.

The 0.85 cut is fixed now, before any count. Rationale, stated in advance: G1's smallest gate needs 20 scored trials;
at 0.85 a 24-trial batch expects 20.4 postings, so 0.85 is roughly the point at which one affordable batch can clear
one gate. Below it, batch growth cannot reach a gate however many batches are frozen.

## 2. Features to test (fixed before any count)

All over the same base population as round 408 — lupus, PHASE2 OR PHASE3, randomised, primary completion on or before
2024-12-20 — so every result is comparable with 0.288 and with round 405's 0.455. For each feature, two `count_total`
calls, `HasResults` true then false, one `stamp_connector.py` row per call. Features, in this order:

1. `AREA[LeadSponsorClass]INDUSTRY` — **already measured**, round 408: 104/146 posted = 0.712. Carried in as the
   reference row, not re-queried.
2. `AREA[LeadSponsorClass]INDUSTRY AND AREA[Phase]PHASE3` — phase 3 only.
3. `AREA[LeadSponsorClass]INDUSTRY AND AREA[EnrollmentCount]RANGE[200,MAX]` — large trials.
4. `AREA[LeadSponsorClass]INDUSTRY AND AREA[LocationCountry]"United States"` — a US site, the rough proxy for FDAAA
   applicability, which is the only *legal* reason a sponsor must post.
5. Feature 4 **AND** feature 3 — the best single pair available without a third term, if 4 is the strongest single.

If a field name is rejected, that feature is **dropped and reported as untestable**; no substitute is invented
mid-run, and the remaining features still run. (Two fields this project needed turned out not to exist — rounds 387
and 405 — and one that was doubted did exist, round 408. The field is not assumed either way.)

**Trivial baseline, required by the standing rules:** every feature is compared against the unscreened rate 0.545
(126/231, round 405) and against the industry-only rate 0.712 (round 408). A feature that does not beat **0.712** adds
nothing over what the screen could already use, and is reported as such even if its own rate looks high.

## 3. Stated in advance

- **This is selection on the outcome's own correlate, and that is the point — but it has a cost.** Screening future
  batches for reportability makes the prospective record **less representative of lupus trials as a whole**: it would
  over-weight large US phase-3 industry trials, which are also the trials whose outcomes a pooled prior predicts best.
  Any amendment must say that the later batches answer a narrower question than batches 1–2, and the two must be
  reported separately, never pooled into one headline.
- **It cannot be validated here.** Whether these features predict posting *for the 39 already-frozen trials* is
  unobservable until they post or do not. Every rate is a historical base rate; it is not a fitted model and no
  predictive accuracy is claimed.
- Features 2–5 are nested inside feature 1, so their denominators shrink; the n ≥ 40 requirement is what stops a tiny
  high-posting cell from being read as a screening rule.
- No multiplicity correction is applied and none is needed: these are descriptive proportions, not tests, and the
  decision rests on a fixed threshold rather than on significance.
- The base population is historical and spans reporting regimes, as in rounds 405 and 408. A rate measured on trials
  completing before 2024-12-20 may not hold for trials completing in 2027.
- Provenance: **12b-timed (connector provenance)**. Counts only; no outcome value is read.

**Run no earlier than one hour after this file's commit.**
