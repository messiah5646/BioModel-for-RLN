# AMENDMENT VC-T A1 (round 186): latent bases for T2; S6 judged against the strongest trivial baseline

**This amendment changes a model and a pass rule of a control: it restarts the 1-h clock (rule 12b, round 144).**
Download and analysis happen >= 1 h after this amendment is pushed. No real data of any source has been downloaded or
read for VC-T; everything below was found on synthetic data only (S6 code checks, allowed before the 1-h mark).

## What the synthetic check showed
With the PREREG-as-written encoder (one 50-component PCA fitted on all training units, pre and post), adding the
35 synthetic transfer patients made T2 **worse** even when they share the lupus response exactly (positive control):
fold A0 MSE 0.0147 vs 0.0028 without transfer. Cause: with 58 instead of 23 patients the PCA spends its 50 components
on between-patient differences, and the treatment-response directions fall outside the latent space. The architecture
as written cannot use transfer data at all, so running it would test the PCA, not the transfer idea.

## Change (T2 and T2-noT, identically)
- Input encoder: PCA (50) fitted on the **pre-treatment** pseudobulks of the training pairs.
- Output basis: the top 50 right singular vectors of the training **deltas** (post - pre), uncentred, so latent 0 means
  "no change". The MLP predicts the delta's coordinates in this basis; prediction = pre + coordinates x basis.
- Loss: MSE on delta coordinates + 0.1 x MSE after mapping back to genes (as before). Everything else unchanged
  (architecture, seeds, epochs grid, fine-tuning, bootstrap replicates, features, baselines, metric, pass/FAIL rules).
- Synthetic folds after A1 (1 seed, no tuning): positive control T2 0.0026-0.0031 vs best trivial B1/B3 0.0034-0.0042
  and vs T2-noT 0.0028-0.0033; negative control T2 0.0038-0.0063 vs T2-noT 0.0029-0.0036 (transfer hurts when the
  response differs, as it should).

## S6 rule tightened
PREREG S6 compared T2 with B2. In the synthetic design B2 is weak (patients differ at baseline), so that check would
pass trivially. New S6 rule, judged on the full synthetic runs (`--synthetic pos|neg`, tuning on, 5 seeds):
- **pos:** T2 <= 0.90 x the strongest trivial baseline (any of B0-B3, B2all) -> the code can find a transferable signal.
- **neg:** verdict is not PASS (no false positive when transfer data carry a different response).
If either fails, the real run is reported as INCONCLUSIVE regardless of its numbers (as in the PREREG).

## Prior expectation (unchanged)
Hypothetical: FAIL is still more likely on real data.
