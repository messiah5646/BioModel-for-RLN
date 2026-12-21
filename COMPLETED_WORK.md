# COMPLETED_WORK (Part 0, s0.8) - do not redo (status 1 unless a re-open condition is met)

Detail and n for each line: docs/RESEARCH-LEDGER.md and the round doc named.

- Pooled-prior trial forecaster, shipped (r127; refinements O1-O3 do not beat it, r151-154). Calibration fails (CAL1, r161).
- Settled FAIL, not to be re-tested (rule 8): early read-out update (RT-1..4, r136/141), control-arm rates (O2, r154), blood IFN as a
  usable state (r117-123, G3 r196), learned virtual cell (VC-1 r142, VC-T r187), flare prediction (r122), mechanistic prediction
  (r50-85).
- Identifiability of the six-state core: structural zero, feedback cannot rescue it, severity worth 437x, chronicity falsified (r40-61).
- Transfer: IgAN underpowered (G2 r194), DKD inconclusive (G4 r198).
- Cure / immune reset: gated, open data cannot identify cure (CURE1-4, r173-174).
- Tooling: gates, gate ETA, score, score_w1, extract, repro (C1-C7, r199-207); power calculators (C11 r228); gate-check CLI (C12 r229).
- Controllability layer + harm readout (C8 r208, C10 r212); robustness G5 (r214).
- Gated delivery, fully mapped: depends on damage form (G6 r218), holds for all classes (G8 r222), strength-specific for activation
  blocking (G9 r224), tolerates quarterly lag only above floor (G10 r227); open data cannot tell damage form (r219, C11 r228).
- Refractoriness as a state: parked, underpowered (C9 r211).
- Published low-range proteinuria vs kidney outcome: too thin to tell damage shape (G11 r233, 2 sources, n 259).
- Flagship preprint v0.4.0 (2026-12-08): narrowed to the trial-forecasting claim; supplement + changelog split out; reviewer pack v0.4. No new analysis.
- Effector-class combinations: always better than either alone, never synergistic in the core (G12 r236, 64 sets).
- Audit 240 PASS (G12, C13 bit-reproducible; G12 sequencing wording corrected). BQ3 part A: 0/38 frozen trials have posted results (r240).
- Does H-04's discordance signature appear in patients? Seen in 3 patients after deep B-lineage therapy, all attributed to chronic damage; not specific to S4 (G13 r241).
- Which regimen for refractory LN types? None robust across S1/S4/S5 and damage forms; S4 needs a kidney-local arm; trial must stratify (BQ2 r242, simulation).
- What makes LN refractory (per-patient, after deep B-lineage therapy)? UNDERPOWERED: 6 eligible patients (5 concordant, 1 S2) (BQ1 r243).
- Audit 245 PASS (241-244; BQ2 bit-reproducible; G13 count rule-dependence clarified).
- Is there a type marker for S4 vs damage? Candidate usCD163 / uTWEAK, not validated; never measured after deep B-lineage therapy (BQ4 r247-249).
- Does a proteinuria repair lag change trial size? Yes: tau 90 d -> 38-43 to 15 per arm (H-11 r250, simulation). Audit 250 PASS.
- r255 audit PASS + S4-share correction (experiments/audit-r255/AUDIT-r255.md)
- r260 audit PASS (rounds 256-259)
- r265 audit PASS (rounds 261-264; r263 overstatement corrected)
- r404 PUBLOOK: 0 of 7 overdue frozen trials has an extractable published primary endpoint -> CONFIRMED-NO-LOOK (experiments/rt-20261220-1-published-results/)
- r405 LAG: unposted-at-24-months fraction 105/231 = 0.455 -> DESIGN-UNSOUND; median lag NOT OBTAINABLE (no connector returns results-first-posted) (experiments/rt-20261220-2-reporting-lag/)
- r408 RESTRICTED: industry-restricted unposted-at-24-months fraction 42/146 = 0.288 (vs 0.455 all sponsors) -> MATERIAL-RISK (experiments/rt-20261220-3-restricted-unposted/)
- r412 BQ26: industry lead sponsor + >= 1 US site -> 93/108 = 0.861 posted (vs 0.712 industry-only, 0.545 unscreened) -> SCREENABLE (experiments/bq26-posting-propensity/)
- r415 USSITE: 17 of 39 frozen trials have a US site (0.436) -> STRUCTURAL; post hoc, newer registrations 3/19 vs older 14/20 (experiments/rt-20261220-5-us-site-share/)
- r416 audit of 411-415: PASS, one correction (NCT id order is a proxy for registration order, not an identity); docs/rounds/round-416-audit.md
- r417 rule 8 (reportability) coded, tests first, old screen byte-identical under --no-rule8; measured cost 22 -> 5 candidates and 4 -> 0 renal, decision put to Thomas
- r420 TREND: US-site decline real in direction (p 0.0187 de-overlapped) but 9.84 points vs a 10-point threshold -> INCONCLUSIVE; batch growth not redesigned; PREREG branch conflict disclosed; the self-reported 12b shortfall withdrawn at r421 (the gap was 60 min 22 s)
- r421 audit of 416-420 + R-20261221-1: PASS; withdrew round 420's false self-reported 12b breach (the gap was 60 min 22 s); all eight gaps in 398-420 verified from commit timestamps
- r422 W1 weekly: 0/39 posted, 0/7 overdue, BQ18 still UNAVAILABLE; controls all full; next weekly 2026-12-28
- r423: BQ26 label collision fixed - the posting-propensity question is BQ31 and is now in docs/BIG-QUESTIONS.md; paths and historical labels deliberately left unchanged
