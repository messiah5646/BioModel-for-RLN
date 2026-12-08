# Evidence pack for BQ4: urine markers of active (kidney-local) lupus nephritis vs chronic damage

2026-12-08, 11:00-11:40 UTC. Thread-session literature harvest for the research loop. Source: PubMed connector (abstracts; full
text where PMC served it). Cloud-shell downloads are blocked, and the bioRxiv connector has no keyword search, so preprints are
not covered. Machine-readable table: `experiments/bq4-type-marker/evidence_urine_markers.tsv` (30 rows, 13 columns).

**New value:** BQ4 has a pre-registered decision rule but no evidence base yet. This pack collects per-study numbers for 10 urine
markers against biopsy activity (AI) and chronicity (CI), so the loop can run Parts A to C without searching again for context. It
also names the one study type that answers BQ4's real question: repeat biopsies in patients with persistent proteinuria.

## Status relative to PREREG-BQ4 (read first)
- This is **not** BQ4 Part A. It used different, marker-specific queries (listed at the end). It ran before the 1-hour mark
  (rule 12b, from about 11:54 UTC). The Part A "separates" rule is **not applied here**, and no label is assigned.
- Part A must still run with its fixed queries and its fixed inclusion rule (n >= 20, AI and CI both reported). Where a study
  appears in both, the Part A extraction counts. This file only cross-checks it.
- Part B (use after B-lineage therapy) was **not** searched here. Part C (simulation) was **not** run.
- Contamination note: anyone running Part A will have seen this pack. The rule and queries are fixed in the PREREG, so this
  can't change the rule, but it is recorded here as a deviation risk.

## Main table (urine unless stated). NR = not reported in the abstract.
| Marker | Study (DOI) | n (biopsied) | What was separated | AUC / Se / Sp | vs AI | vs CI |
|---|---|---|---|---|---|---|
| sCD163 | Mejia-Vilet 2020 JASN [10.1681/ASN.2019121285](https://doi.org/10.1681/ASN.2019121285) | 3 cohorts; **19 repeat biopsies** | AI <=1 vs >1 on repeat biopsy, cut-off 370 ng/mmol | kappa = 1.0; 6-month value predicts 12-month complete response Se >0.87, Sp >0.87 | correlated | NR |
| sCD163 | Zhang 2020 Front Immunol [10.3389/fimmu.2020.00671](https://doi.org/10.3389/fimmu.2020.00671) | 228 SLE, 3 ethnic cohorts | active LN vs other SLE | NR | P <0.01; also crescents, necrosis | NR |
| sCD163 | Endo 2016 NDT [10.1093/ndt/gfw214](https://doi.org/10.1093/ndt/gfw214) | NR | histology score | NR | glomerular CD163+ vs AI r = 0.635 | NR |
| sCD163 | Gupta 2021 Clin Rheumatol [10.1007/s10067-020-05343-6](https://doi.org/10.1007/s10067-020-05343-6) | 122 (0) | active LN vs active non-renal | 0.76 | rSLEDAI r = 0.47 | - |
| sCD163 | 2024 J Transl Autoimmun [10.1016/j.jtauto.2024.100244](https://doi.org/10.1016/j.jtauto.2024.100244) | 139 LN + 98 | active vs inactive LN | >0.972; Sp 1.00 at 320 ng/mmol | NR | NR |
| sCD163 | 2025 Rheumatology [10.1093/rheumatology/keaf446](https://doi.org/10.1093/rheumatology/keaf446) | 214 (39) | histological activity at biopsy | **0.962** (cut-off 1200 ng/mmol) | - | NR |
| sCD163 | 2025 J Clin Med [10.3390/jcm14176162](https://doi.org/10.3390/jcm14176162) | 42 (42) | AI >2 / >3 / >=9 | **0.74 / 0.77 / 0.74** | correlated | **not correlated**, nor with any chronic lesion |
| sCD163 | 2026 Lupus Sci Med [10.1136/lupus-2026-002166](https://doi.org/10.1136/lupus-2026-002166) | 45 (20) | active vs inactive LN | 0.97 | rho = 0.55 | **not correlated** |
| sCD163 | 2026 BMC Nephrol meta-analysis [10.1186/s12882-026-05232-1](https://doi.org/10.1186/s12882-026-05232-1) | 1,110 in 8 studies | active LN (pooled) | 0.93; Se 0.89; Sp 0.91 | - | - |
| sCD163 | 2026 Pediatr Rheumatol [10.1186/s12969-026-01201-y](https://doi.org/10.1186/s12969-026-01201-y) | 60 children | active LN vs non-inflammatory CKD | complete separation | - | - |
| *serum* sCD163 | 2021 J Int Med Res [10.1177/03000605211049963](https://doi.org/10.1177/03000605211049963) | 121 (121) | - | - | positive | **positive** |
| CD163 / CD206 / IL-16 (proteomics, 1,200 proteins) | Fava 2024 JCI Insight, AMP [10.1172/jci.insight.172569](https://doi.org/10.1172/jci.insight.172569) | 225 LN, 573 samples; **154 with AI/CI** | 3-month fall predicts 1-year response (n 95; proliferative n 65) | CD163 0.86 vs UPCR 0.75; proliferative: CD206 0.91, CD163 0.89, UPCR 0.76; **baseline levels do not predict response** | IL-16 and CD163 top the AI correlates; **association holds after adjusting for proteinuria AND CI** | separate CI signature (growth factors/chemokines); proteinuria correlated with **no** AI or CI lesion |
| CD11b | Kitagawa 2019 Kidney Int [10.1016/j.kint.2018.10.025](https://doi.org/10.1016/j.kint.2018.10.025) | 118 LN | proliferative LN | better than CD163 and MCP-1 (NR) | correlated | NR |
| MCP-1 | Singh 2012 [10.1186/ar3912](https://doi.org/10.1186/ar3912) | 74 (24) | SLE vs healthy | 0.87 | weaker than VCAM-1 | NR |
| MCP-1 | 2021 Clin Rheumatol [10.1007/s10067-020-05454-0](https://doi.org/10.1007/s10067-020-05454-0) | 120 (37) | CI >=4 | - | - | **higher with CI >=4, fibrosis, atrophy** |
| MCP-1 + KIM-1 + NGAL | Ding 2018 Lupus [10.1177/0961203318788167](https://doi.org/10.1177/0961203318788167) | 109 (109) | active tubulointerstitial lesions | 0.796 (panel) | - | active vs chronic-only p = 0.086 |
| MCP-1 + TWEAK | Dong 2018 Lupus [10.1177/0961203318758507](https://doi.org/10.1177/0961203318758507) | NR | active LN; AI >=7 | 0.887 (Se 0.87, Sp 0.80); 0.778 (0.75, 0.82) | NR | NR |
| MCP-1, TWEAK | 2021 Int Urol Nephrol [10.1007/s11255-020-02780-9](https://doi.org/10.1007/s11255-020-02780-9) | small | remission | fall in remitters only | **none** | none |
| TWEAK | Xuejing 2012 [10.1155/2012/359647](https://doi.org/10.1155/2012/359647) | 46 (46) | AI | - | **r = 0.825** | not significant |
| TWEAK | 2026 Lupus Sci Med [10.1136/lupus-2025-001709](https://doi.org/10.1136/lupus-2025-001709) | 24 post-induction repeat biopsies | histological response | - | **no correlation** | - |
| VCAM-1 | Singh 2012 [10.1186/ar3912](https://doi.org/10.1186/ar3912) | 74 (24) | AI, class IV | - | strongest of 3 | **negative** |
| VCAM-1 | Wu 2017 Int J Rheum Dis [10.1111/1756-185X.13197](https://doi.org/10.1111/1756-185X.13197) | NR | AI >=7 | 0.98 | - | - |
| VCAM-1 | Mok 2018 [10.1186/s13075-017-1498-3](https://doi.org/10.1186/s13075-017-1498-3) | 227 (68) | active renal vs non-renal | 0.73 | no class difference | - |
| VCAM-1 (+ CysC, KIM-1) | 2020 PLoS One [10.1371/journal.pone.0240942](https://doi.org/10.1371/journal.pone.0240942) | NR | proliferative vs membranous | 0.80 (panel) | positive | **positive** |
| ALCAM | Chalmers 2022 JCI [10.1172/JCI147334](https://doi.org/10.1172/JCI147334) | 1,038, 5 cohorts | active renal SLE | validated across ethnicities | correlated (96-patient cohort) | NR |
| **EGF** (low = damage) | Mejia-Vilet 2021 A&R [10.1002/art.41507](https://doi.org/10.1002/art.41507) | 2 cohorts, 120 with outcomes | CI | - | - | **r = -0.67** |
| IP-10 / CXCL10 | 2019 Lupus [10.1177/0961203319845487](https://doi.org/10.1177/0961203319845487) | NR | SLEDAI | - | no biopsy data found | - |

Reviews used as cross-checks: Querin 2026 A&R systematic review of 93 histology studies [10.1002/art.43427](https://doi.org/10.1002/art.43427);
Kidney Int 2024 review of markers that survived independent validation [10.1016/j.kint.2024.09.007](https://doi.org/10.1016/j.kint.2024.09.007).

## What the evidence says (Emerging at most; all observational, mostly single-centre)
1. **sCD163 is the best-supported urine marker of activity, and the only one with repeat-biopsy evidence.** Ten urine studies, a
   meta-analysis (pooled AUC 0.93, but I-squared 85% with possible small-study effects) and the 2026 A&R systematic review all
   rank it in the top tier. Two studies report that it tracks AI and does not track CI (n 42 and n 20 biopsied).
2. **Most of the impressive AUCs answer a different question from BQ4.** Values of 0.93 to 0.999 separate *clinically* active LN
   from inactive or extra-renal SLE, and proteinuria alone reaches 0.994 in the same cohort (keaf446). Against biopsy AI
   thresholds the numbers are lower: **0.74 to 0.77** (n 42; not significantly better than proteinuria) and 0.962 (n 39). For
   Part C, the honest accuracy range is about Se/Sp 0.75 to 0.87, not 0.9+.
3. **The strongest independence evidence is the AMP urine proteome (Fava 2024, full text read).** In 154 biopsies, urine CD163
   and IL-16 were the top correlates of AI, and the association held after adjusting for proteinuria *and* CI in a multivariable
   model. Proteinuria correlated with none of the AI or CI lesions. Of the classic markers, only CD163 and MCP-1 tracked AI
   (ALCAM and lipocalin-2 did not). About 18% of pure membranous (class V) patients carried the inflammatory signature, a
   "hidden activity" subgroup. Baseline urine did not predict 1-year response; only the 3-month *change* did. The paper also
   cites that persistent AI on repeat biopsy carries 44% 10-year kidney survival vs 100% at AI 0, whatever the proteinuria.
   That is the clinical stake of BQ4. (Their "EGFR" response marker is ambiguous in the text: probably the EGF receptor protein,
   which correlates negatively with CI and positively with AI.)
4. **The closest thing to an S4-vs-S2 test is Mejia-Vilet 2020.** In 19 repeat biopsies, uCD163 above or below 370 ng/mmol
   agreed perfectly with AI >1 or <=1. Adding uCD163 to *persistent proteinuria at 6 months* improved prediction of complete
   response. That is BQ4's discordant patient. n 19 is small, and kappa 1.0 at n 19 has a wide interval.
5. **"No correlation with CI" is weak evidence of independence.** It comes from small n (20 to 42) and absence of significance.
   No study in this harvest reports a CI correlation with a confidence interval near zero.
6. **The other markers fail the chronicity side or have thin evidence.** MCP-1 tracks chronicity in at least one cohort (CI >=4,
   fibrosis) and the A&R review says it tracks both AI and CI. VCAM-1 is negative with CI in one study, positive in another, and
   high in non-lupus glomerular disease. TWEAK has one strong small study (r_AI 0.825, n 46) and one null result on repeat
   biopsies (n 24). For CXCL10, no LN biopsy-index data turned up here, and in kidney transplants (n 733) urine CXCL10 added
   nothing to standard care ([10.1681/ASN.0000000742](https://doi.org/10.1681/ASN.0000000742)), a cross-field caution.
7. **Serum and urine sCD163 behave differently.** Serum sCD163 tracks both AI and CI (n 121). The kidney signal is the urine one.
8. **A chronicity marker exists: urine EGF.** It falls with damage (r_CI -0.67) and predicts creatinine doubling. A
   two-marker reading (high uCD163 = active inflammation; low uEGF = scarring) is the natural S4-vs-S2 classifier. **No study in
   this harvest measures both against AI and CI in the same patients.** That combination is a Hypothetical, testable idea, not
   a finding.

## Links to existing LUMEN leads
- **H-04 (kidney myeloid / TGF-beta programme in non-responders):** three of the five markers the A&R review ranks highest are
  that programme's outputs: sCD163 (M2c macrophages), TGF-beta1 (urine, tracks AI) and IL-16 (infiltrating immune cells). The
  AMP urine proteome (Fava 2024, 225 patients, published as a public resource) is the one open dataset in this harvest that
  could test H-04's prediction (macrophage and TGF-beta urine proteins stay high in non-responders). Data: Synapse
  syn53124971 ([10.7303/syn53124971](https://doi.org/10.7303/syn53124971)). The Synapse API was **unreachable from the cloud
  shell** on 2026-12-08 11:45 UTC (no connection), and Synapse downloads usually need an account. It joins the blocked-host list.
  The paper's own finding already fits H-04's direction: myeloid urine proteins fall by 3 months in responders and do not
  change in non-responders (n 127, mostly MMF).
- **BQ2 / Part C:** supply grid cells near (0.75, 0.75) as the conservative literature-supported case and (0.87, 0.87) as the
  repeat-biopsy case. (0.9+, 0.9+) is supported only for clinical activity, not for histology.
- **BQ1:** none of the discordant (serology-cleared, proteinuria-kept) cases were typed with a urine marker in any study found.
  Part B should confirm this count.

## Gaps (for the discovery registry)
- No study measures urine activity *and* chronicity markers together after B-cell depletion or CAR-T (not searched by Part B
  queries here; to be counted there).
- No preprints (bioRxiv/medRxiv keyword search unavailable).
- Most studies are single-centre, use different units (ng/mmol vs pg/mg creatinine) and different cut-offs (296, 320, 370,
  520, 1200 ng/mmol). Thresholds do not transfer between assays.

## Queries run (PubMed, 2010 to 2026, relevance)
`urinary soluble CD163 lupus nephritis` (17 hits) · `urine biomarker lupus nephritis histologic activity chronicity AUC` (7) ·
`urinary MCP-1 lupus nephritis activity index chronicity index biopsy` (10) · `urinary TWEAK lupus nephritis` (50, top 12) ·
`urinary VCAM-1 lupus nephritis activity index` (20, top 12) · `urinary CXCL10 OR IP-10 lupus nephritis biopsy` (top 12) ·
`urinary CD11b lupus nephritis` (top 8) · `urinary epidermal growth factor lupus nephritis chronicity` (4) ·
`urinary ALCAM lupus nephritis` (top 6) · `lupus nephritis persistent proteinuria repeat biopsy urinary biomarker histologic activity` (2) ·
`lupus nephritis protocol repeat biopsy urinary CD163 OR MCP-1 histological remission` (9).
Source: PubMed abstracts and PMC full text (A&R review PMC12991913). Full text read for Querin 2026 (PMC12991913) and Fava 2024 (PMC10906224); others are abstracts only. Not clinical guidance.
