> **Correction to round 184 (same day; checked in audit round 185):** the GEO query searched "lupus" but not "SLE", and missed **GSE304878** (5 SLE patients, whole PBMC 10x, pre and post BCMA/CD19 dual CAR-T after B-cell reconstitution). Corrected counts: **36 patients any design; 23 harmonisable (11 + 7 + 5)**. Still < 30, so the decision (cell_state stays failed, no PREREG-VC2) is unchanged. The same blind spot was in W2's scan_w2.py; both queries now include SLE / "systemic lupus" (12 extra hits, GSE304878 the only lupus treatment series).

# VC-INV (round 184): open paired pre/post-treatment single-cell SLE/LN data, full inventory, 2026-12-02

Catalogue task (metadata and sample titles only; no expression values read), so no PREREG.
Re-runnable: `python3 -I experiments/vc-inv/inventory_geo.py OUT.json` (GEO E-utilities, human lupus sc/spatial, 113 series; keyword screen for treatment/longitudinal -> 25 candidates, each read by hand). Also searched: CELLxGENE (via W2, 2 lupus collections), ArrayExpress/BioStudies (4 queries, no treated lupus sc series), Zenodo (only STAR-T 15715577 carries new data; 23597257 and 23604466 are third-party re-analyses of GSE263931).

Decision this can change: cell_state re-open (lumen/registry.py: ">= 30 patients"). If open paired sets that share a harmonisable design (same tissue, cell-type labels, raw counts) reach >= 30 patients -> PREREG-VC2 next run; if < 30 -> cell_state stays failed, this inventory is not redone, W2 continues.

## Count: patients with >= 2 single-cell samples bracketing a lupus therapy (open, no account)

| Source | Therapy | Material | Timepoints | Patients |
|---|---|---|---|---|
| CELLxGENE 6c147b03 (A-319, Nat Med 2026) | CD3xCD19 bispecific | PBMC compartments, raw counts, labelled | Base / D28 / M3 | 11 (used in VC-1) |
| GSE263931 (Erlangen) | CD19 CAR-T | PBMC 10x 5', raw MTX, no labels | pre / post (9-28 wk, after B-cell reconstitution) | 7 |
| GSE294789 (phase 2) | daratumumab (anti-CD38) | sorted memory B + T, raw | wk 0 / 9 (/36 in 3) | 7 |
| Zenodo 15715577 (STAR-T) | CD19-directed T-cell therapy | sorted B and T, .h5mu | BL ... M6 | 5 |
| GSE153765 | daratumumab | sorted memory T | d0 / 41 / 74 | 1 |
| Excluded | GSE254176 (4 pts longitudinal, flare course, no therapy anchor); GSE270215 (belimumab, 1 sample); GSE299258 (guselkumab, 1 pt, skin); GSE314089 (BDCA2 antibody, in vitro); GSE250023 (vaccine, not a lupus therapy); GSE224705 (bulk, not single-cell; used in r121) | | | |

- Any design, any therapy: 31 patients across 5 sources and 4 therapies.
- Harmonisable design (whole PBMC, raw counts): 11 + 7 = **18 patients**, 2 therapies, follow-up 4 vs 9-28 weeks.
- Sorted B/T only: 7 + 5 + 1 = 13 patients; B cells are absent post CD19 therapy, so B-cell units would not be scorable.

## Decision
**< 30 harmonisable -> cell_state stays failed; no PREREG-VC2.** Reaching 31 needs pooling sorted with unsorted cells across 4 therapies and 4-36 weeks; the population average per therapy would then rest on 1-11 patients, which is the condition VC-1 already failed under. Not a re-test of VC-1 (rule 8): no new data type exists.
W2 keeps watching; this inventory is the baseline count (31 any-design / 18 harmonisable) so W2 can say when the 30-patient line is crossed by a harmonisable set.
