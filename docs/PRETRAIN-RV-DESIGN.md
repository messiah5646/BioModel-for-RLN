# LUMEN-RV: architecture decision and pretraining plan

*2026-12-10, thread "Finalize architecture and pretraining code". Branch `pretrain-scaffold` (off `rounds-70-72`).
Candidate code with synthetic tests only. No lupus data read, no slot changed, nothing shipped.*

**New value:** the project has never had pretraining code. VC-1 (r142) and VC-T (r187) trained small predictors from
scratch on 11 and 23 patients and lost to the shrunk population average. This package is the first LUMEN cell model
built so that it **cannot do worse than that average by design** (R0 = B3 when its switches are off, and R1 falls back
to R0 unless held-out donors say otherwise), and the first that can learn cell biology from large open atlases before
it ever sees a lupus patient. It also adds the scoring harness, the eval-donor lock and the positive/negative controls
that any later PREREG on this route will need.

## 1. Decision

Thomas chose **LUMEN-RV (residual virtual cell)** on the decision card, 2026-12-10 17:31 UTC.

| | LUMEN-RV (chosen) | Bio-JEPA world model (alternative) |
|---|---|---|
| Core idea | Start from the pooled post-therapy average; a small head may depart from it only where held-out donors support it | Encoder + drug- and time-conditioned latent predictor, trained end to end |
| Pretraining's job | A frozen encoder that turns a patient's baseline cells into features | The whole model, including the dynamics |
| Evidence for | CellularAI won VCC 2026 with shrinkage; CellGemma predicts residuals over a mean-shift prior; our own VC-1/VC-T losses were to the shrunk average | Closest to the original goal of a JEPA world model |
| Evidence against | Gains may be small at n 23 | Cell-JEPA's own paper: JEPA latents blunt the change; deep full-state models lost in Lee & Ryu 2026 and in VC-1/VC-T |
| Kept open? | | Yes. The encoder is shared, so a JEPA latent predictor can later enter the same harness as a challenger head |

## 2. Architecture (code in `lumen/rv/`)

```
 baseline cells of a patient ──► R2 encoder (frozen) ──► mean CLS per cell type ─┐
                                                                                 ├─► R1 residual head ─┐
 therapy name ──► R3 mechanism vector (target, compartment, mode, depth) ────────┘                     │
                                                                                                       ▼
 training donors' (pre, post) pseudobulk ──► R0 pooled prior (B3 + similarity + gene shrink) ──► prediction = R0 + R1
                                                                                                       │
                                                          R5 harness: B0-B4 baselines, LODO, gate ◄────┘
```

| Layer | File | What it does | Guard |
|---|---|---|---|
| R0 prior | `prior.py` | `a*(x + shift) + (1-a)*mean`, `a` by inner leave-one-donor-out; optional similarity weighting of training donors (capped at 25%) and per-gene shrinkage of weak shifts to zero | With both switches off it equals B3 exactly (test) |
| R1 residual | `residual.py` | Principal-component regression from features to the low-rank residual `post - R0`; (components, ridge) chosen by inner LODO | Uses R0 unless another setting cuts inner error by at least 1%; on pure noise it returns exactly zero (test) |
| R2 encoder | `encoder.py`, `pretrain.py` | Transformer over (gene, value) tokens, no positions, CLS at 0. Losses: masked value (primary), cell bottleneck (predict hidden values from CLS alone), JEPA to an EMA teacher (weight 0.1) with a variance floor | Delta-retention check every run; eval donors locked out of the corpus |
| R3 actions | `actions.py` | 14 therapies as mechanism vectors; combinations = elementwise max | Unknown therapy raises |
| Tokens | `tokenize.py` | Top-L genes by value (expression view) or by z-score against the corpus (surprisal view), per-cell quantile value bins | |
| Data | `data.py` | Gene vocabulary, CSR `.npz` shards, streaming reader, `h5ad` converter, eval lock (`dataset:donor` or `dataset:*`) | Pretraining on real shards refuses to start without a lock file |
| R5 scoring | `evaluate.py` | B0 carry-forward, B1 mean shift, B2 population mean, B3 shrink, B4 linear-PCA shift (Lee & Ryu); MSE, Pearson-delta, DE sign, normalised recovery; donor sign test; donor-bootstrap CI; `lumen.gate.verdict` vs the strongest trivial baseline | Held-out donor never in any fit, including inner choices (test) |
| Controls | `pipeline.py` | Synthetic positive (planted baseline-dependent response) and negative (shared response) controls | Must PASS / must not PASS |

Encoder sizes at a 20,000-gene vocabulary (measured): `tiny` 1.4M, `pc4gb` 9.9M (d 256, 6 layers, 512 genes per
cell; meant for the GTX 1650 Ti with fp16), `colab` 29.0M (d 384, 12 layers, 1,024 genes).

## 3. What the synthetic runs show (Procedural, not evidence about biology)

Same harness, 14 synthetic donors, 4 cell types, 300 genes; the encoder was pretrained on other donors from the same
synthetic biology, on untreated cells only.

| Features into R1 | Positive control (RV / strongest trivial) | Negative control |
|---|---|---|
| Oracle (true donor programme) | PASS 0.66 | |
| PCA of baseline cells (16 PCs) | PASS 0.70, 14/14 donors | INCONCLUSIVE 0.94-0.96 |
| Encoder, 800 steps, with cell bottleneck | PASS 0.87, 11/14 | INCONCLUSIVE 0.95 |
| Encoder, 3,000 steps, with cell bottleneck | PASS 0.87, 12/14 | INCONCLUSIVE 0.96 |
| Encoder, 800 steps, no cell bottleneck | INCONCLUSIVE 0.91 | |

Three things came out of building it, and they are now in the code:
1. Plain standardised ridge on 30-plus features fell back to R0 even with a planted signal; principal-component
   regression fixed it (`residual.py` docstring).
2. Without the cell-bottleneck loss the CLS vector did not carry the donor programme; with it, it does.
3. **A small pretrained encoder still trails plain PCA here, and 4x longer training did not close the gap**
   (0.87 at both 800 and 3,000 steps; the bottleneck loss stays high at d 64). This is the r100 lesson (scVI did not beat PCA)
   showing up again, so it becomes a gate: real-data encoder features must beat PCA features in the same harness,
   or LUMEN-RV uses PCA features and says pretraining added nothing.

The negative control never passes, so the harness does not hand out false wins. R0 alone beats B3 by 4-6% on the
negative control (similarity weighting), which is below the 10% margin and so is not a pass.

## 4. Data: what is reachable, plainly

- **The cloud shell cannot download any of it.** On 2026-12-10 the proxy refused huggingface.co, ftp.ncbi.nlm.nih.gov,
  www.ncbi.nlm.nih.gov, cellxgene.cziscience.com and its datasets host, ftp.ebi.ac.uk, zenodo.org and figshare.com.
  PyPI works (torch and anndata installed). The repo holds no single-cell matrices.
- So pretraining runs on Thomas's PC or on Colab, which can reach those hosts, unless the hosts are added to the
  project's cloud environment (Allowed domains).
- Candidate corpus: `experiments/rv-pretrain/MANIFEST-candidates.tsv`. Pretraining: Perez 2022 SLE PBMC (~1.2M cells),
  Nehar-Belaid 2020 childhood SLE, KPMP kidney atlas, optionally Tabula Sapiens immune. Positive control: Kang 2018
  IFN-beta PBMC. Optional perturbation data: Parse 10M PBMC cytokine screen (licence to check). Every accession and
  licence is re-checked at fetch; md5s go in the conversion reports.
- **Eval lock:** `experiments/rv-pretrain/EVAL-LOCK.json` locks every donor of A-319, GSE263931, GSE304878 (the 23 lupus
  patients of VC-T) and the two MS transfer sets. A PREREG may add entries, never remove them.

## 5. Ladder from here (each rung needs its own PREREG and the 1-hour rule)

| Rung | Question | Data | Decision |
|---|---|---|---|
| G0 | Do the controls work? | synthetic | Done (section 3) |
| G1 | Does the pipeline reproduce a published immune perturbation number? (STUDY T6) | Kang 2018, held-out donors | Mean-shift and linear baselines within tolerance of Lee & Ryu 2026; else fix before anything else |
| G2 | Does pretraining earn its keep? | corpus + Kang | Encoder features vs PCA features in the same harness; if not better, RV uses PCA and the result is recorded as such |
| G3 | RV without pretraining on lupus (STUDY T2) | 23 lupus patients | RV (PCA) vs strongest trivial, gate margin 10%, donor sign test |
| G4 | RV with the pretrained encoder (STUDY T3) | same | Only if G2 passed |

Power, plainly: VC-T's challenger was 1.31x worse than B3 with a donor-bootstrap CI of 1.18-1.45 at n 23, so G3/G4 can
detect a 10% gain only if it is consistent across most donors. An UNDERPOWERED or INCONCLUSIVE verdict is a real
possible outcome and will be reported as such. The `cell_state` slot moves only on a PASS, and only to candidate.

## 6. Running it on the PC

```
pip install -e .[rv]                       # torch + anndata
python -m lumen.rv.pretrain --synthetic --preset tiny --steps 300 --out runs/rv-synth   # about 15 s on CPU
python -m lumen.rv.pipeline --encoder runs/rv-synth                                      # controls
# real corpus, after downloading the h5ad files listed in the manifest:
python -m lumen.rv.data vocab   --h5ad perez.h5ad kpmp.h5ad --min-files 2 --out corpus/vocab.json
python -m lumen.rv.data convert --h5ad perez.h5ad --dataset PEREZ2022 --vocab corpus/vocab.json --out corpus/ \
       --lock experiments/rv-pretrain/EVAL-LOCK.json --obs donor=donor_id,ctype=cell_type
python -m lumen.rv.pretrain --shards "corpus/*.npz" --vocab corpus/vocab.json \
       --lock experiments/rv-pretrain/EVAL-LOCK.json --preset pc4gb --batch-size 32 --grad-accum 4 \
       --steps 100000 --out runs/rv-pc        # resumable: re-run the same command after a stop
```
Throughput on the GTX 1650 Ti is not measured yet; the first PC run records it in `run_manifest.json`.

## 7. Not done yet

- No real data fetched or converted; no G1 script (Kang loader + Lee & Ryu baseline numbers).
- R4 patient programme scores (Saez lab IFN / NF-kB / T8 / T4) and any link from RV into the six-state core.
- `cell-eval2` metrics: the harness has its own normalised recovery; matching cell-eval2's vcc2026 profile exactly
  needs Python >= 3.11 and the package, and is part of G1.
- Ledger / DECISION_LOG lines are added when this branch is merged, so the research loop's branch is not touched.

*Research and simulation only. Not clinical or drug-development guidance.*
