# AMENDMENT VC-T A3 (round 186): fixed stage-1 epochs (50) instead of inner-LOPO tuning

**Changes a model setting: restarts the 1-h clock (rule 12b).** No real data downloaded for VC-T.

On the synthetic S6 run, inner-LOPO epoch tuning (3 x 22 inner fits x 2 models per outer fold) took > 7 min per fold
on the 2-CPU machine; on real data (about 5x more training rows) the full run would take > 15 h. VC-1's identical
inner-LOPO tuning chose 50 epochs in 11 of 11 folds (vc1_per_patient.csv), so stage-1 epochs are fixed at 50 for T2
and T2-noT, with no inner tuning. Fine-tuning (50 epochs, lr x 0.1), seeds (5), metric, baselines and all decision
rules are unchanged. S6 is re-run with this setting before the real run.
