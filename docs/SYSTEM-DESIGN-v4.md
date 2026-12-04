# LUMEN — System Design v4.0 (final form)

**Status: canonical architecture spec, 2026-11-29 (round 182, F4 final audit). Supersedes v3.0 (round 148,
`docs/SYSTEM-DESIGN-v3.md`).** Code: package `lumen/` on branch `rounds-70-72`, frozen at commit a49a5c4; md5 of
every load-bearing file in `docs/V4-CODE-MD5.tsv` (45 files). Evidence labels follow `claude/where-this-stands.md`
(round 182). This document adds no new empirical claims.

## 0. The one-paragraph version

LUMEN is a **gated trial forecaster for lupus nephritis and SLE**. It has eight L3 slots. **One ships**: the
drug-effect pooled prior, which gives a relative effect (log odds ratio) with a 95% interval for a planned trial
(Supported, n 50 trials time-forward). **Two are gated** and print only labelled, non-headline output: the trial
simulator (`lumen simulate`) and the reset-therapy design check (`lumen reset-check`). **Five failed** their held-out
tests or a power pre-check and print nothing: control rates, a learned cell state (the JEPA / virtual-cell slot), flare,
the mechanistic core as a predictor, and (since round 196, G3) the patient IFN set point, which has no open data to
give it a consumer. Each slot names the one result that would re-open it. The
system's main value is that it says plainly what open lupus data can and cannot forecast, and keeps a write-once
prospective record (38 unreported trials) that will score it out of time.

### 0.1 What changed from v3, and why

| v3 (round 148) | v4 (round 182) | Reason |
|---|---|---|
| CLI: `forecast`, `status`, `verify` | + `simulate` (F1, r178), `reset-check` (CURE4, r174) | "Fast-forward trials" goal; reset-therapy design question |
| Registry of modules | + **slot map** `registry.SLOTS` (8 slots: status, label + n, headline, re-open); `lumen status` prints it and exits 1 if the map check fails (F3, r181) | Only shipped slots may headline; layers read status from the registry so they cannot drift |
| Prints P_benefit | P_benefit not printed; "historical base rate, calibration not shown" (CAL1 r161, R-20261128-1 r168) | Neither printed probability is calibrated time-forward (n 50 trials) |
| O1 / O2 / O3 refinements as candidates | Settled: none beats the pooled prior (n 50 trials each; INCONCLUSIVE / FAIL / INCONCLUSIVE); re-open only via W3 at a pre-stated n | Rule 8, POW1 (r167) |
| Freezes by convention | **Write-once** writer for freezes and result JSONs; re-runs go to `.reruns/` and must match minus stamps; a test fails on any bare write (r158, r176) | Reviewer R-20261127-2, R-20261128-5 |
| Prospective record 21 trials | 38 unreported trials (W1 13 LN + 8 SLE, W3 batch 1 17), 8 freeze files, md5 in FROZEN-MD5.tsv | W3 rolling freeze (r169-172) |
| 17 tests | 62 tests | F1, F3, CURE4, write-once guards |

## 1. Design constraints

C1-C18 of v3 stand. New in v4:

| # | Finding | Consequence |
|---|---|---|
| C19 | Printed probabilities over-predict time-forward by about +0.11 (CAL1, Supported n 50 trials) | No probability of benefit is printed; the base rate is labelled "calibration not shown" |
| C20 | Prospective scoring at n 21 detects only gaps ≥ 0.30 (POW1, simulation) | W1 is a gross check; refinements re-open only through W3 at a stated n (50 / 100) |
| C21 | Cure after reset therapy is not identifiable from open current-status data (r173, Count: 23 patients) and is identifiable in design only against a named alternative (CURE4, Hypothetical) | `reset_therapy` is a design lookup naming its alternative (matched Weibull), with a frailty caveat; never prints "cure" |
| C22 | Assurance is not validated (CAL1(b) INCONCLUSIVE, n 50; prospective look at 50 scored trials) | `simulate` prints assurance labelled "not validated ... prospective check pending (k of 50 scored)" |

## 2. Layers

```
  L5  PROSPECTIVE RECORD   9 write-once freezes (r90, W1 LN x13, W1-SLE x8 + O1/O2/O3, REC1 x21, W3 batch 1 x17, G1 x36 reasoning-model, r193)
       ^
  L4  REGISTRY + SLOT MAP  modules (status, label + n) grouped into 8 L3 slots; final_form_ok(); only 'shipped' headlines
       ^
  L3  SLOTS                drug_effect SHIPPED | simulate, reset_therapy GATED |
       ^                   control_rate, cell_state, flare, mechanistic FAILED
  L2  BASELINES + GATE     M0 null, M1 pooled, C0 carry-forward; IV-MSE, log score, coverage; rule-2b verdict
       ^
  L1  MEASUREMENT          ArmCount, Observable, combinable, check_visits
       ^
  L0  PROVENANCE           FROZEN md5 (verify), write_once, stamp, fetch.sh manifests, V4-CODE-MD5.tsv
```

| Layer | Code |
|---|---|
| L0 | `lumen/provenance.py`, `scripts/provenance/fetch.sh`, `scripts/provenance/stamp.py` |
| L1 | `lumen/contracts.py` |
| L2 | `lumen/baselines.py`, `lumen/gate.py` |
| L3 | `lumen/layers/drug_effect.py` (wraps `experiments/lumen-bench/lumen_forecast.py`, md5 2c11b9a5), `lumen/layers/simulate.py`, `lumen/layers/reset_therapy.py` (reads `experiments/cure/cure4_result.json`); unshipped candidates `lumen/candidates.py` |
| L4 | `lumen/registry.py` (`REGISTRY`, `SLOTS`, `status_of`, `final_form_ok`) |
| L5 | `experiments/lumen-bench/prospective/` (+ `FROZEN-MD5.tsv`), freeze scripts in `experiments/lumen-v3/` and `prospective/*/` |
| API | `lumen forecast | simulate | reset-check | status | verify | gates` (`lumen/cli.py`; `gates` added v4.6, round 199) |

## 3. The slot map (copied from `lumen status`, round 182)

| Slot | Status | Headline | Evidence (label, n) | Re-open |
|---|---|---|---|---|
| drug_effect | SHIPPED | pooled-prior log OR + 95% interval (none with `--early`) | Supported, n 50 trials time-forward; no refinement beats it (n 50 each); no early rule validated (RT-1 Emerging, n 7); printed probability not calibrated (CAL1, n 50) | W1 (≥ 5 scored; gross errors only); O1/O3 via W3 at n ≥ 50 |
| reset_therapy | GATED | none | Hypothetical (CURE4 simulation); open data cannot identify cure (Count: 23 patients) | CURE5 frailty-robust criterion, or open per-patient relapse times ≥ 10 y |
| simulate | GATED | none | Procedural: 10 synthetic checks pass; assurance not validated (CAL1(b) INCONCLUSIVE, n 50) | AMENDMENT-W3-assurance look at 50 (then 100) scored trials |
| patient_state | FAILED (v4.4, round 196) | none | Supported, n 135 placebo patients: IFN set point, 6-11% better than carry-forward; no consumer; Count: 5 open trials/pools give response by IFN stratum (455 IFN-low patients), power 0.74 < 0.80 for an interaction ratio 2 (G3, Hypothetical simulation) | a consuming module, pre-registered against carry-forward |
| control_rate | FAILED | none | Supported, n 50 trials (O2 FAIL); covariates INCONCLUSIVE (n 60), LN FAIL (n 20) | W3 scoring of frozen O2 predictive at n ≥ 20 |
| cell_state | FAILED | none | Emerging, n 11 patients: VC-1 1.32x worse than population average; MS-to-lupus transfer FAIL (VC-T, Emerging, n 23 lupus, 12b-timed, round 187) | open longitudinal sc set ≥ 30 patients |
| flare | FAILED | none | Supported, n 39 patients (34 flares, one cohort) | a new data type |
| mechanistic | FAILED | none | Count: lost to a 0-1 parameter rule on six observables | beats persistence out-of-sample, pre-registered |

Count: 1 shipped, 2 gated, 5 failed (since round 196; was 1/3/4 at round 182). `final_form_ok()` returns no problems.

*Sync note (audit round 200): drug_effect evidence also carries two scope lines (registry v4.2/v4.5): transfer to IgAN untested (Count: 6 scored < 8, G2 round 194); transfer to DKD not shown (INCONCLUSIVE, n 14 trials, G4 round 198). Tests: 71 (round 199). Display sync only; no new claim.*

## 4. Module lifecycle (unchanged from v3, plus two gates)

```
 idea -> candidate code (synthetic tests only) -> decision line (rule 7) -> PREREG pushed
      -> (>= 1 h, rule 12b; model-changing amendments restart the clock) -> fetch.sh / analysis -> gate.verdict
      PASS -> module 'shipped' (label + n), new md5-frozen file; slot status updated in SLOTS
      FAIL -> 'failed' + re-open condition; rule 8 if asked >= 2 times
      INCONCLUSIVE / UNDERPOWERED -> stays a candidate; no re-test without new data
 new in v4: (a) detectability simulated before spending runs on a test (POW1, r173 lesson);
            (b) a slot may change status only by editing SLOTS, and tests check headline <-> status agreement.
```

Invariants the code enforces (62 tests): registry refuses `shipped` without n; `drug_effect.core()` refuses a drifted
`lumen_forecast.py`; `gate.verdict` returns FAIL on losing to any trivial baseline by ≥ the margin; frozen r90 and
W1-SLE forecasts and the legacy CLI reproduce exactly; freezes are write-once and listed in FROZEN-MD5.tsv; no bare
result writes; every CLI output's `layer.status` matches the registry and only a shipped slot headlines;
`simulate` maths matches the frozen REC1/W3 formulas; `reset-check` matches `cure4_result.json`.

## 5. Outputs a user sees

- `lumen forecast MOL TARGET [--table ln|sri4|bicla|ln_plus_pub]` → pooled log OR, OR + 95% interval, base rate
  ("calibration not shown"), control rate "pooled, not modelled". With `--early`: headline NONE, M0/M1/C0 side by side;
  `--use-early-update` adds the Emerging option, tagged `option-emerging`.
- `lumen simulate MOL TARGET --n-per-arm N` → distribution of observed OR, assurance (labelled not validated), power at
  stated effects, historical success rate H2. Example (CD20, LN, 135/arm): assurance 0.29, observed OR 0.60-3.1.
- `lumen reset-check N YEARS [--data exact|current-status]` → which cure fractions a single-arm design could tell from
  the matched-Weibull long remission (R3), with the Lomax-frailty caveat and the open-data verdict. Hypothetical.
- `lumen status [--json]` → the slot map. `lumen verify` → md5 of frozen inputs.

## 6. What is left, and when it can move

All remaining validation is **time-gated, not run-gated**:
1. W1 weekly (next due 2026-12-05): score the 21 W1/REC1 trials as results post; freeze new W3 batch-K trials.
   "Prospectively validated" needs ≥ 5 scored trials (W1) and, for the refinements, n 20-50 W3 trials.
2. The assurance look (AMENDMENT-W3-assurance) at 50 scored trials.
3. CURE5 (queued simulation) is the only run-gated item that could change a slot (reset_therapy caveat). Under rule 14
   runs stop doing main-queue work at final form, so it runs only if Thomas un-parks it.

## 7. Known holes

- **No outside reader yet.** The reviewer pack (`claude/REVIEWER-PACK-LUMEN.md`, v0.3.1) waits for Thomas to send it.
- **Thin forecaster evidence:** what survives is "pooled relative effect, wide interval"; M1's 95% interval covers
  0.75 of phase-3 arms (Emerging; post hoc, n 14 trials).
- **No absolute response rates; no patient-level layer; no kidney/urine data** (open-data-only policy).
- **The method is MBMA**, not a new method. What is ours: the open scripted LN table, the write-once prospective
  record, the negative transfer results, and the gate.

*Research and simulation only. Not clinical or drug-development guidance.*
