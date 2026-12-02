# AMENDMENT VC-T A2 (round 186): add the MS ocrelizumab cohort GSE316688 to the transfer set

**This amendment changes the inclusion list: it restarts the 1-h clock (rule 12b, round 144).** Downloads and analysis
>= 1 h after this push. No real data of any source has been downloaded for VC-T.

## Why
Found 2026-12-02 by an open-data search for autoimmune B-cell-depleting therapy with paired single-cell PBMC data
(GEO metadata only): GSE316688, 14 treatment-naive MS patients starting ocrelizumab (anti-CD20), CITE-seq PBMC at
baseline, 2 weeks and before later infusions (B-cell repopulation). It is the transfer source closest to the lupus
A-319 therapy (B-cell depletion without conditioning chemotherapy), unlike ZUMA-1 (lymphoma, chemo + CAR-T).
Processed annotated data are open on GEO (`GSE316688_annotated_discovery.h5mu`, 6.8 GB); raw FASTQ are in EGA
(controlled, not used). The non-responder file (no pre-treatment sample) is not used.

## Change
- Transfer set = ZUMA-1 + MS CD19 CAR-T (GSE324824) + **MS ocrelizumab (GSE316688 discovery, up to 14 patients)**.
- Pairs: baseline -> 2 wk (dt 14 d) and baseline -> each later visit (dt 180 d, nominal). Raw counts from the `rna`
  modality (`counts` layer if present); the same frozen CellTypist annotation as all other sources (deposited labels
  ignored).
- S4 becomes: autoimmune transfer only (GSE324824 + GSE316688) vs ZUMA-1 only. Primary analysis, metric, models,
  pass and FAIL rules unchanged (A1 still applies).
