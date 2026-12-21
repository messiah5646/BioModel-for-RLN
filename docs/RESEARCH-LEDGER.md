# Research ledger — SLE / refractory lupus nephritis (LUMEN)

**Absolute drug effects and trial sizes are PROVISIONAL:** the control arm over-responds (0.72 vs 0.51, k 3, n 219, r298; 0.47, k 4, n 287, r301) and rescue under-responds (0.43 vs 0.70, n 445, r264). **Update r308: calibrate-then-validate FAILED (RT-1); absolute drug effects and trial sizes are NOT REPORTED. Rankings only** (R-20261209-1; rankings checked robust to SOC strength in r304).

Started round 208 (2026-12-07) at Thomas's request, so a new session can see in one page what is finished, what
is only proposed, and what the next most valuable task is, without re-reading 207 rounds.

**Rule:** this file records status only. It copies claims from the round docs and `lumen status`; it never makes
a new one. Statuses are COMPLETED / PARTIAL / NOT STARTED / NEEDS VALIDATION. Update it at the end of any round
that changes a slot, a label or a re-open condition.

Canonical sources, in order: `lumen status` (the L3 slot map, machine-checked), `claude/where-this-stands.md`
(narrative, in the project), `docs/rounds/round-NN-*.md` (one per round), `AUTONOMOUS-QUEUE.md` (rules + queue).

## A. Trial-forecasting track (what LUMEN ships)

| Objective | Status | Existing work | Evidence / validation | Remaining gap | Next action |
|---|---|---|---|---|---|
| Forecast a drug's relative effect in LN/SLE | **COMPLETED (shipped)** | `drug_effect.pooled_prior` | Supported, n 50 trials time-forward: pooled prior beats null (r127); no refinement beats it (O1/O2/O3, n 50 each, r151–154) | printed probability not calibrated (CAL1 FAIL, r161) | nothing until W1 scores ≥ 5 frozen trials |
| Use an early read-out to update a forecast | **COMPLETED — settled FAIL** | RT-1/RT-3/RT-4 | Underpowered on open data: 0/36 candidates (r136), 3/10 regulatory documents (r141) | — | do not re-test (rule 8) |
| Predict control-arm response rates | **COMPLETED — settled FAIL** | O2 | Supported, n 50 trials (r154) | — | LUMEN stays relative-effects-only |
| Transfer the prior to another disease | **PARTIAL** | G2 IgAN (r194), G4 DKD (r198) | IgAN untested (6 scorable < 8); DKD INCONCLUSIVE, n 14 | more results-posted trials | `lumen gates` counts them; ≥ 10 new DKD trials re-opens G4 |
| Reasoning-model forecaster beside the prior | **NEEDS VALIDATION** | G1: 124 write-once forecasts, 37 trials (120/36 frozen 2026-12-04 on claude-opus-5-5; batch K, NCT07968116, frozen 2026-12-18 on claude-opus-5 - per-record `model` from MODEL-MAP.tsv since r397) | none yet — prospective by construction | no trial has reported | W1 scoring at n ≥ 20; C2 says the ceiling is ~7% over the base rate |
| Fast-forward a planned two-arm trial | **NEEDS VALIDATION** | `lumen simulate` (r178) | Procedural: 10 synthetic checks; assurance not validated | prospective calibration | AMENDMENT-W3-assurance at n 50 |
| Score frozen trials when results appear | **COMPLETED (tooling)** | `lumen score`, `lumen extract`, `lumen repro`, `lumen gates` (C1–C7, r199–207) | Procedural: positive controls reproduce committed tables | no outcome exists yet (0/38 posted) | wait on the gates; C4: W1-LN median ETA 2027-08 |

## B. Biology / mechanism track (what the model can and cannot say)

| Objective | Status | Existing work | Evidence / validation | Remaining gap | Next action |
|---|---|---|---|---|---|
| Six-state RLN core (B / Ps / CD19⁻ Pl / Ab / activity / damage) | **COMPLETED as a structural tool** | `experiments/rln-identifiability/model.py`, now also `lumen/layers/core_rln.py` | slot `mechanistic` **FAILED** for prediction (loses to a 0–1 parameter rule, r50/53/61/78/82/83/85) | it is not a patient predictor and should not be presented as one | use it only for identifiability and controllability questions |
| What measurement can identify | **COMPLETED** | r40–r61: structural zero, feedback cannot rescue it, severity worth 437×, chronicity falsified (r56) | reproduced in-repo; audited | — | the project's strongest results; keep them |
| What an intervention can reach (controllability) | **PARTIAL (new, r208; R1-R5 and the parking decision are a C-item outcome, not pre-registered; G5 (r214) is the pre-registered check, with reference values known when its cut-offs were set)** | `lumen/layers/intervention.py`, `lumen control`, `experiments/control/c8_result.json` | Hypothetical, simulation; 17 synthetic checks; R1/R3/R4 robust in 64/64 sampled parameter sets (G5, r214) | no patient data on the targeted compartments | see slot re-open condition below |
| Conditional / gated (e.g. logic- or light-gated) delivery | **UN-PARKED - worth it only if LN damage accrues above an activity threshold** (G6, r218; was PARKED r208, conditional r216) | `g6_result.json` (+ c8, c10, G5) | Hypothetical (simulation; damage forms declared, not fitted; Count: sets): R4 (no gate saves >=10% exposure within 1.25x damage) holds 64/64 linear, 63/64 threshold A_c=0.5x floor, 47/64 convex, 22/64 threshold A_c=1x, 6/64 A_c=2x. Where it fails, the best gate uses a median 0.63x (1x) / 0.26x (2x) of continuous exposure for 1.12x / 1.03x the damage (CD19, G6). G8 (r222, 40% of max per class): the un-park holds for every class (R4 under threshold 1x/2x: plasma 34/7, activation-block 31/3, antibody-clearance 64/40 of 64); activation blocking at 40% of max fails R4 even under linear damage (0/64), but G9 (r224) shows this is strength-specific: gating pays under linear damage at 20% of max (64/64, also with a 1.10x cutoff), 40% (64/64; 15/64 at 1.10x), 60% (42/64), not at 80% (0/64); so gated delivery stays damage-form-dependent except for weak activation blocking G10 (r227): with a lagged readout, gating still pays at a 91-day (quarterly-visit) lag if the damage threshold is 2x the floor (R4 fails cd19 50/64, plasma 23/64) but mostly not at 1x (cd19 2/64, plasma 0/64), so quarterly readouts are enough only if damage needs clearly above-floor activity | which damage form holds in human LN; partly by construction: a threshold at or above the floor makes tail activity harmless by declaration | Untestable on open data (r219: 0 of 16 screened papers eligible on abstract; best case 1 cohort with graded proteinuria, n=172); re-open on a new open data type with graded proteinuria vs long-term eGFR (>= 3 cohorts, n >= 300; C11 power check, r228, Procedural, not pre-registered: n 300 gives only 0.15-0.30 power to tell threshold from linear; about 2,000 (6 ml/min/yr gap) to 4,000 (4 ml/min/yr) patients are needed for 0.80, and a 2 ml/min/yr gap is not reached by 4,000); G11 (r233): published low-range evidence UNINFORMATIVE (Count: 2 classifiable sources of 162 records, n 259, both graded) |
| Combination of effector classes | **COMPLETED (simulation, G12 r236)** | experiments/g12-combination | Hypothetical, Count: 64 sets: every pair beats its better single 64/64; no synergy (additive or mixed on damage, linear); threshold 1x: CD19 + activation block sub-additive 62/64; concurrent from day 0 only, sequencing untested (audit r240) | mechanisms the core lacks (T help, kidney-local loop) | none until one of those is built |
| Immune-reset / cure fraction | **COMPLETED — gated** | CURE1–CURE4, `lumen reset-check` (r173, r174) | Hypothetical (simulation); open data cannot identify cure (n 23, current-status) | per-patient relapse times, ≥ 10 y | CURE5 frailty-robust criterion, or new open data |
| Blood interferon as a usable state | **COMPLETED — settled FAIL** | r117, r120, r123, G3 r196 | Supported, n 135 placebo patients: a patient set point, 6–11% over carry-forward; no module consumes it | a consumer | none; re-opens only with a pre-registered consumer |
| Learned cell-state / virtual-cell layer | **COMPLETED — settled FAIL** | VC-1 (r142), VC-T (r187) | Emerging, n 11 and n 23 patients: 1.3× worse than the population average | an open longitudinal lupus set ≥ 30 patients | W2 watches monthly |
| Flare prediction | **COMPLETED — settled FAIL** | r122 | Supported, n 39 patients | a new data type (urine, kidney) | none |

## C. Standing gaps in the biology (named, not yet addressed)

These are model gaps that no round has closed. Listed so they are not rediscovered.

- **No T-cell compartment and no regulatory-T-cell compartment.** Flagged as the highest-priority structural gap
  since round 50; their omission previously changed the dynamical class.
- **No germinal centre and no T-cell help**; autoreactive B-cell activation is a single lumped term.
- **No interferon axis inside the core**, although interferon was measured and settled as a patient set point.
- **Refractoriness is not a state.** The core has no variable that distinguishes a refractory patient from a
  severe one — directly relevant to RLN and the reason "refractory" is currently an inclusion label, not a mechanism.
  Round 211 (C9): PARKED. Five readings enumerated (experiments/c9-refractory/STRUCTURES-C9.md); the only open
  discriminating test (plasma-cell-directed vs anti-CD20 CR in refractory cohorts) is underpowered (0.10 with the 1
  existing cohort); reservoir and damage readings stay expressible as parameter regimes; no state added.
- **No kidney compartment structure** beyond a single monotone damage variable (kidney data looked at in r103, r200306).
- **No toxicity or exposure–harm axis**, which is exactly what round 208 found a gated design would need.
  Round 212 (C10): ADDED as a readout (`lumen control --harm`, lumen/layers/harm.py), declared assumption, not
  fitted, no feedback into the core. Hypothetical: with harm declared linear in exposure, harm saved equals exposure saved by construction (0.80 exposure ->
  0.80-0.85 harm for 2.1x damage), so gated delivery stays parked; the trade is now visible, not weighed.

## D. Next highest-value tasks, in order (as of round 208)

1. ~~A refractoriness state~~ parked in round 211 (underpowered on open data). (Was: closes the biggest gap that is specific to RLN, and the core already fails
   predictively, so a structural addition cannot make that worse). Must come with a rule-7 decision line.
2. ~~A toxicity / exposure axis~~ added as a readout in round 212. (Was: without which neither gated delivery nor dose-sparing can be judged (r208 R4).
3. **Audit round 210** (rule 10) over rounds 206–209.
4. Keep the weekly watchers running: W1 (frozen-trial results), W2 (new open single-cell lupus data), `lumen gates`.

## Status note (rounds 387-389, 2026-12-18)
The prospective registry pipeline (W3 re-pull, W3 batch-K freeze, G1 batch freezes) is **unblocked on the connector path**.
Round 387: the Clinical Trials connector's SEARCH payload lacks 5 of the 15 fields `catalogue_w3.py` reads -> NOT-EQUIVALENT,
and the items were marked permanently blocked. Round 389, under the POST HOC `AMENDMENT-W3-connector-2`: per-trial
`get_trial_details` supplies 14 of the 15 (all but the registry first-posted date, which the script records but never uses)
for 17/17 batch-1 trials, and the positive control reproduces the committed 2026-11-28 snapshot 17/17 -> USABLE, superseding
the round-387 marking. `fetch.sh` is still blocked by the proxy; nothing about the network changed. Anything frozen this way
is labelled **'12b-timed (connector provenance)'**, never 'verifiably pre-registered via fetch.sh', and carries a note that
its provenance standard rests on a post hoc amendment. See `experiments/lumen-bench/prospective/w3/connector/`
(`RESULT-connector.md`, `RESULT-connector-2.md`). The re-open gates (CAL1 50, O1/O3 50, W1-SLE and REC1 5, G1 20, RT-SITE 10)
are reachable again.

## When the prospective record can be scored (rounds 399, 404)

Round 399 (connector, 4 stamped calls): 18 of the 39 frozen trials have primary completion before 2027-07-01, but
**7 are already past primary completion and none has posted results** (three of them 17-23 months late). The binding
constraint is the reporting lag, not the completion date.

Round 404 (PubMed, 18 stamped calls): those same 7 trials have **no published, arm-level report of their
pre-registered primary endpoint either** - 0 of 7, against a pre-registered threshold of 3. All 20 candidate articles
are reviews, case reports, an editorial, a preclinical paper, or reports of *different* trials of the same drug.
So **CONFIRMED-NO-LOOK**: no scoring look is possible before 2028 on either source, and the preprint says so plainly
instead of leaving the prospective line open-ended. Disclosed deviation: the bioRxiv connector has no keyword search,
so the pre-registered preprint step could not run; it could only have added hits, so 0 is an upper bound.
Distinction worth keeping: NCT06559163's topline is publicly known (press release: SunStone missed its primary BICLA
endpoint) and still fails every element of the extractability test - known is not scorable.
See `experiments/rt-20261219-1-scoring-date/` and `experiments/rt-20261220-1-published-results/`.

## How often do results arrive at all (round 405)

Of lupus phase-2/3 randomised trials whose primary completion was at least 24 months ago (on or before 2024-12-20),
**126 have posted results and 105 have not: an unposted fraction of 105/231 = 0.455**, against a pre-registered
DESIGN-UNSOUND threshold of 0.33. The median lag could **not** be measured - no connector surface returns the
registry's results-first-posted date, in the search payload or in `get_trial_details`, which also voided the
pre-declared sampling fallback; the lag statistics are UNDERPOWERED as pre-registered (0 trials with both dates) and
the verdict rests on the unposted-fraction limb alone.

Read together with round 404 (0 of 7 overdue frozen trials published), the registry path is unsound as built and the
path pre-registered to replace it is empty for the frozen set. The honest statement for the preprint is that **a
material share of the 39 frozen forecasts may never be scorable from either source**, not that the first look is 2028.
Not claimed: 0.455 is not the probability that a frozen trial never posts - the denominator is historical, spans
reporting regimes and includes small investigator-initiated studies; the restricted sponsor-run phase-2 figure is
queued (R-20261220-3) and is the number the preprint should carry.
See `experiments/rt-20261220-2-reporting-lag/`.

## The number that applies to the frozen set (round 408)

Round 405's 0.455 was over all sponsors. Restricting to an **industry lead sponsor** - every other clause identical -
gives **42 of 146 never posted, 0.288** (enrolment >= 50: 27 of 114, 0.237). The 85 non-industry trials carry 63 of
the 105 non-postings, so most non-reporting in this field sits outside the population the frozen set belongs to.
**MATERIAL-RISK** against the pre-registered cut of 0.20, so the substance is unchanged: a material share of the 39
frozen forecasts may never be scorable from the registry, on the order of 11 of 39 applied naively, and round 404
showed the literature does not cover the ones already late. The preprint prints 0.288 with 0.455 beside it.
**Supported (n 146)** as a base rate from a related population, never the frozen set's own rate - "industry lead
sponsor" is a declared proxy, because the W3 screen also requires a dichotomous primary endpoint that no registry
field expresses. Round 405's DESIGN-UNSOUND verdict is not withdrawn; it was taken on the wider population.
See `experiments/rt-20261220-3-restricted-unposted/`.

## Is the design repairable? (BQ26, round 412)

Yes, by selection, and the lever is a legal obligation rather than trial size. Posted fraction over the same base
population as rounds 405 and 408: unscreened 126/231 = 0.545; industry lead sponsor 104/146 = 0.712; **industry plus
at least one US trial site 93/108 = 0.861** (Wilson 0.783-0.914) - **SCREENABLE** against the pre-registered cut of
0.85 on n >= 40. Phase 3 adds +0.013 over industry sponsorship (nothing) and enrolment >= 200 adds +0.079 and misses
the cut, while a US site adds +0.149; adding enrolment on top of the US filter moves the fraction by 0.001 and halves
the pool, so the **simplest rule is the strongest**. Reading: FDAAA applicability, the only mechanism by which a
sponsor must post, is what moves posting - **Emerging**, inferred from the pattern across features, not tested, and a
US site also correlates with sponsor size and regulatory intent. **Supported (n 108)** as a base rate, never a fitted
model. Stated against interest: the interval does not stay above 0.85, so at its lower bound a 24-trial batch expects
18.8 postings and still misses a 20-trial gate; this is never reported as "at least 85% will post". Declared cost of
the repair: a US-site screen over-weights trials run for US registration, which are also the trials a pooled prior
predicts best, so screened batches answer a narrower question than batches 1-2 and are never pooled with them.
Corollary, queued and NOT measured: several overdue frozen trials appear to be run wholly outside the US, which would
make batches 1-2 structurally unlikely to report rather than slow. See `experiments/bq26-posting-propensity/`.

## Which side of the feature does the frozen record sit on? (round 415)

The wrong side. **17 of the 39 frozen trials have at least one US site** (0.436; Wilson 0.293-0.590, upper bound below
the pre-registered 0.60 threshold) -> **STRUCTURAL**: batches 1-2 are structurally unlikely to report in full rather
than merely pending, and round 412's 0.861 posting rate does not apply to the record as it stands. Four of the seven
overdue trials have no US site (zanubrutinib, the Chinese efgartigimod study, CM313, MIL62).
**Post hoc, explicitly not pre-registered, and the sharpest thing in the run:** the chunks followed NCT-id order,
which is a close but imperfect proxy for registration order (round-416 correction), so they are approximately a time
split - older registrations 14/20 = 0.700 have a US site
against newer 3/19 = 0.158. If that holds, the project's own diff-based batch growth has been selecting against its
own scorability and doing so faster over time, which would mean the growth procedure needs changing and not only the
screen. Descriptive, no test claimed; the queued confirmatory version must use trials outside the frozen 39 or be
labelled a re-description, because testing it on the same 39 re-uses the data that generated the hypothesis.
See `experiments/rt-20261220-5-us-site-share/`.

## The reportability screen, and what it costs (round 417)

Rule 8 is implemented: a new W3 candidate needs an `INDUSTRY` lead sponsor and at least one listed US facility
(round 412, 93/108 = 0.861 posted against 126/231 = 0.545 unscreened). Test committed failing first (5b0b8b7); the
committed 2026-11-28 screen reproduces byte-identically under `--no-rule8`, so batches 1-2 stay reproducible; a payload
with no sponsor class fails rather than passing, and the tally is printed.
**The measured cost is the finding.** Applied retrospectively to the committed universe, rule 8 cuts the candidate pool
from **22 to 5** and removes **all four lupus-nephritis candidates** (NCT07678203, NCT07340463, NCT03673748,
NCT07937501), with zero failures from a missing sponsor field. This is round 415's STRUCTURAL result from the other
direction, and it states the project's real trade-off: on today's registrations the prospective record can be scorable,
or it can be about refractory LN, not both - because the LN trials now registering are largely Chinese and
investigator-initiated. That is a decision about what the record is for, so it is written into
`docs/TODO-for-Thomas.md` with three options rather than settled here; rule 8 stays on meanwhile, because reversing a
pre-registered rule once its cost proved unwelcome is the fitting the amendment forbade.
See `experiments/lumen-bench/prospective/w3/RESULT-RULE8-2026-12-20.md`.

## Is the US-site share of registering lupus trials really falling? (round 420)

**INCONCLUSIVE** by the pre-registered rules. Over the 259 studies of the committed 2026-11-28 pull (all with a registry
first-posted date, 250 with a locations key, no connector call), the US-site share trends **downward in every cut** -
primary p 0.00047, sensitivity p 0.0042, and p 0.0187 with the 37 overlapping frozen trials removed. But the
pre-registered verdict also required a period gap of at least 10 points, and on the de-overlapped set - which section 6
of the PREREG made binding - the gap is **9.84 points**. Disclosed: the PREREG's NO-DECLINE and INCONCLUSIVE branches
both matched this result, the more specific clause was taken, and that choice spares a withdrawal of round 415's
observation, so it runs in the project's favour; under the other reading that observation would be withdrawn outright.
(A self-reported 12b shortfall in this round was **withdrawn by the round-421 audit**: the PREREG commit is timestamped 23:24:56 and the first count ran at 00:25:18, a gap of 60 min 22 s, so rule 12b was satisfied and the run is 12b-timed. Every gap in rounds 398-420 was re-checked from commit timestamps and none is short.)
**What is true apart from the labels:** the direction is real and the magnitude is about a fifth of what round 415
implied (54-point gap claimed, 9.84 measured), the drift sits in 2023-2026 where the pre-stated incompleteness bias
lives, and the frozen record at 0.436 sits **below** the landscape at 0.636 rather than merely tracking its decline -
a sharper statement than the trend, and one that needed no test. Batch growth is not redesigned; nothing is upgraded.
See `experiments/rt-20261220-7-ussite-trend/`.

*Research and simulation only. Not clinical or drug-development guidance.*
