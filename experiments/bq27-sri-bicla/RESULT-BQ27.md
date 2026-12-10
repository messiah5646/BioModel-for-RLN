# RESULT-BQ27 (round 364, 2026-12-10 21:23 UTC): CONCORDANT (just), k 21 lupus RCTs

New value: the first test of whether SRI-4 and BICLA agree within a trial, which decides whether LUMEN's two SLE priors can be pooled.
Run: foreground 21:23:34. PREREG and script were committed at 19:54:14, 1 h 29 min earlier.

- **Spearman r = 0.61** (one-sided p 0.002; 95% CI 0.24-0.83). Mean paired difference (BICLA minus SRI-4 log OR) +0.01 (95% CI -0.12 to +0.14).
  - All three CONCORDANT conditions hold: r >= 0.6, p < 0.05, and the difference CI is inside +-0.3. **Verdict: CONCORDANT.**
  - r passes its threshold by only 0.01. Pearson r 0.77.
- Without TULIP-1 (SRI-4 -0.17 vs BICLA +0.49, the known split): r 0.73, mean difference -0.02.
- 4/21 trials have the two endpoints on opposite sides of 0 (TULIP-1, RSLV-132, LY3471851, fenebrutinib).
- **Bland-Altman limits:** -0.53 to +0.55 log OR. A single trial's two endpoints can differ by an OR factor of about 1.7.

**Reading:** on average the two endpoints agree and show no systematic offset. Individual trials can still diverge enough to flip a reading, as anifrolumab did. Pooling helps priors, which are averages, more than single-trial calls.

**Decision:** queue a time-forward test of a pooled SRI-4+BICLA prior in drug_effect (PREREG first). Separate priors stay shipped until that test passes. The near-threshold r is stated (rule 9h).
Labels: concordance Supported (k 21), near threshold. Source: lumen-bench SRI-4 and BICLA tables.
