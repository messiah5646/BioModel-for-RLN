# Big questions (status refreshed 2026-12-09 round 306: BQ1-BQ13 parked or UNDERPOWERED; CAC/CAC-2 UNDERPOWERED; SINF ROBUST; see the end of the file)

Original brief (Thomas, live 2026-12-08 08:43 UTC: "why are the rounds so small, make the questions bigger")

**Absolute drug effects and trial sizes are PROVISIONAL:** the control arm over-responds (0.72 vs 0.51, k 3, n 219, r298; 0.47, k 4, n 287, r301) and rescue under-responds (0.43 vs 0.70, n 445, r264). **Update r308: calibrate-then-validate FAILED (RT-1); absolute drug effects and trial sizes are NOT REPORTED. Rankings only** (R-20261209-1; rankings checked robust to SOC strength in r304).

From round 240 on, the loop works on a few large questions instead of single checks. Each question is a multi-part programme
under ONE umbrella PREREG (all parts, decision rules and the final synthesis fixed up front; rule 12b: analysis >= 1 h after the
push). Parts run across consecutive half-hour slots; each slot finishes one part and commits it; the question ends with one
synthesis round that states the answer and the decision it changes. Small checks that belong to a question are folded into it.
Rules 7-12, 9c, Part 0 and Part 0.13 still apply. Audits (rounds ending 0/5) continue.

## BQ1 - What makes lupus nephritis refractory? (registry H-01, H-04, H-05, H-10; C9 S1-S5)
Parts: (A) G13 discordance count (already pre-registered, a5f5540); (B) systematic per-patient extraction from every open report
of deep B-lineage therapy in LN (serology, proteinuria, eGFR, repeat biopsy over time); (C) fit the competing explanations as
model variants (S1 reservoir, S4 kidney-local loop, S5 severity tail, S2 damage-only) to those trajectories and compare them
(information criteria + leave-one-patient-out); (D) synthesis.
Decision: which explanation(s) the published refractory trajectories support. If one wins clearly -> LUMEN gets a refractoriness
state of that kind (C9 re-opens with a new data type); if a mixture -> a patient-type classifier rule; if none separates -> parked
with the data it would need.

## BQ2 - Which treatment regimen and which trial would refractory LN need? (G12, C13, `lumen simulate`)
Parts: (A) regimen search in the core + C13 loop: class pairs, sequencing, timing and dose, under each refractory type and each
damage form; (B) robustness map: which regimens win across types, which only in one; (C) trial design: enrichment (e.g. the
discordance signature), endpoint and n needed for the best regimen vs standard care, with `lumen simulate`; (D) synthesis.
Decision: a ranked, type-specific regimen list with the trial size each needs (Hypothetical design guidance), or "stratify first"
if no regimen is robust across types.

## BQ3 - Can the shipped forecaster be scored prospectively now? (drug_effect slot, W1, G1)
Parts: (A) status of all frozen W1/G1 trials through the ClinicalTrials connector; (B) extract posted results through the
connector (the shell cannot reach CT.gov) into the scorers' format; (C) score W1 and G1 if >= 5 trials are scorable (POW1 says
only gross errors are detectable); (D) synthesis.
Decision: first prospective verdict on the only shipped slot (PASS / gross-error FAIL), or a dated count of what is still missing.

## Status after round 244 (synthesis)
- **BQ1:** A (G13, r241) signature SEEN (borderline, n 3) but all attributed to chronic damage -> not S4-specific (count depends on the absolute UPCR rule: under BQ1's relative rule 41266084 is a responder, audit r245); B-C (r243)
  UNDERPOWERED (n_assess 6). Answer: open per-patient data cannot yet say what makes LN refractory; data needed listed (TODO).
- **BQ2:** A-C (r242) no robust regimen -> **stratify first**; S4 needs a kidney-local arm (0/64 vs 64/64, by construction of the declared C13 loop). Hypothetical. r263: at BQ6's damage-only share 0.36, the guidance becomes 'enrich for activity first'; an activity marker halves n with no S4 (about -37% at S4 1/4 of active, audit r265), an S4 marker saves at most a third (s2_s4_grid.json). (Earlier: conditional on an assumed S4 share; at S4 share 0 the all-comers trial needs ~10/arm and no stratification is needed; audit r255).
- **BQ3:** A (r240) 0/38 frozen trials have posted results -> no prospective verdict yet; re-check with W1 (2026-12-14).
- Next: **BQ4** (PREREG-BQ4): a marker separating active kidney-local disease from damage, and what its accuracy is worth in trial size.

## BQ4 - Is there a marker that tells S4 (active, kidney-local) from S2 (damage) after serology clears? (experiments/bq4-type-marker)
Parts: (A) urine-marker literature vs activity and chronicity indices; (B) use after B-lineage therapy (count); (C) marker
accuracy -> trial size on BQ2 outputs; (D) synthesis. Decision: marker candidate / not validated / none (biopsy is the cost driver).

## BQ5 - How long does proteinuria lag immunological control in LN? (experiments/bq5-lag, PREREG-BQ5)
Parts: (A) extract renal response at >= 2 time points per arm from open LN RCT reports; (B) fit a response time constant tau
(pooled, vs a constant baseline); (C) BQ2 trial n at the estimated tau; (D) synthesis. Decision: lag established / none / underpowered.
Opened r252 because BQ1-BQ4 are parked on 2027-2028 data (watch list r251) while tau can be estimated from published data now.

## BQ6 (r256): how common is the kidney-locked (S4) type among non-responders?
Why: audit r255 showed BQ2/BQ4-C trial-size gains need S4 share >= 0.25-0.3. Data: repeat-biopsy literature (activity vs chronicity in persistent proteinuria). PREREG experiments/bq6-s4-share/PREREG-BQ6.md. Status: r258 UNDERPOWERED (3 studies, 36 non-responders < 40). Descriptive p_act 0.64 (0.33-0.86): about 2/3 of non-responders still have histological activity, so damage-only is not the majority and the S4 share cannot be bounded below 0.25. The serology-quiescent subset (the S4 proxy) is unreported. BQ2/BQ4-C stay conditional.

## BQ7 (r259): does kidney damage explain why refractory LN fails rescue therapy?
Why: BQ1 to BQ6 are parked on missing post-therapy biopsies. BQ7 instead uses baseline chronicity index and rescue response, which published refractory cohorts do report. Part A is a cohort-level meta-regression; part B is per-patient. PREREG experiments/bq7-damage-rescue/PREREG-BQ7.md. Status: r261 UNDERPOWERED. 0 of 15 open rescue cohorts (and the 2026 rituximab systematic review of 445 patients) record baseline chronicity, so the damage-vs-rescue question is unmeasured in open literature.

## BQ8 (r266): is LUMEN's plasma-cell lever too strong?
LUMEN predicts plasma-cell-targeted rescue beats anti-CD20 rescue by +0.22 (S2 0.36) to +0.34. Checked against published bortezomib/daratumumab rescue cohorts. PREREG experiments/bq8-plasma-lever/PREREG-BQ8.md. Status: r268 UNRESOLVED. Plasma-cell rescue 0.82 (0.62-0.93, n 23) vs anti-CD20 0.70; difference +0.12 (-0.11 to +0.35). Post hoc: the two classes jointly imply a damage-only share of 0.07-0.23 (0.14-0.23 with BQ6). Audit r270: that band holds only at a 1:1 S1:S5 mix with no S4; across mixes, S2+S4 is 0.14-0.38. r273 joint fit with CAR-T: S2+S4 0.15 (0.07-0.26), mix-robust (Hypothetical).

## BQ9 (r269): does CAR-T break LUMEN's damage-only ceiling?
If S2 >= 0.14 (r268), no therapy exceeds ~0.86 renal response in refractory LN. Tested on published CAR-T LN cohorts. PREREG experiments/bq9-car-t-ceiling/PREREG-BQ9.md. Status: r271 UNDERPOWERED (n 19); pooled 0.78 (0.55-0.91), ceiling not broken. Audit r275: 1 non-responder explicitly attributed to chronic damage, and a second cohort reports a group-level association (Emerging, weak, for S2 existing).

## BQ10 (r272): does resistance build up with each LN flare?
Within trial arms, is renal response lower in relapsing than in new-onset LN? LUMEN's S2 accumulation predicts a risk ratio <= 0.86. PREREG experiments/bq10-relapse-accumulation/PREREG-BQ10.md. Status: r274 UNDERPOWERED (BLISS-LN only, 2 arms, n 446). Relapsed vs new-onset RR 0.71 (0.54-0.94). The belimumab gain is not smaller in relapsed patients, so the deficit is not damage alone (Hypothetical).

## BQ11 (r276): does a kidney-locked (S4) loop survive CAR-T?
The decisive data type BQ6 named: repeat biopsies in B-cell-depleted LN patients after CAR-T. S4 SMALL (upper bound < 0.25) would deprioritise BQ4-C/S4-marker designs. PREREG experiments/bq11-s4-after-car-t/PREREG-BQ11.md. Status: r278 UNDERPOWERED (1 source, n 9, coding ambiguous: 8/9 or 0/9). r279: the 8/9 reading is likely a labelling artefact (responder activity base rate 0.21, P < 0.001); activity is about 3x as common in non-responders. Parked: re-open needs >= 15 post-CAR-T biopsies with activity index AND clinical response.

## BQ12 (r281): does BCMA coverage make CAR-T remissions in SLE more durable?
This is a second endpoint for LUMEN's plasma-cell lever: relapse after CD19-class vs BCMA-class CAR-T. PREREG experiments/bq12-car-t-durability/PREREG-BQ12.md. Status: PREREG pushed r281; harvest >= 1 h + 2 min later. Power: only a large gap (about 0.25 vs 0.05) is detectable.
Status (BQ12): r283 UNDERPOWERED (BCMA class 1 cohort, n 11). CD19-class relapse 3/35. External Cell 2026 (43072371) says lupus plasma cells are short-lived and B-cell-replenished, which challenges LUMEN's long-lived S1 reservoir (Emerging, 1 study).
S1R (r286): RECONCILES. With a d_Pl 3x shorter (replenished plasma cells), S1 becomes fully CD19-responsive and the plasma-cell gap drops to +0.07 (S5 only). BQ2 plasma-cell regimens lose their S1 rank (Hypothetical).
S1W (r291): SLOW. 36/36 S1 week-52 non-responders respond by week 104 under anti-CD19. S1 is relabelled 'slow responder'. BQ2 ranked 104-week read-outs higher (model ranking, Hypothetical, not validated, not advice; withdrawn r293) for CD19-agent refractory-LN trials (Hypothetical).

## BQ13 (r292): does B-cell-depletion benefit grow from week 52 to 104?
Real-world check of r291 (S1 slow responders). PREREG experiments/bq13-late-response/PREREG-BQ13.md. Status: PREREG pushed; harvest >= 1 h + 2 min later.
BQ13 r293: LUMEN's fixed prediction is DD <= 0 (the control flare resolves anyway). r291's 104-week read-out ranking (not advice) is withdrawn because S1W had no untreated control.
BQ13 r294: UNDERPOWERED (only NOBILITY, n 125; DD +0.06, CI -0.16..0.29). Lead: the model's control arm resolves while the real SOC arm stays flat.

## BQ14 (r309): does LUMEN's regimen ranking survive mis-scaled drug strengths?
After RT-1 failed (r308), rankings are LUMEN's only output. PREREG experiments/bq14-strength-perturb/PREREG-BQ14.md. Status: PREREG pushed; run >= 1 h later.
BQ14 r311: ROBUST. The top regimen is stable under per-class strength x[1/3, 1] in 5/6 cells; S4-threshold is a tie between two antibody-clearance regimens. Rankings stay LUMEN's output (Hypothetical, not patient-validated).

## BQ15 (r312): is antibody clearance, LUMEN's top-ranked component, borne out in patients?
Model: ~100% of non-S4 patients respond. PREREG experiments/bq15-antibody-clearance/PREREG-BQ15.md. One-arm test; the comparative test was skipped (power < 0.5).

**BQ15 result (r314): UNDERPOWERED** (k 1, n 11). Immunoadsorption cohort 6/11 remission by 1 y (0.55, 0.28-0.79) vs model ~1.0; descriptive only. Parked.

## BQ16 (r316): does the antibody-clearance top rank survive real-world delivery?
PREREG experiments/bq16-clearance-delivery/PREREG-BQ16.md. Apheresis courses vs FcRn-type sustained lowering vs plasma-cell targeting; simulation.

**BQ16 result (r319): IMPLAUSIBLE-STRENGTH.** Apheresis worse than plasma-cell targeting in 6/6 cells, FcRn 60% in 5/6, FcRn 75% ties (3/6). Antibody clearance top rank flagged (rule 8 entry). Hypothetical.

## BQ17 (r321): does plasma-cell targeting lead at delivered strengths?
PREREG experiments/bq17-plasma-delivery/PREREG-BQ17.md. 6-month course set by antibody fall vs FcRn-type 60% lowering; simulation.

**BQ17 result (r324): FCRN-LEADS.** A 6-month plasma-cell course trails FcRn-type 60% sustained lowering on 2-year damage (0/6, 1/6 cells); response equal. Hypothetical.

## BQ18 (r326): does the efgartigimod LN RCT support the delivered-strength leader?
PREREG experiments/bq18-efgartigimod-ln/PREREG-BQ18.md. NCT05810948, week-24 UPCR, directional.

**BQ18 result (r329): UNAVAILABLE.** No public results for NCT05810948; re-check at W1 weekly.

## BQ19 (r331): at a matched antibody fall, does drug class matter, or only duration?
PREREG experiments/bq19-matched-class/PREREG-BQ19.md; simulation.

**BQ19 result (r334): CLASS-NEUTRAL.** Class winner flips with damage form; ranking names only sustained antibody lowering. Hypothetical.

## BQ20 (r336): does BQ19 class-neutrality survive short-lived plasma cells?
PREREG experiments/bq20-class-plasma-life/PREREG-BQ20.md; simulation.

**BQ20 result (r339): CONDITIONAL.** Under short-lived plasma cells (x3, x10) sustained antibody clearance is best in 6/6 cells; class-neutral only under long-lived plasma cells. Hypothetical.

## BQ21 (r341): BQ20 and S1R with the plasma-cell pool held
PREREG experiments/bq21-pool-held/PREREG-BQ21.md; simulation.

**BQ21 result (r344): ROBUST-NEUTRAL; S1R-CONFIRMED.** No class named with the pool held; S1 responds to SOC under fast turnover (0.94-1.00). Hypothetical.

## Real-data big questions (from 2026-12-10, rule 9g; Thomas agreed to "point the loop at a question real data can answer")
BQ1-BQ21 are parked on missing patient data or answered in simulation only. BQ22-BQ25 use data already committed in the repo or reachable through the working connectors, so each can end in a real verdict. Order: BQ22 > BQ23 > BQ24 > BQ25. Each starts with a count/power pre-check (rule 9 (iv)) and an umbrella PREREG (rule 12b).

## BQ22: does lowering antibodies predict clinical benefit across real lupus trials?
Data: data/real/ctgov/lupus_with_results.json.gz and lupus_outcomes_long.csv (18 trials report anti-dsDNA, 23 report C3). Parts: (A) count trials with serology change AND a response endpoint in both arms; (B) extract drug-minus-control serology and response differences; (C) weighted trial-level regression vs a no-slope null; (D) synthesis. Decision: LUMEN's "sustained antibody lowering" ranking kept (with an empirical slope) or flagged "premise not supported by trial data", which stops further antibody-class simulation.

## BQ23: does LUMEN's class ranking match observed LN trial effects?
Data: experiments/lumen-bench/resp_table_plus_pub.csv (LN RCTs by class). Parts: (A) map trial arms to LUMEN classes, count classes with >= 2 trials; (B) fixed LUMEN ranking from committed runs; (C) rank agreement vs chance; (D) synthesis. Outcomes are known to the project; disclose it.

## BQ24: what does each drug class cost in serious infections?
Data: adverseEventsModule of the 232 committed trials. Parts: (A) class map + count; (B) per-trial drug-vs-control serious infection and SAE risk ratios; (C) random-effects pooling by class; (D) synthesis. Decision: empirical harm weights in lumen/layers/harm.py, or harm stays declared.

## BQ25: does human genetic support for a target predict trial effect in lupus?
Data: Open Targets connector (SLE MONDO_0007915, LN MONDO_0005556) for targets of the pooled-prior trials. Parts: (A) count distinct targets with outcomes + power; (B) genetic scores frozen before linking to outcomes; (C) association vs null; (D) synthesis. Decision: genetic-support term in drug_effect or a recorded negative.

**BQ22 result (r349): INCONCLUSIVE.** k 8 RCTs, Spearman 0.21 (CI -0.58 to 0.80); serology change does not help predict response gap (LOO 0.076 vs null 0.080). No decision changed.

**BQ23 result (r352): NOT-DISCRIMINATING.** CD20 +0.052 vs co-stimulation +0.025 pooled RD (k 4 vs 5); diff +0.027 p 0.32. PALIZADE (plasma-cell, k 1) -0.14 descriptive.

**BQ25 result (r356): NOT-SUPPORTED.** Gene-level Open Targets SLE genetic score vs pooled SRI-4 log OR: r -0.07 (CI upper 0.35), k 23 targets; drug_effect unchanged.

**BQ24 result (r358): NOT-SEPARABLE (borderline).** Any SAE across 7 classes p 0.052 (k 51, n 20,130); serious infection p 0.42. BAFF RR 0.85, B-depletion 1.30, JAK 1.23.

## BQ26: do higher doses beat lower doses within lupus RCTs?
Data: lumen-bench SRI-4/BICLA/LN tables, 34 trials with >= 2 dose arms. Decision: dose term in drug_effect (time-forward test) or exchangeable arms confirmed. PREREG r359.

**BQ26 result (r362): FLAT.** High vs low dose within 34 lupus RCTs: OR 1.07 (CI 0.94-1.21); exchangeable dose arms Supported.

## BQ27: do SRI-4 and BICLA agree within the same lupus trial?
Data: lumen-bench SRI-4 + BICLA tables, 21 trials reporting both. Decision: pool endpoint priors (time-forward test) or keep separate. PREREG r363.

**BQ27 result (r364): CONCORDANT (just).** SRI-4 vs BICLA within 21 trials: Spearman 0.61, no offset; BQ27-F queued.

## BQ28: does a drug effect shrink when placebo response is higher?
Data: SRI-4 table, 40 trials; attenuation-corrected slope of drug-arm logit on control-arm logit (1 = constant OR). PREREG r367.

**BQ28 result (r368): INCONCLUSIVE.** No ceiling across 40 SRI-4 trials; corrected slope 1.37 (CI 1.04-1.85), raw 1.02; correction-dependent.

**BQ29 result (r371): INCONCLUSIVE (narrow).** OR per decade 0.99 (CI 0.78-1.26), k 40 SRI-4; no trend; STABLE band missed by 0.01-0.02.

**BQ30 result (r373): SMALLER-IN-US (primary).** OR 0.52 all-US vs no-US (CI 0.30-0.90), k 40 SRI-4; BICLA 1.00 (no replication). Emerging; BQ30-F queued.

**BQ30F result (r376): SITE-TERM-HELPS (thin).** SRI-4 held-out error -11% (boot -19% to +2%); BICLA +7%; within-target OR 0.52. Optional Emerging site adjustment queued (H-SITE).

## BQ31: which registry-visible feature predicts whether a lupus trial ever posts results?
Data: ClinicalTrials.gov counts over lupus phase-2/3 randomised trials whose primary completion was at least 24 months
ago (the same base population as rounds 405 and 408), four features, trivial baselines 0.545 unscreened and 0.712
industry-only. Decision: whether the prospective record can be screened for reportability at all. PREREG r411
(commit 58003c6), result r412 (e50456b).

**BQ31 result (r412): SCREENABLE.** Industry lead sponsor + at least one listed US site = 93/108 posted, **0.861**
(Wilson 0.783-0.914), against 0.545 unscreened and 0.712 industry-only - **Supported, n 108 trials**; FDAAA
applicability as mechanism is **Emerging**, because a US site is a proxy for the obligation and not the obligation.
Phase 3 adds +0.013, enrolment >= 200 adds +0.079, the US site adds +0.149, and the pair adds 0.001 while halving the
pool, so the simplest rule is the strongest. Implemented as screen rule 8 in r417; its measured cost (22 -> 5
candidates, all four LN candidates removed) is with Thomas in `docs/TODO-for-Thomas.md`.

**Numbering correction (round 423).** Rounds 411-412 and 417-421 call this question **BQ26**, which was already taken by
the dose-response question of round 359. Two different questions therefore carry the same label in the queue, the
decision log, COMPLETED_WORK, the preprint's sources line and the Notion log. **The question is BQ31 from here on.** The
directory `experiments/bq26-posting-propensity/` keeps its name on purpose: its path is cited in the preprint and in
published Notion entries, and breaking those citations to tidy a label would cost more than the label is worth. A
reader meeting "BQ26" in anything dated 2026-12-20 should read BQ31; anything dated 2026-12-10 is the dose question.

