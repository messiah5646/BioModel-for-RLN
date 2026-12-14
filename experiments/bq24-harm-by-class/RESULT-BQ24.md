# RESULT-BQ24 (round 358, 2026-12-10 17:23 UTC): NOT-SEPARABLE, but borderline (any SAE p 0.052; k 51 RCTs, n 20,130)

New value: the first empirical class-level harm test for LUMEN's harm layer.
Run: foreground 17:23:49 (addendum 1 at 15:54:41, so 1 h 29 min later). Scripts were unchanged since the addendum.

**Primary (any serious adverse event, drug vs control RR, random effects, 7 classes with k >= 4):**
- Q_between 12.5 on 6 df, **p = 0.052**, so the verdict is **NOT-SEPARABLE** (rule: p < 0.05). It misses by 0.002.
- Leave-one-class-out p ranges from 0.03 to 0.24. The result is fragile in both directions.

| class | k | n | RR any SAE (95% CI) | RR serious infection (95% CI) |
|---|---|---|---|---|
| B-cell depletion | 5 | 985 | 1.30 (0.97-1.72) | 1.09 (0.53-2.25) |
| JAK / TYK2 / BTK | 4 | 2,212 | 1.23 (0.84-1.80) | 1.46 (0.90-2.37) |
| CD40 / co-stimulation | 9 | 965 | 1.14 (0.91-1.43) | 1.20 (0.87-1.65) |
| calcineurin | 4 | 840 | 1.06 (0.75-1.49) | 1.04 (0.66-1.65) |
| interferon | 9 | 2,163 | 0.91 (0.66-1.24) | 0.89 (0.66-1.21) |
| BAFF / APRIL | 14 | 11,764 | **0.85 (0.75-0.97)** | 0.89 (0.76-1.04) |
| other cytokine | 6 | 1,201 | 0.82 (0.61-1.11) | 0.78 (0.51-1.19) |
| descriptive: plasma cell (k 1), complement (k 2), S1P (k 2) | | | 1.96, 1.57, 0.59 (wide) | 2.54, 1.54, 0.95 (wide) |

**Secondary (serious infection):** Q_between 6.1, p 0.42, NOT-SEPARABLE. Every class CI includes 1.

**Reading (descriptive):** the any-SAE spread mostly separates BAFF/APRIL (fewer SAEs than placebo, plausibly because flares are prevented: the declared confounder) from B-cell depletion and JAK-family drugs (point RR 1.2-1.3). No class shows a clear serious-infection excess at this n.

**Decision:** per the PREREG, harm.py is unchanged and keeps one equal coefficient. Its label changes from "declared, no data" to "declared; class differences not detected in 51 lupus RCTs (any SAE p 0.052, serious infection p 0.42)". This is not upgraded to SEPARABLE (rule 9h).
- Follow-up candidate, which passes the decision gate only if new trials arrive: re-test at k >= 60 with the same rule.

Labels: per-class RRs are Established as reported (CT.gov); the class difference is Not shown (k 51). Data: committed CT.gov snapshot 2026-12-07.
