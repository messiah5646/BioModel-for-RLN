# PREREG-BQ4: is there a measurable marker that tells active kidney-local disease (S4) from damage (S2) once serology has cleared?
(umbrella; rule 9f) - 2026-12-08 ~11:00 UTC, pushed BEFORE any part runs; parts >= 1 h later (rule 12b). Label ceiling Emerging
(literature) / Hypothetical (simulation).

## Why now / New value (9c, 9e)
BQ2 (r242) concluded "stratify first": no regimen is robust across refractory types and S4 patients cannot respond to systemic
therapy alone, so a trial needs a type marker. G13 (r241) and BQ1 (r243) found discordant patients but could only call them S2 by
the authors' chronicity statements; nobody measured activity after therapy. H-04's lead signal is myeloid (CSF1R, CD163-family
macrophage programme), and urinary soluble CD163 / MCP-1 are proposed non-invasive markers of active (not chronic) LN. No round
has asked whether such a marker exists, how well it separates activity from chronicity, or how its accuracy changes trial size.

## Part A - literature (fixed)
Queries (PubMed connector, 2010-2026, <= 30 each, relevance): `urinary CD163 lupus nephritis activity`, `urinary MCP-1 lupus
nephritis chronicity`, `urine biomarker lupus nephritis activity index chronicity index`. Keep studies reporting a urine marker
against biopsy activity index (AI) AND chronicity index (CI) (correlation or AUC), n >= 20. Record per study: marker, n, AUC or
r vs AI, r vs CI. A marker **separates** if, in >= 2 independent studies, AUC for active LN >= 0.80 (or r_AI >= 0.5) AND
|r_CI| < 0.3 (or reported as not associated with chronicity).
## Part B - post-therapy use (fixed)
Same connector; queries `urinary CD163 rituximab lupus`, `urinary CD163 CAR-T lupus`, `urine biomarker lupus nephritis after B cell
depletion`. Count studies measuring a Part-A marker after B-lineage therapy; record whether serology-cleared patients with residual
proteinuria were reported. Count only (rule 9 (iv)).
## Part C - simulation (fixed): marker accuracy -> trial size
Reuse bq2_result.json (no new core runs). Population = equal thirds S1/S4/S5 (as BQ2). A marker flags S4 with sensitivity Se and
specificity Sp in {0.6, 0.7, 0.8, 0.9, 1.0}^2. Design 1: enrol all, best systemic regimen vs SOC (BQ2 n). Design 2: marker-negative
patients get the best systemic regimen vs SOC (enrichment, excludes flagged). Design 3: flagged patients get systemic + 90-day local
hit vs SOC. Responder fractions computed by mixing BQ2's per-type responder fractions; n per arm (80%, alpha 0.05). Output: the
(Se, Sp) region where Design 2 needs <= 0.5x Design 1's n.
## Decision (Part D)
- **MARKER EXISTS** (Part A separates) and Part C region reached at the reported accuracy -> registry: "S4/S2 marker candidate X"
  (Emerging), BQ2 trial guidance updated to "stratify by X"; H-04 replication target becomes marker-measured cohorts.
- **MARKER CANDIDATE, NOT VALIDATED** (activity association without chronicity independence, or < 2 studies) -> list with gaps.
- **NONE** -> stratification needs a repeat biopsy; recorded as the trial's cost driver. Not clinical guidance.
