# Novelty and discovery registry (Part 0.13 s10)

**Absolute drug effects and trial sizes are PROVISIONAL:** the control arm over-responds (0.72 vs 0.51, k 3, n 219, r298; 0.47, k 4, n 287, r301) and rescue under-responds (0.43 vs 0.70, n 445, r264). **Update r308: calibrate-then-validate FAILED (RT-1); absolute drug effects and trial sizes are NOT REPORTED. Rankings only** (R-20261209-1; rankings checked robust to SOC strength in r304).

Started round 231 (2026-12-08), seeded from earlier rounds. One registry for the project. Rows are never deleted; rejected
hypotheses stay as negative results. **Class** (s10): A established, B new relationship supported by existing evidence,
C new computational hypothesis, D unexplored biological possibility, E experimentally validated new finding.
**Transfer tier** (s6, cross-field items only): T1 other context, T2 plausible in lupus, T3 lupus evidence, T4 validated in lupus,
T5 clinical. **Evidence** uses the project labels with n. No row is a confirmed discovery unless class E.

## Ranking (s11; RLN treatment resistance first, s8)

| Rank | ID | One line | Class | Status |
|---|---|---|---|---|
| 1 | H-04 | Non-responders keep a kidney-local myeloid / TGF-beta programme after treatment | B (Emerging) | OPEN - replication needed |
| 2 | H-01 | Refractory = long-lived CD19-negative plasma-cell reservoir | D | OPEN - untestable on open data so far |
| 3 | H-03 | Kidney damage needs activity above a threshold (not linear) | C | OPEN (G11 UNINFORMATIVE, 2 graded sources) |
| 4 | H-05 | Refractory proteinuria is mostly chronic damage, not activity | D | BLOCKED (no open data) |
| 5 | H-07 | Missing T-cell help axis changes what B-lineage drugs can reach | C | PROPOSED (lumped form = activation_block; skipped r234) |
| 6 | H-09 | Treatment-class combinations are no better than independent action in the core | C | TESTED (G12, simulation) |
| 2b | H-10 | S4 local loop: systemic + kidney-local therapy needed together, above a dose threshold | C | GENERATED (C13 r237) |
| 3b | H-11 | Proteinuria lags immunological remission by months (podocyte-repair timescale missing from the core) | C, transfer T2 | PRE-CHECKED: lag matters for trial n (r250) |
| 7 | H-12 | Human genetic support for the target predicts relative drug effect within SLE | C, transfer T1->T2 | TESTED (BQ32 r426): INCONCLUSIVE, leaning negative, underpowered |
| - | H-02 | Blood IFN is a stable patient set point | B (Supported) | CLOSED - true but no use found |
| - | H-06 | A mechanistic ODE core predicts LN outcomes | - | REJECTED |
| - | H-08 | A learned virtual cell predicts patient trajectories | - | REJECTED |

## Entries

### H-01 Plasma-cell reservoir (C9 S1)
- **Hypothesis:** in refractory LN, autoantibody comes mainly from long-lived CD19/CD20-negative plasma cells, so B-cell depletion
  leaves the driver intact. **Mechanism:** survival-niche plasma cells with slow turnover.
- **Novel because:** not that the cells exist (A), but that refractoriness is *this* regime rather than the severe tail (S5).
- **Related research:** CD19 CAR-T and BCMA/CD19 series (round 118 table); C9 STRUCTURES (S1-S5).
- **Support:** persistence of some autoantibodies after CD19/CD20 depletion (literature). **Competing:** S2 damage, S3 drug escape,
  S4 non-B driver, S5 severity tail.
- **Math prediction:** in the core, high Pl source / long Pl life makes antibody insensitive to the CD19 class and sensitive to the
  plasma class (intervention G5/G8). **Datasets:** none open with >= 8 per-patient titre curves (P6 r118: 0 found).
- **Falsify:** plasma-cell-directed vs anti-CD20 CR no different in refractory cohorts. Power 0.10 with the one open cohort (C9 r211).
- **Evidence:** Hypothetical. **Status:** OPEN, parked for data. **RLN relevance:** direct.

### H-02 Blood IFN as a patient set point
- **Hypothesis / finding:** the IFN signature is a stable per-patient level. **Evidence:** Supported, n 135 placebo patients (r117, r120).
- **Status:** CLOSED - true, but no module uses it and stratified trial data cannot give it a use (G3 r196, power 0.74). Kept as a
  negative-use result. **Class:** B.

### H-03 Threshold damage (G6-G11)
- **Hypothesis:** LN kidney damage accrues only above an activity threshold. **Novel because:** it decides whether activity-gated
  (logic- or light-gated) delivery is worth anything; the project showed the gating verdict flips on it (G6 r218).
- **Math prediction:** under threshold 1x-2x floor, gating saves >= 10% exposure in many sets; under linear it does not (except weak
  activation blocking, G9). **Competing:** linear, convex. **Datasets:** published cohorts with low-range proteinuria vs long-term eGFR.
- **Falsify:** graded kidney risk below 0.8 g/day (G11 rule). A direct test needs ~2,000-4,000 patients (C11 r228).
- **Evidence:** Hypothetical. **Status:** OPEN. G11 (r233): UNINFORMATIVE - only 2 published sources (n 259) resolve the low range;
  both graded (lower is better inside the CR range), i.e. linear-leaning but below the 3-source rule. Proteinuria is an imperfect proxy
  (eGFR loss in complete or low-proteinuria responders in 3 cohorts; chronic histologic damage despite complete response in a 4th; corrected audit 235). **RLN relevance:** treatment design.

### H-04 Kidney-local myeloid / TGF-beta persistence in non-responders
- **Observation:** after treatment, non-responders' tubulointerstitium is higher in CSF1R, TGFB1, HLA-DRA, LILRB1/2, IFI16 and C1S
  than complete responders (r91 H3, GSE200306 NanoString, NR n 8 vs CR n 23; descriptive, exploratory, not multiplicity-controlled).
- **Hypothesis:** part of refractoriness is a tissue-resident inflammatory state that has become partly independent of systemic
  B-cell activity (s8: local signalling independent of systemic activity). This is C9 S4.
- **Novel because:** RLN escalation is B-lineage focused; this predicts those drugs miss a subset.
- **Competing:** severity tail (S5), chronic damage (S2), biopsy sampling site, a treatment effect on myeloid cells.
- **Math prediction (to build):** a kidney-local compartment with self-sustaining feedback has two stable states; B-depletion lowers
  serology but leaves proteinuria high when the local loop sits above its switch point.
- **Datasets:** GSE200306 (committed, r91); replication needs an independent open repeat-biopsy or kidney single-cell set (AMP LN
  phase 2 access route unconfirmed; corrected round 232: it was described here as open, which was not checked).
- **Falsify:** the signal is absent in an independent cohort, or is explained by baseline chronicity.
- **Evidence:** Emerging (n 31 biopsies, one cohort). **Class:** B. **Status:** OPEN - replication. **RLN relevance:** direct, high.
- **G13 (r241, Emerging, n 3 patients / 3 sources):** the C13 signature (serology cleared, proteinuria >= 0.5 at >= 6 months after
  deep B-lineage therapy) is seen at the pre-registered threshold (borderline), but every case is attributed to chronic damage (S2)
  and none has a post-therapy biopsy with activity. The signature does not separate S4 from S2; the discriminating test is activity
  (repeat biopsy or urine activity markers) in serologically cleared patients with residual proteinuria.
- **BQ4 (r247-249):** urine sCD163 (myeloid; consistent with this entry's CD163-family signal) and TWEAK are candidate activity-not-
  chronicity markers (1 study each meets the rule); none has been measured after deep B-lineage therapy (0 studies). Marker-negative
  enrolment at Se >= 0.8 halves the modelled trial (at an assumed S4 share of 1/3; no S4 case confirmed in open data, r241/r243; halving needs S4 share >= ~0.25-0.3, audit r255). MARKER CANDIDATE, NOT VALIDATED.
- **Mathematical representation (C13, r237, Procedural):** bistable local state L beside the core. Signature: serology clears under
  B-lineage therapy while proteinuria stays high (52-week ratios 0.00 vs 0.67 under plasma-directed therapy; S1 and S5 stay
  concordant). A replication dataset therefore needs per-patient serology AND proteinuria after deep B-lineage therapy.
- **Round 232 count (experiments/h04-myeloid-count):** 0 confirmed open replication datasets, 3 possible (PMID 39875315 renal RNA-seq;
  GSE113342, overlap with GSE200306 unchecked; AMP phase 2, access unconfirmed); verification needs the PC. Abstract-level evidence:
  39875315 (NR renal tissue TLR / IFN / NF-kB up after treatment, n 16 patients) points the same way; 40024206 (247 patients) shows
  high glomerular CD68 at the INITIAL biopsy predicts better response, so only post-treatment persistence can be tested; 42055919
  (n 156) ties macrophage contraction to chronicity, which a test must adjust for.

### H-05 Damage-dominant refractoriness (C9 S2)
- Proteinuria in "refractory" patients is chronic damage that no immunosuppression will move. **Falsify:** response curves by
  baseline chronicity index. **Status:** BLOCKED - no open data (r106, r108). **Class:** D.

### H-06 Mechanistic prediction (negative result)
- The six-state ODE core does not predict LN outcomes better than 0-1-parameter rules (r50, 53, 61, 78, 82, 83, 85; slot FAILED).
  Kept: the core is used for identifiability and controllability only. **Status:** REJECTED.

### H-07 T-cell help axis (structural gap since r50)
- **Hypothesis:** adding T-cell help (the target of calcineurin inhibitors and abatacept) changes which controllability statements
  (R1-R4) hold for B-lineage drugs, through combination synergy or compensation (s9). **Class:** C. **Status:** PROPOSED; the first
  step is a cheap virtual-perturbation pre-check on the 64 G5 parameter sets; park it if no R statement changes.

### H-08 Learned virtual cell (negative result)
- VC-1 (r142, n 11) and VC-T (r187, n 23): 1.3x worse than the population average. **Status:** REJECTED until an open longitudinal
  single-cell lupus set with >= 30 patients exists (W2 watches).
- 2026-12-08 duplicate check (Part 0): VC-1 was also scored on direction (delta correlation, B3 0.66 > J2 0.49-0.54) and a
  VCC-style recovery score (B3 0.47 > J2 0.30), so its FAIL is not an MSE artefact. VC-T was scored on MSE only; a direction /
  residual re-test (VC-R, VC-RES, LUMEN-RV tests) is queued for the PC.

### H-09 Combination of effector classes (G12, round 236)
- **Hypothesis (generated):** pairs of treatment classes act synergistically on kidney damage in RLN. **Result in the core:** no pair
  synergistic (Bliss, margin 0.02, >= 48/64 sets); all additive or mixed under linear damage; every pair beats its better single
  64/64; under threshold damage CD19 depletion + activation block is sub-additive (62/64). **Class:** C. **Evidence:** Hypothetical.
- **Competing:** a real synergy through mechanisms the core lacks (T-cell help, kidney-local inflammation, H-04/H-07).
- **Falsify in data:** a combination trial whose add-on gain exceeds independent action of its components.
- **Status:** TESTED in simulation; negative for synergy. **RLN relevance:** direct (combination regimens).

### H-10 Both-or-neither switch for the kidney-local loop (C13, round 237)
- **Hypothesis (generated):** if refractoriness is a self-sustaining kidney-local loop (H-04 / S4), neither systemic B-lineage therapy
  nor a transient kidney-directed (e.g. myeloid / TGF-beta) therapy alone ends it; together, above a dose threshold, they switch it
  off durably. **Math:** C13 sketch, 90-day local hit >= 2x extra clearance plus plasma-directed therapy -> L 0; either alone -> L 2.6-2.9.
- **Novel because:** current escalation adds or switches systemic agents; this predicts a required pairing with a local agent and an
  all-or-none dose response. **Competing:** S1, S2, S5; a monostable local state (then a local agent alone would work, gradedly).
- **Falsify:** a kidney-directed agent alone giving graded durable remission in refractory LN, or the pairing failing at full dose.
- **Evidence:** Hypothetical (declared, assumed bistability). **Class:** C. **Status:** GENERATED; depends on H-04 replicating first.
- **BQ2 (r242, Hypothetical, 64 sets x 2 damage forms):** switch holds on every set: local hit alone 0/64, best systemic regimen
  alone 0/64, both 64/64 responders. Structural (loop declared). Trial consequence: S4 share caps power of any systemic-only trial.
- **Testability (r239 count):** 0 of 8 registered LN trials of complement / macrophage / TGF-beta agents pair them with a deep
  B-lineage therapy; all are add-ons to standard care. Watch NCT07760480 (repeat biopsy for residual macrophages, completion 2028-04).

### H-11 Proteinuria lags immunological remission (cross-field transfer from membranous nephropathy, round 246)
- **Observation (other context, T1->T2):** in membranous nephropathy treated with rituximab, anti-PLA2R decline precedes the fall in
  proteinuria; among immunological responders 59% reach complete/partial remission by 12 months and 88% by 24 months (Beck 2011,
  PMID 21784898, n 35, 25 antibody-positive). The serology-to-proteinuria lag is months long.
- **Hypothesis (generated):** part of LN "discordance" (serology cleared, proteinuria kept; G13 r241) is a slow repair lag (call it
  S6), not damage (S2) or a kidney-local loop (S4). The core has no such timescale: proteinuria follows activity within weeks
  (k_clear 0.1/day), so BQ2's 52-week responder fractions may be optimistic for every regimen alike.
- **Discriminating signature:** S6 = proteinuria falling over time after serology clears; S2 = flat; S4 = flat or rising.
  Descriptive check on the two G13 cases with serial values: 39935484 P1 flat (2.6 g/day to 2 years) and 41266084 rising
  (2.78 -> 3.27 g/g, 6 -> 12 months) - neither looks like lag (n 2, not a test).
- **Competing:** S2, S4; nephrotic-range baseline (slower resolution); concurrent RAAS blockade changes.
- **Model step (if pursued):** a podocyte-repair state between activity and UPCR with a months-scale time constant; must pass a
  rule-9 pre-check (does it change any BQ2 ranking or only the responder level?). Needs a PREREG before any build.
- **Evidence:** Hypothetical in LN (T2: plausible in lupus, evidence from another glomerular disease). **Class:** C. **Status:** GENERATED.


- BQ6 (r258, H-04/H-10): S4 share from repeat biopsies is UNDERPOWERED (3 studies, n 36). Descriptive: 64% (33-86%) of non-responders still active, so S2 is not the majority. The S4 proxy (activity despite serological quiescence) is unreported in open data. Emerging at most.
- BQ7 (r261, H-05 damage): UNTESTABLE on open data so far. Rescue cohorts in refractory LN do not report baseline chronicity (0/15 open full texts; 2026 SR 42806593 has no histology field). Two old abstracts point toward damage (3391988, 21794337), with no numbers.
- BQ2/BQ4 (r263, descriptive): with BQ6's damage-only share 0.36, trial size is driven by the S2 share. Activity enrichment halves n with no S4, about -37% at S4 1/4 of active (audit r265); an S4 marker saves <= 1/3. Hypothetical.
- BQ8 (r268): plasma-cell lever UNRESOLVED (n 23). Post hoc triangulation of anti-CD20 rescue, plasma-cell rescue and BQ6: damage-only (S2) share about 0.14-0.23 among rescue-eligible refractory LN. Hypothetical; model-dependent.
- Audit r270: the r268 band is mix-dependent; the non-responsive share S2+S4 is 0.14-0.38. New Hypothetical: LUMEN fits 70% anti-CD20 rescue only if S1 is under ~3/4 of active refractory patients.
- BQ9 (r271): damage-only non-response after CAR-T. 3/19 refractory LN CAR-T recipients did not respond, and all 3 were attributed by their authors to chronic damage or podocytopathy, with no residual B cells (41612420, 41644365). Class: supports LUMEN S2. Label: Emerging (n 19).
- r273 (post hoc, Hypothetical): joint fit of 3 rescue classes gives non-responsive share S2+S4 = 0.15 (0.07-0.26), robust to the S1:S5 mix; narrows audit r270's 0.14-0.38.
- BQ10 (r274): in BLISS-LN (n 446), relapsed LN has a renal response RR of 0.71 vs new-onset, but the belimumab gain is not smaller. The relapse deficit is partly treatable, not damage-only. Hypothetical (one trial).
- Audit r275: the BQ9 entry is corrected. Only 1/3 CAR-T non-responders is explicitly attributed to chronic damage; the other cohort gives a group-level association only. Label: Emerging (weak).
- BQ11 (r278): in 41612420, 8 of 9 complete renal responders are listed with active-class lesions (IV/III A/C) about 1 year after BCMA-CD19 CAR-T. This conflicts with the text ('reduced proliferation'). If it holds, histological activity persists in clinical responders and does not mark S4. Hypothetical; check the source's supplement.
- r279: the r278 entry is withdrawn as likely a labelling artefact. Responder residual activity is 21/98 (0.21) vs 0.64 in non-responders (OR about 6.7, descriptive).
- BQ12 (r283): challenge to LUMEN's S1 long-lived plasma-cell reservoir. External 43072371 (Cell 2026): lupus autoantibody plasma cells are short-lived and B-cell-replenished, and recurrences after CD19 CAR-T come from new B cells. Clinically, CD19-class relapse is 3/35. Class: negative evidence for a model assumption. Emerging (1 external study plus thin clinical data).
- S1R (r286): LUMEN's reservoir refractory type (S1) depends entirely on the long-lived plasma-cell assumption. At a 3x shorter lifespan it vanishes, and the plasma-cell lever becomes +0.07, consistent with BQ8 and 43072371. Hypothetical (simulation, 64 sets).
- S1W (r291): LUMEN's 'reservoir refractory' type is a slow responder. All week-52 anti-CD19 failures respond by week 104 (64 sets x 2 forms). Hypothesis for the field: part of apparent CD19-therapy refractoriness in LN may be read-out timing. Hypothetical (simulation).

- Lead (r373, BQ30): SLE drug-vs-placebo OR smaller in trials with more US sites (SRI-4 k 40, OR 0.52 all-US vs none, p 0.019); BICLA not replicated. Class: generated lead, not a discovery. Transfer tier: n/a. Next: BQ30-F time-forward test. [r378: EXPLORATORY after reviewer R-20261211-1: 1 of 5 modifier tests, Bonferroni p 0.095.]

### H-12 Human genetic support for the target predicts relative drug effect *within* SLE (BQ32, round 426)

- **Hypothesis:** in the SLE/LN trial corpus, drugs whose target carries human genetic association
  evidence for SLE have larger relative effects. **Novel because:** genetic support predicting
  *approval* across indications is class A (Nelson 2015, King 2019, Minikel 2024); predicting the
  *graded effect size within one disease's corpus*, with indication and endpoints held fixed, has not
  been tested, and the project had no genetics axis.
- **Test (PREREG-BQ32, experiments/bq32-genetic-support):** Open Targets MONDO_0007915
  `genetic_association` datatype only (`clinical` and `literature` excluded as circular), 32 mapped
  targets, 40 genes, max-over-genes; effects = target-level inverse-variance log OR from BQ31.
- **Result:** Spearman rho **-0.074** SRI-4 (n 23, CI -0.472 to 0.335), **+0.198** BICLA (n 17),
  **+0.116** LN (n 12). Signs disagree; all CIs include 0; binary contrast p 0.66-0.76. Pre-registered
  prediction (rho > +0.3) **FAILED**. Verdict by the pre-registered rule: **INCONCLUSIVE** (not
  REFUTED - the SRI-4 CI does not exclude +0.3). Power ~0.6 at rho 0.3, declared before running.
- **The declared leak mattered:** dropping TLR7/8 and TYK2 (the two targets whose scores I had seen
  before pre-registering) removes all of BICLA's positive signal (+0.198 -> +0.010) and pushes SRI-4
  to -0.240. The positive-looking result was entirely those two points.
- **Descriptive, post hoc, Emerging (n 32 targets):** none of the 8 targets scoring >= 0.5 is the
  target of an approved SLE/LN drug. Approved targets score BAFF 0.000, IFNAR 0.211,
  calcineurin 0.039; CD20 - the largest relative effect in both SLE tables - scores 0.000; IL-2R
  (0.638) sits at the bottom of both. In SLE, genetic support has tracked disease biology rather than
  druggable intervention points. **Competing:** genetically supported targets harder to drug or
  mis-dosed; 2026 snapshot post-dates trials; max-over-genes understates multi-subunit targets.
- **Falsify / re-open:** >= 40 targets with both a trial effect and a genetics score (about +17, as
  SLE pipeline trials report), or a within-target dose-response test separating "wrong target" from
  "wrong molecule". **Evidence:** Hypothetical->INCONCLUSIVE. **Class:** C. **Status:** OPEN,
  underpowered. **RLN relevance:** indirect (candidate prioritisation).
- **Not added to LUMEN as a ranking input** (rule 7 decision, round 426).

### H-13 note - rank identifiability is the binding constraint (BQ31, round 426)
- Not a biological hypothesis; recorded here because it bounds every ranking claim the project can
  make. Across LN renal response, SRI-4 and BICLA, **2 of 846 molecule pairs** have non-overlapping
  95% bootstrap rank intervals, and `lumen forecast` emits the identical pooled prior for every
  molecule. **Supported** (property of the committed corpus). Consequence: tiers only, never 1..N.

### H-14 Separation from the corpus mean carries information; pairwise rank does not (BQ33, round 426)
- **Hypothesis:** the sign of a molecule's separation from the pooled corpus mean predicts what
  happened to its SLE/LN programme, even though pairwise rank order is unidentified (BQ31).
- **Result (PREREG-BQ33, pre-registered before outcome ascertainment):** concordance **9/10**
  (binomial p 0.0215) among separated molecules; **7/30** among non-separated (sign of raw pooled
  log OR); blind-only subset 5/6 (p 0.2188); excluding obinutuzumab 8/9 (p 0.0391). Positive
  separation as a screen for ADVANCED: precision 0.60 (n 5) vs corpus base rate 0.111, Fisher
  one-sided p 0.0065. Single discordant case: PF-04236921 (positively separated, programme stopped).
- **Verdict by the pre-registered rule: SUPPORTED. Evidence: Emerging** (n 10 scorable molecules).
- **Declared confound, not removable:** development outcome is not independent of the corpus - a
  sponsor reads its own phase 2 and decides whether to continue. The statistic recovers the field's
  own judgement; it is NOT shown to predict clinical truth. The ADVANCED half (approvals, positive
  phase 3) is the informative half; the STOPPED half is close to circular.
- **Post hoc note:** the pre-registered negative control (7/30) is structurally low because the
  corpus mean is positive, so nearly every non-separated molecule carries a positive sign while
  nearly every programme stops. The screen statistic was added for this reason and is reported
  beside, not instead of, the pre-registered numbers.
- **Consequence for LUMEN:** tiers built on separation sign are defensible; a 1..N ranking is not.
  Used in `docs/RANKING-refractory-SLE-LN-2026-12-31.md`. **Class:** C. **Status:** OPEN, re-score
  as PENDING molecules (deucravacitinib, litifilimab, enpatoran, cenerimod, rituximab) read out.
