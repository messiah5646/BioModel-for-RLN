# H-04 replication pre-check: result (round 232, 2026-12-08 ~05:35 UTC; protocol fd62b0a)

Searches as fixed: Q1 29 hits, Q2 2, Q3 0 (31 records). Screened on title/abstract (PubMed connector).

## Count
Confirmed eligible open datasets (a-e): **0.** Possibly eligible, not verifiable from the cloud shell (GEO and journal full text refused):
| Source | What it has | Why not confirmed |
|---|---|---|
| PMID 39875315 (Immunology 2025) | renal RNA-seq before/after cyclophosphamide, 16 proliferative LN, CR 8 / NR 8, renal n 25 | data-availability statement not readable here (no PMC copy) |
| GSE113342 (named as an independent validation set in PMID 36737814) | kidney nCounter with response labels | same group as GSE200306 (Parikh/Rovin); patient overlap must be checked first (criterion e) |
| AMP LN phase 2 (PMID 42055919, n 156) | kidney scRNA-seq, myeloid subsets | access route (ARK/Synapse is controlled-access, excluded by the open-data policy) and per-patient response labels unconfirmed |
Not eligible: 35788359 / 27842222 / 26629350 (GSE200306 or its parent cohorts), PMID 31110316 (tubular cells; AMP phase 1 access), mouse and
urine-only papers, reviews.

## Decision (per protocol)
Not parked (>= 1 possibly eligible) and no PREREG yet: **[blocked: verify availability of 39875315 data and GSE113342 overlap on the PC]**.
Count: 0 confirmed, 3 possible of 31 records.

## Related evidence noticed during screening (abstract level; recorded in the registry, not scored)
- PMID 39875315: in non-responders' renal tissue, TLR, IFN and NF-kB pathways were up after treatment (n 8 NR). Same direction as H-04,
  independent cohort, different platform. Emerging at most (n 16 patients).
- PMID 40024206 (247 patients, 2 cohorts): HIGH glomerular CD68+ macrophage infiltration at the INITIAL biopsy predicted BETTER 1-year
  response. Not a contradiction of H-04 (which is about persistence AFTER treatment) but it constrains it: myeloid infiltration as such is
  not a resistance marker; any H-04 test must use post-treatment tissue or change from baseline.
- PMID 42055919 (AMP, n 156): disease-specific macrophages expand with activity and contract as the chronicity index rises. Supports the
  chronicity competing explanation (C9 S2) as something a replication must adjust for.
