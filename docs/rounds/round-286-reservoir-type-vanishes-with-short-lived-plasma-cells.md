# Round 286: the model's "reservoir" refractory type vanishes if plasma cells are short-lived

**New value:** the model-side answer to the r283 Cell-paper challenge, run as pre-registered.

- **Result (simulation, 64 parameter sets, both damage forms):**
  - Current LUMEN: the reservoir type (S1) responds to anti-CD19 in only 44% of sets, so plasma-cell targeting looks 19 points better.
  - Make long-lived plasma cells just 3 times shorter-lived: S1 responds to anti-CD19 in 100% of sets, and the plasma-cell advantage drops to 7 points (from the severity type only).
- **Verdict:** RECONCILES. The model now agrees with BQ8's observed +12 and with the Cell paper.
- **Decision:** plasma-cell regimens lose their reservoir-specific rank in the BQ2 ranking. Refractoriness to B-cell depletion in the model then comes from damage, kidney-locked disease and severity, not a plasma-cell reservoir. Hypothetical.
- **Next decision to make:** whether to drop the reservoir type from the default model.

**Next:** W1 weekly on 2026-12-14; candidate: the S1 default-typing decision.

**Robustness check (post hoc, declared):** the same result holds when only plasma-cell turnover changes and pool size is kept fixed. The model's plasma-cell half-life goes from about 1 year to about 4 months.
\n**Audit r290:** BQ8's CI (-0.11 to +0.35) contains both the current (+0.19) and the replenished (+0.07) gap, so BQ8 does not discriminate between them. The S1-rank decision rests mainly on 43072371 (Emerging) and r287's fragility result. It stays Hypothetical, conditional on replication.\n