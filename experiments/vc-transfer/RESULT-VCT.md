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

## Deviations from the PREREG (added round 189, R-20261203-2)
Six deviations from PREREG-VCT (af4d7d6). None touches the lupus outcome pipeline or a decision rule.
1. **(a) Stage-1 epochs not tuned.** PREREG s5 chose stage-1 epochs from {50, 100, 200} by inner LOPO. A3 (de32757,
   before any fetch) fixed them at 50 for T2 and T2-noT (compute: > 15 h; VC-1's identical tuning chose 50 in 11/11
   folds). The primary challenger is therefore untuned, as is its lupus-only twin.
2. **(b) Encoder replaced.** A1 (e7723c4, synthetic data only, before any fetch) replaced the PCA bottleneck with
   pre-PCA input + delta-basis output and tightened S6 to the strongest baseline.
3. **(c) Inclusion.** A2 (4d5b215, before any fetch) added GSE316688 (MS ocrelizumab, 14 patients with a pair).
   ZUMA-1 was dropped at FORMAT-CHECK (80f7daf) because its matrices carry **no gene identifiers**; the PREREG's
   format rule named only "not raw counts", so this applies the rule in spirit, not as written. S4 not computable.
4. **(d) prep_vct.py edited after the first fetch (12:24:11Z): six commits, not four.** 80f7daf (default sources
   exclude ZUMA1; this shifts the pass-2 bootstrap seeds of the transfer sources MS/OCRZ by -1 but leaves the lupus
   seeds 186/187/188 unchanged), 0d6dcfb (restore --stage argument), 13a5973 (MS mtx streamed in cell blocks;
   pass1/pass2 grouping via cell_groups), 8ca996f (MS features file has one column), 1054492 (GSE316688 reader
   rewritten for the CSC h5mu; the pre-fetch r_ocrz assumed a layout the file does not have), 3fec097 (pandas
   attribute clash). Check (deviation-check/check_prep_equivalence.py, result prep_equivalence_result.json): pre-fetch
   460d2a9 vs HEAD, **the 3 lupus readers, annotate(), MAP/L2C/EXCL/GROUP and constants are AST-identical, and the
   shared pass1/pass2 on a synthetic lupus-style source give byte-identical sums, cell counts and pass-2 bootstrap
   replicates (30 units; md5 match)**. So the "no logic change" claim holds for the lupus side. What the edits do
   change is the transfer readers, which also feed the cross-source gene intersection and HVG selection (PREREG s4
   uses all sources' pre pseudobulks), so the 2,000 scored genes depend on the post-fetch MS/OCRZ readers; that is
   the PREREG's design, not a logic change, but it is not testable without re-running prep on the 7 GB of data.
**Robustness of the verdict:** T2 loses to B3 by 31% (CI 1.18-1.45, i.e. >= 18% at the lower bound; FAIL needs >=
10%), the untuned T2-noT loses by the same amount (1.30x) and transfer adds nothing (S2 1.005). Deviations (a)-(d)
would have to move the T2/B3 ratio by more than 0.08 at the CI lower bound and in T2's favour only; tuning that VC-1
always resolved to 50 epochs cannot plausibly do that. The verdict and label (FAIL, Emerging, n 23 lupus, 12b-timed)
stand.

## Limitations
ZUMA-1 (31 lymphoma patients) could not be used (no gene identifiers in the deposited matrices). Late visits in
GSE316688 pooled at a nominal 180 d. CellTypist coarse labels are automatic, not curated. Post-treatment times differ
across lupus sources (90 d to 9-28 wk).
