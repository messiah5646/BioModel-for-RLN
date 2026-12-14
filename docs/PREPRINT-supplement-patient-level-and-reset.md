# Supplement to the LUMEN forecasting preprint: patient-level, cell-model and reset-therapy results

*Moved out of the main draft in v0.4.0 (2026-12-08) so the main paper carries one claim. Text, numbers and labels are unchanged from v0.3.3 and were audited there. Section numbers below are new (S1–S3); the original section numbers were 2.4–2.6 and 3.4, 3.5, 3.7. Not clinical guidance.*

## S0. Methods
### S0.0 Data (open only)
- GEO / CELLxGENE expression: ILLUMINATE-1/2 (GSE88885/6), GSE224705 (MMF/AZA response), GSE65391 / GSE72326 / GSE99967 (nephritis), GSE92776 (BOLD steroid withdrawal), A-319 CD3×CD19 and CAR-T sets (incl. the CELLxGENE CD3×CD19 collection 6c147b03 used for VC-1), Perez 2022 cohorts, GSE294789 (daratumumab), GSE200306 (serial LN biopsies).
- Reset-therapy follow-up: open per-patient tables from two CAR-T series (PMID 40906188, n 11; PMID 41612420, n 12) and the ClinicalTrials.gov registry (173 reset-therapy lupus records; round 163). Only identifiers and follow-up structure were catalogued; no remission outcomes were analysed (CURE2/CURE3 were parked before any were read).

### S0.1 Patient-level IFN tests
- IFN6 = IFI27, IFI44L, IFIT1, ISG15, RSAD2, SIGLEC1 (pre-specified score, per-cell or per-sample, platform-appropriate).
- Set point: placebo persistence (Spearman, ICC) and out-of-trial prediction (train ILLUMINATE-1 → test -2 and reverse).

### S0.2 Learned cell-state predictor (VC-1)
- Pseudobulk per patient × cell type × visit (Base, day 28, month 3) on 2,000 genes chosen at baseline only; 11 patients, 36 cell types, five compartments.
- Challenger: PCA latent (50 components) + MLP predictor of latent change conditioned on cell type, dose and time; 5-seed ensemble; cell-bootstrap, half-subsample and pairing augmentation. Baselines: own baseline (carry-forward), baseline + average shift, population average at the target visit, shrinkage. Leave-one-patient-out MSE; rule 2b (losing to any trivial baseline by ≥ 10% = FAIL); synthetic positive and negative controls before the real run.

### S0.3 Cure identifiability after reset therapy (simulation)
- Round 173 (reviewer route): the actual open design (11 earlier + 12 held-out patients, current status at follow-up times drawn from the catalogued ranges, 6–46 months) simulated under a cure fraction π of 30/50/70% on top of non-cured relapse (median 12 months), and under a decreasing-hazard Weibull (shape 0.5) matched on 24-month remission; 500 simulations per scenario; the planned CURE2 rule ("lower bound on π > 0 and beats Weibull by 10% negative log-likelihood"). Positive control n 150 + 150.
- Round 174 (CURE4 design gate): 300 scenarios × 200 simulations of exact relapse times over n 25–400 and 3–15 years of drug-free follow-up, π 30–70%, against a matched Weibull and a least-favourable gamma-frailty (Lomax) long remission; criteria R1 (the planned rule), R2 (a cure-fraction likelihood-ratio test plus an exponential mixture-cure model beating the Weibull by AIC ≥ 4) and R3 (cure-on-top-of-Weibull likelihood-ratio test). Separation = power ≥ 0.80 with false-positive rate ≤ 0.10.

## Results
### S1 Blood interferon and B-lineage signals at patient level
These are descriptive patient-level findings. No LUMEN module consumes the IFN set point (code search, rounds 123 and 125), so it is not a validated LUMEN layer.

*Figure 2* (`experiments/preprint/fig2_ifn_setpoint_placebo.png`, drawn by `make_figures.py` from `ifn-setpoint/illuminate/out/per_patient.csv`): whole-blood IFN6 at baseline vs week 52 in the ILLUMINATE-1 (n 94) and ILLUMINATE-2 (n 41) placebo arms; Spearman 0.81 and 0.82, recomputed from the committed per-patient file. Most patients sit near the identity line; the score is bimodal (IFN-high vs IFN-low patients).

| Claim | n | Result | Label |
|---|---|---|---|
| **IFN is a patient set point** (r117) | 135 placebo (2 trials); 434 out-of-trial | placebo Spearman 0.81/0.82; ICC 0.87/0.93; set-point model 6–11% better than own-baseline carry-forward, 70–80% better than arm mean out of trial | **Supported (n 135 placebo patients, 2 trials)** |
| IFN adds nothing to UPCR (+SLEDAI) for MMF response (r97) | 44 | Δ AUC −0.025 | Supported |
| IFN does not fall more in MMF responders than non-responders over ~3–4 months (r121) | 43 (34 R / 9 NR) | responder term 5% worse than set-point regression; coefficient +0.07 (wrong sign); first–last r 0.97 | Emerging (n 43; 34 R / 9 NR; SRI-4 global response, not renal) |
| IFN does not flag nephritis beyond extra-renal activity; lower in biopsy-proven LN (r99) | 218, 2 cohorts | LOCO −0.02/+0.01 | Supported |
| Baseline blood TNFRSF17 (BCMA), IFN6 and SLEDAI do not order time to flare after immunosuppressant withdrawal (BOLD, r122) | 39 patients, 34 flares | LOO C 0.40–0.50, none above null; TNFRSF17 log-HR −0.11 (CI −0.54, +0.31) | Supported (n 39, one cohort, one-gene qPCR read-out) |
| Tabalumab lowers whole-blood IFN slightly (r117) | 299 / 137 | −0.19 (CI −0.38, −0.00); −0.17 (−0.41, +0.07) log2 | Emerging |
| IFN does not follow autoantibody depletion (daratumumab, r113–114) | 4–5 | ρ −0.3 (pre-reg) / −0.8 (identity-verified subset) | Emerging |

### S2 Cell-embedding, learned and mechanistic models
| Claim | n | Result | Label |
|---|---|---|---|
| Geneformer ≤ PCA, pre/post B-cell depletion (r92) | 11 donors | LODO AUC Geneformer 0.77, PCA 0.82 | Supported |
| scVI ≤ PCA, pre/post depletion (r100) | 10 donors | 0.91 vs 0.94 | Supported |
| scVI ≈ pseudobulk, SLE vs control (r102) | 96 donors | 0.93 vs 0.91 | Supported |
| IFN6 survives QC adjustment (r98) | 11 donors | — | Supported |
| **Learned latent "virtual-cell" predictor (LUMEN-JEPA J2) vs trivial baselines, month-3 pseudobulk after CD3×CD19 (r142, VC-1 primary, LOPO)** | 11 patients, 36 cell types | MSE J2 **0.0423** vs population month-3 average **0.0321** (1.32×, bootstrap 1.20–1.44), own baseline 0.0535, baseline + shift 0.0584, shrink 0.0332; **0 of 11 wins → FAIL**; as-written form 0.0392 also FAIL; augmentation bought ~5%; synthetic positive control passed (+16%) | **Emerging (n 11 patients; 12b-timed; reproduced in audit 145 incl. one re-trained fold)** |
| Why the population average wins (r143, post hoc) | 11 patients | others' *baseline* average already gives 0.0356 (of 0.0535 → 0.0321): mostly pooling across libraries; small visit-specific shift (1.11×, D28 1.18×); dispersion modestly lower at month 3 | Hypothetical (post hoc, library-confounded); same 11 patients: for monocyte IFN6 the post-treatment population average was the worst predictor (r96) |
| **Mechanistic trial harness on an unseen trial (r82; AURA-LV UPCR change at weeks 24 and 48, voclosporin 23.7 mg vs placebo; pre-registered)** | 1 trial, 4 arm values | RMSE harness **0.64** mg/mg vs zero-parameter "copy AURORA scaled by baseline" **0.44** (unscaled copy 0.93); treatment difference wk 24/48: real −1.55/−1.61, harness −1.32/−1.39, scaled copy −1.59/−1.32; a harness variant with an extra rescale step reached 0.37 but was not pre-registered and does not count; measurement uncertainty ≈ 0.4 mg/mg per value | Emerging (n 1 trial): the harness loses to the scaled-copy rule |

### S3 Reset therapies: can "cure" be shown? (simulation)
| Question | n | Result | Label |
|---|---|---|---|
| Open per-patient follow-up after CD19 / BCMA-CD19 CAR-T (r163, catalogue) | 23 patients (Erlangen 11, cCAR 12); 173 registry records | Count: 23 patients, current status only (last visit + remission), no relapse times; 0/173 registry records with results | Count |
| Can the planned rule identify a cure fraction on that design? (r173, reviewer route; 500 sims/scenario) | simulated 11 + 12 patients, follow-up 6–46 months | P(cure-consistent) 0.006 / 0.002 / 0.000 at π 0.3 / 0.5 / 0.7; false-positive under a matched decreasing-hazard Weibull 0.02; all 36 sensitivity rows ≤ 0.05; positive control n 150 + 150 also 0.00 | **Hypothetical (simulation)**: cure cannot be told from a decreasing hazard on open current-status data within ≤ 46 months; the cure analyses were parked before any outcome was read |
| Which planned designs could separate cure from long remission? (r174, CURE4; 300 scenarios × 200 sims) | n 25–400, 3–15 years drug-free follow-up | Planned rule R1 never separates (power ≤ 0.30 up to n 400 × 15 y). R3 (cure-on-top-of-Weibull LRT) separates π 30–70% from a **matched** Weibull at n 25 × 10 y or n 50–100 × 3–5 y. Against a gamma-frailty (Lomax) long remission R3's false-positive rate is 0.39–1.00 at every separating design; R2 (AIC) keeps it ≤ 0.10 only at long follow-up (π 0.5: n 100 × 15 y, n 200–400 × 10–15 y; n 50 × 15 y only at π 0.7; post hoc, descriptive; corrected in audit 180 per the audit-175 addendum). Audit 175: against the closest-fitting Weibull, R3's false-positive rate exceeds 0.10 at 13 of 48 separating designs (0.105–0.295) | **Hypothetical (simulation)**: cure is identifiable only against a named alternative |

Interpretation: "drug-free remission" after reset therapy is real in the published series, but "cure" is a statement about the tail of the relapse-time distribution, and the open data hold no relapse times. Even with exact relapse times, a cure fraction is distinguishable from a patient-to-patient (frailty) spread of long remissions only with many patients followed for a decade. LUMEN therefore ships `lumen reset-check N YEARS` only as a supporting design lookup that names the alternative it rules out (matched Weibull), with the frailty caveat and the closest-fitting-Weibull note.

### S4. Kidney tissue in non-responders (descriptive; now discovery lead H-04)
- Tissue (Emerging, one cohort, regenerated in round 113): after treatment, non-responders' tubulointerstitium keeps a myeloid programme (CSF1R top of 502 genes; LILRB1/2, C1S, PTPN6; TGFB1 rank 13), n 9 vs 24.
- Status in `docs/DISCOVERY-REGISTRY.md` (H-04): Emerging, one cohort (GSE200306), not multiplicity-controlled; 0 confirmed open replication sets (round 232).

## Discussion points
- Patient-level structure does exist: blood IFN is a stable trait (set point) that therapies shift modestly. Most of its predictive value is the patient's own earlier value. It is a covariate for stratification, not a nephritis, response or flare marker.
- Reset therapies: the claim that CAR-T "cures" lupus cannot currently be tested with open data, and a future trial designed to test it must name the alternative it rules out and follow patients for years (§3.7).
- Relevance to AI "world models": the cell-level gains reported for action-conditioned models (e.g. arXiv 2609.14709, lupus patient-level gain +0.005) are consistent with our finding that the bottleneck is patient-level data, not architecture. Our own learned predictor (VC-1) lost to "the average treated patient" at n 11, as Virtual Cell Challenge 2026 winners also largely transferred measured average responses. The mechanistic harness likewise lost to a scaled copy of the previous trial (r82). The trial simulator we do ship is arithmetic on top of the pooled prior; its value is in making the width of that prior visible to a trial designer, not in new biology.

## Limitations specific to these results
- VC-1: one therapy, one centre, 11 patients; every patient × visit is its own library, so patient-specific and library effects cannot be separated; amendment A1 (challenger model change) came 41 min before the run (it made the challenger worse; both forms fail).
- Cure simulations (§3.7) assume parametric relapse-time families (cure mixtures with exponential or Weibull non-cured relapse, Weibull, Lomax); other long-remission shapes were not simulated, so "identifiable against a matched Weibull" does not generalise to every alternative.
- A GEO deposit used (GSE294789) has mislabelled pooled libraries; we verified identity with TCR clonotypes and report the affected samples.

*Research and simulation only. Not clinical or drug-development guidance.*
