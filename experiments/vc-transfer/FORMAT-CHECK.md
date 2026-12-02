# VC-T format check (PREREG section 4 format rule), 2026-12-02 ~12:40Z, after download, before any modelling

- A-319 h5ads: md5 identical to the round-137 harvest manifest (5/5).
- GSE263931, GSE304878: 10x mtx triplets with features (Ensembl id, symbol, type).
- GSE324824 (MS CD19 CAR-T): one PBMC mtx + per-cell metadata with `patient` and `timepoint` columns.
- **GSE290722 (ZUMA-1): EXCLUDED.** Each `*_rna.csv.gz` is a dense matrix of 36,601 rows x cells whose header holds
  cell barcodes but whose rows carry **no gene identifier column** (header and data rows both have 1,096 fields in
  GSM8820104). No features file is in the RAW tar; the series-level files are the tar and a cell metadata table.
  Genes cannot be harmonised across sources without assuming a reference order (36,601 matches the 10x GRCh38-2020-A
  gene count, but this is an assumption, not a check). Applying the PREREG's format rule in spirit (a source that
  cannot be read as named raw counts is dropped), ZUMA-1 is excluded **before any expression value is modelled**.
  Transfer set = GSE324824 (MS CD19 CAR-T) + GSE316688 (MS ocrelizumab). Section 7 minimum (>= 15 transfer patients
  with a pair) still applies. S4 (autoimmune vs ZUMA-1) cannot be computed.
- Possible follow-up (only if VC-T S2 shows transfer helps): pre-register ZUMA-1 with the 2020-A gene order, verified by
  a structural check (MT- rows and MALAT1 among the highest-count rows), as VC-T2.
