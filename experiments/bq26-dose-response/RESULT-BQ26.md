# RESULT-BQ26 (round 362, 2026-12-10 19:23 UTC): FLAT (just), k 34 lupus RCTs

New value: the first test of whether dose matters within lupus trials, which is the exchangeable-arms assumption in drug_effect.
Run: foreground 19:23:54. PREREG and script were committed at 17:54:33, 1 h 29 min earlier. Every fixed arm was found.

- **Pooled log OR, high- vs low-exposure arm:** +0.063 (OR 1.07), 95% CI -0.06 to +0.19, tau^2 0.03, one-sided p 0.16.
  - Rule: FLAT if the upper bound is < 0.2. Here it is 0.187, so the **verdict is FLAT**, by a margin of 0.013.
- The high-dose arm did better in 21/34 trials. Leave-one-out range 0.046-0.080. Egger intercept p 0.56 (no small-study signal).
- SLE-only: +0.071 (SE 0.058). LN-only (k 8): +0.16 (SE 0.29), too wide to read.
- Largest single contrasts: TULIP-LN1 intensified vs basic anifrolumab +1.49 (SE 0.50); LILAC +0.94; PF-04236921 -0.86.

**Reading:** within a trial, going from the low to the high dose buys at most a small gain. The data exclude an OR of 1.22 or more, and the point estimate is OR 1.07. Dose-ranging in lupus phase 2 has mostly been run on the flat part of the curve. This matches LUMEN's own flat strength response (cd19 @40 = @80, BQ2), as a descriptive agreement only.

**Decision:** drug_effect keeps exchangeable dose arms, now **Supported** (k 34 trials, the high-vs-low contrast excludes OR >= 1.22). No dose term is queued.
- The near-boundary margin is stated, per rule 9h.
- Exception worth watching (Hypothetical, k 1): TULIP-LN1's intensified anifrolumab regimen. The LN-only pool is underpowered.

Source: lumen-bench SRI-4 / BICLA / LN tables (CT.gov and publications); dose_order.json fixed before the run.
