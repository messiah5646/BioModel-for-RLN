# RESULT-BQ25 (round 356, 2026-12-10 16:53 UTC): NOT-SUPPORTED, k 23 targets (SRI-4)

New value: the first test of human genetics as a predictor for LUMEN's drug_effect slot.
Run: foreground 16:53:37. Scores were frozen and run_bq25.py committed at 15:24:55, 1 h 29 min earlier.

- **Primary (SRI-4, k 23 targets, 40 trials):**
  - Spearman between Open Targets SLE genetic-association score and the target's pooled log OR: r = -0.07 (one-sided p 0.63, 95% CI -0.47 to 0.35).
  - The upper bound 0.35 is below the declared 0.4 scenario. **Verdict: NOT-SUPPORTED.**
- **Baseline:** leave-one-target-out error is 0.321 for the linear fit vs 0.307 for the no-genetics null. Genetics makes the prediction slightly worse.
- **Secondary (all three tables, k 32):** r = +0.08 (CI -0.28 to 0.42), INCONCLUSIVE. Mean log OR is 0.26 for targets with score > 0 (k 12) vs 0.08 for score 0 (k 20). Descriptive only.
- Examples:
  - Genetically supported targets: TYK2 (0.86) and TLR7/8 (0.78) did well (log OR about 0.5), but IL-2R (0.64) and FcgRIIB/CD79B (0.57) did not.
  - Zero-score targets: CD20 (0.92), BDCA2 (0.87) and BAFF (0.39) did well.

Caveats:
- The Open Targets "genetic_association" score is gene-level (locus-to-gene). Several validated lupus drug targets (BAFF/TNFSF13B, CD20/MS4A1, IFNAR1) score 0 even though their pathways carry strong lupus genetics (e.g. the IFN pathway via IRF5 and TYK2). Pathway-level genetic support was not tested.
- k 23 cannot exclude a modest link (r < 0.35).
- Trial outcomes were known to the project (disclosed).

**Decision:** drug_effect is unchanged (no genetics term). A negative is recorded.
Rule 8 entry: "Gene-level SLE genetic support (Open Targets, MONDO_0007915) does not predict pooled SRI-4 effect across 23 lupus drug targets (r -0.07, CI upper 0.35). Re-open only with a pre-registered pathway-level score or k >= 40 targets."
Labels: Supported negative (k 23 targets, 40 trials) for the gene-level score only. Sources: Open Targets Platform (fetched 2026-12-10, gen_scores.json); lumen-bench SRI-4/BICLA/LN tables.
