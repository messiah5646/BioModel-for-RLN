# RESULT VC-T (round 187): transfer from other diseases' B-cell-depletion patients does not help; FAIL

PREREG af4d7d6 (10:55:39Z) -> A1 e7723c4 (11:15Z, encoder fix, synthetic only) -> A2 4d5b215 (11:18Z, adds GSE316688)
-> A3 de32757 (11:22Z, fixed 50 epochs; indentation fix 11:23Z) -> downloads via fetch.sh from 12:24:11Z (manifest
MANIFEST-vct.tsv; A-319 md5 = round-137 harvest) -> FORMAT-CHECK (ZUMA-1 excluded: no gene identifiers) -> S6 synthetic
controls committed -> real run 13:31-13:53Z (git_head 9dd1372). Label: **12b-timed** (the scored outcome is the lupus
post-therapy state, and A-319, GSE263931, GSE304878 were seen before; rule 12b ties "verifiably pre-registered" to
the outcome data). Procedural note: the MS transfer sets were fetched > 1 h after the last amendment and never seen
before. [Corrected in round 188, R-20261203-1: this line earlier said "transfer side verifiably pre-registered".]

## Verdict: FAIL (rule 2b), Emerging, n 23 lupus patients
Leave-one-lupus-patient-out, 23/23 patients scored (all >= 3 coarse types), 18 transfer patients with a pair
(GSE324824 MS CD19 CAR-T 4, GSE316688 MS ocrelizumab 14). Primary metric: MSE over 2,000 genes of predicted vs
observed post-treatment pseudobulk, equal weight over a patient's scored cell types, then over patients.

| Model | mean MSE | vs strongest trivial (B3) |
|---|---|---|
| B0 carry-forward | 0.0516 | 1.79x |
| B1 mean shift (same source) | 0.0583 | 2.02x |
| B2 population mean (same source) | 0.0323 | 1.12x |
| B2all population mean (all lupus) | 0.0349 | 1.21x |
| **B3 shrink (strongest trivial)** | **0.0289** | 1.00 |
| T1 transferred mean shift (no learning) | 0.0538 | 1.86x |
| **T2 transfer-pretrained predictor (primary)** | **0.0378** | **1.31x, 5/23 wins -> FAIL** |
| T2-noT (same model, lupus only) | 0.0376 | 1.30x |

- Patient-bootstrap 95% CI of T2/B3: 1.18 to 1.45, so the loss is not noise.
- **S2 (does transfer add anything?): T2/T2-noT = 1.005.** The 18 non-lupus patients changed nothing.
- **S1:** the raw transferred shift (T1) is worse than doing nothing (B0): the MS post-treatment change is not the
  lupus change.
- **S3 by source:** B3 or B2 best in all three lupus sources (A-319, GSE304878, GSE263931); T2 never best.
- **By cell type:** T2/B3 0.94-0.96 in plasma and "other T" (few cells, noisy), 1.14-1.59 elsewhere.
- **S4** (autoimmune vs ZUMA-1 transfer) not computable: ZUMA-1 excluded at the format check.
- **S6 positive control passed** (synthetic, same code): with a planted transferable response T2 was 0.65x the
  strongest trivial rule (CI 0.57-0.76, 21/23 wins); with a non-transferable one it did not pass. So the code can use
  transfer data when they carry the signal; the real data do not.
- **Consistent with VC-1** on more patients (23 vs 11) and a better encoder: the shrunk population average remains
  the best predictor of a lupus patient's post-therapy blood state.

## Decision applied (PREREG section 2)
FAIL -> cell_state stays **failed**. Added to rule 8: MS B-cell-depletion patients (n 18; 4 CD19 CAR-T, 14
ocrelizumab) as transfer for a lupus post-therapy blood state: FAIL (n 23 lupus, 12b-timed); re-open only with a
harmonisable lupus set >= 30 patients or a new data type (e.g. lupus kidney tissue). Lymphoma CAR-T (ZUMA-1) transfer
is untested, not settled; re-openable only via a harmonisable ZUMA-1 gene order (VC-T2 in FORMAT-CHECK.md) or a new
data type. [Scope narrowed in round 188, R-20261203-1: this paragraph earlier said cross-disease transfer for the
whole CD19/CD20 therapy class was settled.]
LUMEN's cell-state fallback stays the shrunk population average (B3, VC-1's best trivial rule).

## Limitations
ZUMA-1 (31 lymphoma patients) could not be used (no gene identifiers in the deposited matrices). Late visits in
GSE316688 pooled at a nominal 180 d. CellTypist coarse labels are automatic, not curated. Post-treatment times differ
across lupus sources (90 d to 9-28 wk).
