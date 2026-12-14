# PREREG VC-T (round 186): does transfer from non-lupus CD19-therapy patients make a cell-state predictor beat the lupus population average?

1. **Item / round / date.** VC-T, round 186, live session 2026-12-02 (UTC). Thomas, live: "can't data augmentation and
   feature extraction be better ... you have so much data, break into it". Under rule 12b this file is committed and
   pushed first; downloads and analysis run in a LATER run, >= 1 h after this commit. Rule 14 (final form) is overridden
   by Thomas's live request ("fix it and continue to fix lumen"); rules 7-12 apply unchanged.

   **Why this is not a re-test (rule 8).** VC-1 (round 142) trained only on 11 lupus patients; heavy augmentation bought
   ~5% (J2 0.0423 vs 0.0443) and embeddings are settled. Augmentation re-uses the same patients, so it cannot add
   between-patient information. The new data type here is **other patients**: people with other diseases who received
   the same kind of therapy (CD19-directed, with or without lymphodepletion) and have open paired pre/post PBMC
   single-cell data. If the post-therapy blood state is largely a therapy effect, these patients carry it.

2. **Decision this can change (rule 7).** The cell_state slot in lumen/registry.py (status: failed, VC-1).
   - **PASS** -> cell_state becomes "gated" with the transfer predictor as candidate (Emerging, n 23 lupus patients);
     it ships only after a prospective check on the next open lupus CD19-therapy set W2 finds.
   - **FAIL or INCONCLUSIVE** -> cell_state stays failed and **cross-disease transfer is settled** (added to rule 8):
     LUMEN's post-therapy cell state is the population average; no learned world-model layer is built on open data.
   - **UNDERPOWERED** (section 7) -> nothing changes; recorded.

3. **What has already been seen (disclosure).**
   - A-319 (CELLxGENE 6c147b03, 11 patients): fully analysed in VC-1 (round 142-143): B2 population average beat every
     learned model. Pseudobulk month-3 values are known.
   - GSE304878 (5 patients): round 119 read monocyte IFN6 only (pre/post); no gene-level prediction run.
   - GSE263931 (7 patients): rounds 100 and 113 (classification, IFN6, TCR audit); no gene-level prediction run.
   - Non-lupus transfer sets (GSE290722 ZUMA-1, GSE324824 MS): **never downloaded**; only GEO sample titles/
     characteristics read on 2026-12-02 (patient/timepoint counts).
   - Label ceiling: lupus side **"12b-timed (data seen before the PREREG)"**; transfer side "verifiably pre-registered"
     if fetched via fetch.sh after this push.
   - Prior expectation (stated now, Hypothetical): FAIL is more likely than PASS. Lymphoma patients receive
     conditioning chemotherapy and carry tumour; VCC 2026 and VC-1 found that the average beats learned models.

4. **Data.** All downloads via `scripts/provenance/fetch.sh` into a manifest committed with the data commit.
   - **Lupus test set (23 patients), whole PBMC, raw counts:**
     A-319 CELLxGENE h5ads (T, B, Monocytes, Myeloid, LDG; md5 in experiments/unblock-2026-11-25/MANIFEST-harvest.tsv),
     Base -> M3 (D28 not used as target; may be a training pair for J-models as in VC-1);
     GSE263931 GEX samples, pre -> post (TCR libraries ignored);
     GSE304878 scRNA samples, PRE -> POST.
   - **Transfer set:** GSE290722 (ZUMA-1 axi-cel, LBCL; 31 patients with leukapheresis + >= 1 post sample; per-sample
     `*_rna.csv.gz`), pairs leukapheresis -> 4 wk and leukapheresis -> 6 mo (12 mo not used);
     GSE324824 (anti-CD19 CAR-T in MS; PBMC samples only, CSF excluded) pairs Baseline -> Day 14 and Baseline -> Month 6.
   - **Format rule (fixed now):** a source is used only if its matrices are integer UMI counts (checked on the first file
     after download, before any modelling). If ZUMA-1 files are not raw counts, ZUMA-1 is dropped and the run proceeds
     with MS only; then section 7 decides.
   - **Cell types:** one frozen annotation for all sources: CellTypist model `Immune_All_Low.pkl` (version recorded),
     majority voting off, predicted labels mapped to 9 coarse types: CD4 T, CD8 T, other T (gd/MAIT/NKT), NK, B,
     plasmablast/plasma, classical monocyte, non-classical monocyte, DC (cDC + pDC). A-319's deposited labels are
     ignored (same pipeline for all). Cells labelled outside these 9 are dropped. CAR-T product cells are not removed
     (no CAR transcript reference across sources); stated as a limitation.
   - **Unit:** (patient, timepoint, coarse type) pseudobulk = sum of counts -> CP10k -> log1p; eligible if >= 30 cells.
     A (patient, type) is **scored** if both its pre and post units are eligible.
   - **Genes:** intersection of genes present in all sources; drop mitochondrial, RPL/RPS, haemoglobin, sex-chromosome
     genes; 2,000 most variable genes across **pre-treatment pseudobulks only** of all sources (no outcome data).

5. **Models** (lupus held-out by leave-one-patient-out over 23 patients; transfer patients are never held out and never
   scored).
   Trivial baselines (fitted on the 22 training lupus patients):
   - **B0 carry-forward:** post = own pre.
   - **B1 mean shift:** pre + mean(post - pre) of the same coarse type over training patients **of the same source**.
   - **B2 population mean:** mean post of the same coarse type over training patients of the same source.
   - **B2all:** mean post of the same coarse type over all 22 training lupus patients (any source).
   - **B3 shrink:** a x B1 + (1 - a) x B2, one a per coarse type in [0, 1] (grid 0.05), inner LOPO on training patients.
   - **Strongest trivial baseline** = the one of B0-B3 (incl. B2all) with the lowest primary metric; all are reported.
   Challengers:
   - **T1 transfer mean shift (no learning):** pre + mean(post - pre) of the same coarse type over **transfer**
     patients (all transfer pairs, equal patient weight).
   - **T2 transfer-pretrained predictor (primary challenger):** VC-1's J2orig architecture (PCA encoder 50 comps;
     MLP 2 x 128, ReLU, dropout 0.2, weight decay 1e-3; inputs z(pre), coarse-type embedding, delta-t in days, source
     one-hot incl. 'transfer'; target z(post) - z(pre); loss latent MSE + 0.1 x gene MSE; 5-seed ensemble).
     Stage 1: PCA and MLP fitted on transfer pairs + training lupus pairs; Stage 2: fine-tune 50 epochs on training lupus
     pairs only (lr x 0.1). Epochs in stage 1 from {50, 100, 200} by inner LOPO on training lupus patients only.
     No augmentation beyond VC-1's cell bootstrap (20 replicates per unit), training patients only.
   - **T2-noT (ablation):** T2 without transfer pairs (lupus-only, pooled 22 training patients).
   Delta-t for lupus targets: A-319 M3 = 90 d; GSE304878 POST = 90 d (round 119: ~day 90); GSE263931 post = per-patient
   week if in GEO metadata, else 130 d (midpoint of 9-28 wk), stated.

6. **Metric and held-out scheme.** Leave-one-lupus-patient-out (23 folds). **Primary metric:** for each held-out
   patient, MSE over the 2,000 genes between predicted and observed post pseudobulk, averaged with equal weight over
   that patient's scored coarse types; then the mean over patients (equal patient weight).

7. **Minimum n (UNDERPOWERED).** UNDERPOWERED if < 18 lupus patients have >= 3 scored coarse types, or the usable transfer
   set has < 15 patients with a scored pair.

8. **Pass rule (all three):** T2 mean MSE <= 0.90 x strongest trivial baseline; paired patient-bootstrap (2,000
   resamples, seed 186) 95% CI of the ratio T2/strongest has upper bound < 1.00; T2 beats the strongest baseline in
   >= 13 of the 23 patients (or a majority of scored patients).

9. **FAIL rule (rule 2b).** T2 loses to ANY trivial baseline (B0, B1, B2, B2all, B3) by >= 10% on the primary metric
   = **FAIL**. Anything between PASS and FAIL = INCONCLUSIVE.

10. **Secondaries (none can turn a FAIL into a PASS).**
   S1 T1 vs strongest trivial (does the raw transfer shift help without learning?).
   S2 T2 vs T2-noT (does transfer add anything over lupus-only pooling?).
   S3 per source (A-319 / GSE263931 / GSE304878) and per coarse type ratios.
   S4 MS-only transfer (autoimmune, closer to lupus) vs ZUMA-1-only transfer.
   S5 VCC-style score: (B2 - model) / (B2 - noise ceiling), noise ceiling from half-split cell pseudobulks.
   S6 positive control on synthetic data: planted transferable shift (transfer pairs and lupus share a type-specific
      delta + noise) -> T2 must beat B2 by >= 10%; planted non-transferable shift -> T2 must stay within 10% of B2.
      Run on synthetic data BEFORE the real run; if S6 fails, the real run is reported as INCONCLUSIVE (code not shown
      able to find the signal).

11. **Label rule.** n 23 lupus patients -> Emerging at most whatever the verdict (n stated); lupus side 12b-timed.

12. Result JSON via `scripts/provenance/stamp.py`; scripts committed before their first real execution; push order
    PREREG (this) -> data manifest -> analysis (rule 12a).
